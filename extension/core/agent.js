// KoomaConnect - core/agent.js
// Otak di sisi halaman: menunggu pesan dari Kooma AI Chat (lewat bridge), mengetikkannya ke
// kotak chat AI, menunggu jawabannya selesai, menjalankan alat kalau diminta, lalu mengirim
// jawaban akhir kembali ke ruang chat.
// Bentuk halaman tiap situs ada di providers/*.js (KCProvider); file ini tidak tahu soal situs.
(() => {
  "use strict";
  if (globalThis.__kcAgentLoaded) return;
  globalThis.__kcAgentLoaded = true;

  const P = KCProvider;
  const AGENT = P.agent;
  const KEY = "kc-session-" + P.id;
  const send = globalThis.__kcSend || ((m) => chrome.runtime.sendMessage(m));
  const store = globalThis.__kcStore || (typeof chrome !== "undefined" && chrome.storage ? chrome.storage.local : null);

  let running = false;   // sesi aktif?
  let gen = 0;           // nomor sesi (supaya loop lama berhenti kalau sesi di-restart)
  let abortNow = false;  // minta hentikan jawaban yang sedang berjalan
  let maxSteps = 8;
  let ui = null;

  class KCError extends Error {
    constructor(kind, message) { super(message); this.kind = kind; }
  }

  // Timer lewat background: timer di tab yang tidak terlihat diperlambat Chrome.
  async function sleep(ms) {
    const local = new Promise((r) => setTimeout(r, ms + 1500));
    let remote;
    try { remote = Promise.resolve(send({ type: "kc-sleep", ms })).catch(() => new Promise(() => {})); }
    catch (e) { remote = new Promise(() => {}); }
    await Promise.race([local, remote]);
  }

  async function api(path, body, timeout) {
    let r;
    try { r = await send({ type: "kc-api", path, body, timeout }); }
    catch (e) { throw new KCError("ext", String((e && e.message) || e)); }
    if (!r) throw new KCError("ext", "extension tidak menjawab");
    if (!r.ok) {
      const msg = (r.data && r.data.error) || r.error || "HTTP " + r.status;
      throw new KCError(r.status === 0 ? "offline" : "bridge", msg);
    }
    return r.data || {};
  }

  // Tab tersembunyi: minta halaman menjalankan gambar-ulang yang tertunda (lihat core/raf-shim.js).
  function flushFrames() {
    if (document.hidden) window.dispatchEvent(new Event("kc-raf-flush"));
  }

  // ───────────── satu putaran: kirim teks ke AI, tunggu jawabannya ─────────────
  let seq = 0;
  async function exchange(prompt, onSubmitted, watchStop) {
    const myGen = gen;
    // nomor unik di awal pesan: dipakai untuk memastikan jawaban yang dibaca memang untuk pesan ini
    const tag = (Date.now() % 46656).toString(36) + (seq++ % 36).toString(36);
    prompt = prompt.replace(/^\[KoomaConnect\]/, "[KoomaConnect " + tag + "]");
    for (let i = 0; i < 90 && P.isGenerating() === true; i++) await sleep(1000);
    if (!P.ready()) throw new KCError("page", "kotak ketik tidak ditemukan");
    const base = P.mark(prompt);
    if (!(await P.setInput(prompt))) throw new KCError("page", "gagal mengisi kotak ketik");

    let sent = false;
    for (const way of [0, 0, 1, 1]) {
      await sleep(500);
      if (!P.submit(way)) continue;
      for (let i = 0; i < 8 && !sent; i++) {
        await sleep(400);
        sent = P.inputEmpty() || P.hasNew(base);
      }
      if (sent) break;
    }
    if (!sent) throw new KCError("page", "gagal menekan tombol kirim");
    if (onSubmitted) await onSubmitted();

    const t0 = Date.now();
    let el = null, lastSig = "", lastChange = Date.now(), tick = 0;
    for (;;) {
      await sleep(700);
      tick++;
      if (abortNow || gen !== myGen) { P.stop(); throw new KCError("abort", "dihentikan"); }
      flushFrames();
      el = P.replyAfter(base);
      const txt = el ? el.textContent || "" : "";
      const sig = txt.length + ":" + txt.slice(-48);
      if (sig !== lastSig) { lastSig = sig; lastChange = Date.now(); }
      const generating = P.isGenerating();
      const quiet = Date.now() - lastChange;
      const elapsed = Date.now() - t0;
      if (txt.trim()) {
        if (generating === false && quiet > 1500) break;
        if (generating === null && quiet > 6000) break;
        if (quiet > 60000) break;
      } else if (generating !== true && elapsed > 120000) {
        throw new KCError("page", "AI tidak memberi jawaban");
      }
      if (elapsed > 15 * 60000) {
        if (txt.trim()) break;
        throw new KCError("page", "AI terlalu lama menjawab");
      }
      if (watchStop && tick % 6 === 0) {
        api("/typing", { agent: AGENT, on: true }).catch(() => {});
        try {
          const c = await api("/poll", { agent: AGENT, wait: 0 }, 8000);
          if (c.stop) { P.stop(); throw new KCError("abort", "dihentikan Kooma"); }
        } catch (e) { if (e.kind === "abort") throw e; }
      }
    }
    // pastikan teks benar-benar sudah final sebelum dibaca
    for (let i = 0; i < 4; i++) {
      const before = (el.textContent || "").length;
      flushFrames();
      await sleep(350);
      el = P.replyAfter(base) || el;
      if ((el.textContent || "").length === before) break;
    }
    return KCMd.toMarkdown(el, P.md);
  }

  // ───────────── satu pekerjaan: pesan dari chat -> (alat)* -> jawaban ─────────────
  async function handle(job) {
    const label = "#" + job.ids.join(", #");
    setStatus("work", "Menjawab pesan " + label);
    abortNow = false;
    const myGen = gen;
    let acked = false;
    const ack = async () => {
      if (acked) return;
      acked = true;
      await api("/ack", { agent: AGENT, cursor: job.ackCursor, room: job.room }).catch(() => {});
    };
    api("/typing", { agent: AGENT, on: true }).catch(() => {});
    try {
      let prompt = job.prompt, steps = 0, final = "", repairs = 0;
      for (;;) {
        const reply = await exchange(prompt, ack, true);
        const call = KCMd.findToolCall(reply);
        if (!call && KCMd.looksBrokenToolCall(reply) && repairs < 2) {
          // blok kc terpotong/rusak: jangan dikirim ke chat, minta AI mengulang
          repairs++;
          setStatus("work", "Panggilan alat tidak utuh, minta diulang");
          prompt = "[KoomaConnect] Panggilan alatmu barusan tidak utuh (blok kc terpotong atau JSON-nya rusak), jadi belum dijalankan. " +
            "Kirim ulang panggilan alat itu secara lengkap: satu blok kc berisi JSON utuh, lalu blok kode isi/kode kalau perlu.";
          continue;
        }
        if (!call) { final = reply.md; break; }
        steps++;
        if (steps > maxSteps + 1) { final = ""; break; }
        if (steps > maxSteps) {
          prompt = "[KoomaConnect] Batas alat untuk pesan ini sudah habis. Tulis jawaban akhirmu sekarang sebagai teks biasa, tanpa blok kc.";
          continue;
        }
        setStatus("work", "Alat: " + call.tool + " (" + steps + "/" + maxSteps + ")");
        let res = await api("/tool", { agent: AGENT, room: job.room, name: call.tool, args: call.args, blocks: call.blocks }, 27000);
        while (res.pending) {
          // perintah (run) masih berjalan: tunggu bertahap, sambil cek permintaan stop
          setStatus("work", "Menjalankan perintah");
          let cancel = abortNow || gen !== myGen;
          if (!cancel) {
            const c = await api("/poll", { agent: AGENT, wait: 0 }, 8000).catch(() => ({}));
            cancel = !!c.stop;
          }
          if (cancel) {
            await api("/tool_wait", { agent: AGENT, id: res.pending, cancel: true, wait: 5 }, 12000).catch(() => {});
            throw new KCError("abort", "dihentikan");
          }
          api("/typing", { agent: AGENT, on: true }).catch(() => {});
          res = await api("/tool_wait", { agent: AGENT, id: res.pending, wait: 20 }, 27000);
        }
        prompt = "[KoomaConnect] HASIL ALAT " + call.tool + ":\n" + (res.result || "(kosong)") +
          "\n\nLanjutkan: panggil satu alat lagi, atau tulis jawaban akhir untuk ruang chat.";
      }
      final = final.trim();
      if (final && !/^\[?\s*SKIP\s*\]?\.?$/i.test(final)) {
        await api("/send", { agent: AGENT, room: job.room, text: final }, 60000);
      }
    } catch (e) {
      await ack();
      if (e.kind === "offline" || e.kind === "ext") throw e;
      if (e.kind !== "abort") {
        setStatus("err", "Gagal: " + e.message);
        await api("/send", {
          agent: AGENT, room: job.room,
          text: "KoomaConnect: " + AGENT + " gagal menjawab pesan " + label + " (" + e.message + ").",
        }, 60000).catch(() => {});
        await sleep(2500);
      }
    } finally {
      abortNow = false;
      api("/typing", { agent: AGENT, on: false }).catch(() => {});
    }
  }

  // ───────────── sesi ─────────────
  function remember(on) {
    if (!store) return;
    try { store.set({ [KEY]: on ? { running: true, path: location.pathname } : { running: false } }); } catch (e) { /* abaikan */ }
  }

  async function loop(my, fresh) {
    let primed = !fresh;
    let greeted = false;
    while (running && gen === my) {
      try {
        if (!primed) {
          setStatus("work", "Menyiapkan sesi");
          const h = await api("/hello", { agent: AGENT, fresh: true });
          maxSteps = h.maxToolSteps || maxSteps;
          greeted = true;
          try { await exchange(h.primer, null, false); }
          catch (e) {
            if (e.kind === "offline" || e.kind === "ext") throw e;
            stop("err", e.kind === "abort" ? "Dihentikan." : "Gagal memulai: " + e.message);
            return;
          }
          primed = true;
          await api("/primed", { agent: AGENT }).catch(() => {});
          remember(true);
        } else if (!greeted) {
          const h = await api("/hello", { agent: AGENT, fresh: false });
          maxSteps = h.maxToolSteps || maxSteps;
          greeted = true;
        }
        setStatus("ok", "Menunggu @" + AGENT);
        const job = await api("/poll", { agent: AGENT, wait: 20 }, 27000);
        if (!running || gen !== my) break;
        if (job.reprime) {
          // aturan / daftar alat di bridge berubah: kirim versi baru ke chat ini, tidak perlu chat baru
          setStatus("work", "Memperbarui aturan");
          try {
            await exchange(job.primer, null, false);
            await api("/primed", { agent: AGENT });
          } catch (e) {
            if (e.kind === "offline" || e.kind === "ext") throw e;
            if (e.kind !== "abort") setStatus("err", "Gagal memperbarui aturan: " + e.message);
            await sleep(5000);
          }
          continue;
        }
        if (job.ids && job.ids.length) {
          await handle(job);
          remember(true);
        }
      } catch (e) {
        if (!running || gen !== my) break;
        if (e.kind === "ext") { stop("err", "Extension dimuat ulang. Muat ulang halaman ini."); return; }
        if (e.kind === "offline") {
          setStatus("off", "Bridge mati. Jalankan Jalankan_KoomaConnect.bat");
          await sleep(3000);
        } else {
          setStatus("err", "Bridge: " + e.message);
          await sleep(5000);
        }
      }
    }
  }

  function start(fresh) {
    if (running) return;
    running = true;
    abortNow = false;
    const my = ++gen;
    remember(true);
    render();
    loop(my, fresh);
  }

  function stop(kind, text) {
    const wasRunning = running;
    running = false;
    gen++;
    abortNow = true;
    remember(false);
    if (wasRunning) api("/typing", { agent: AGENT, on: false }).catch(() => {});
    setStatus(kind || "idle", text || "Belum tersambung");
    render();
  }

  // ───────────── panel kecil di pojok halaman ─────────────
  function el(tag, cls, text) {
    const n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text !== undefined) n.textContent = text;
    return n;
  }

  // Ikon garis (SVG, stroke 1.8) sesuai standar ui-anti-slop; dibuat tanpa innerHTML.
  const ICONS = {
    play: [["path", { d: "M8 5.5v13l10-6.5z" }]],
    stop: [["rect", { x: 7, y: 7, width: 10, height: 10, rx: 1.5 }]],
  };
  function icon(name) {
    const NS = "http://www.w3.org/2000/svg";
    const svg = document.createElementNS(NS, "svg");
    svg.setAttribute("class", "kc-ic");
    svg.setAttribute("viewBox", "0 0 24 24");
    svg.setAttribute("aria-hidden", "true");
    for (const [tag, attrs] of ICONS[name]) {
      const n = document.createElementNS(NS, tag);
      for (const k in attrs) n.setAttribute(k, attrs[k]);
      svg.appendChild(n);
    }
    return svg;
  }

  function buildUi() {
    if (document.getElementById("kc-panel")) return;
    const panel = el("div");
    panel.id = "kc-panel";
    panel.setAttribute("role", "status");
    const dot = el("span", "kc-dot");
    const title = el("span", "kc-title", "KoomaConnect");
    const status = el("span", "kc-status", "");
    const btn = el("button", "kc-btn");
    btn.type = "button";
    panel.append(dot, title, status, btn);
    btn.addEventListener("click", (ev) => {
      ev.preventDefault();
      ev.stopPropagation();
      if (running) stop();
      else start(true);
    });
    (document.body || document.documentElement).appendChild(panel);
    ui = { panel, dot, status, btn };
  }

  // Salin warna latar & teks dari kotak ketik situs supaya bar ikut tema gelap/terang situs.
  function parseRgb(str) {
    const m = /^rgba?\(([^)]+)\)$/.exec(String(str || "").trim());
    if (!m) return null;
    const p = m[1].split(/[\s,\/]+/).filter(Boolean).map(Number);
    if (p.length < 3 || p.some(Number.isNaN)) return null;
    return { r: p[0], g: p[1], b: p[2], a: p.length > 3 ? p[3] : 1 };
  }
  const lum = (c) => (0.2126 * c.r + 0.7152 * c.g + 0.0722 * c.b) / 255;
  function applyTheme(box) {
    const ed = P.editor ? P.editor() : null;
    const tc = ed ? parseRgb(getComputedStyle(ed).color) : null;
    const bc = box ? parseRgb(getComputedStyle(box).backgroundColor) : null;
    const dark = tc && tc.a > 0.5 ? lum(tc) > 0.5 : bc && bc.a > 0.5 ? lum(bc) < 0.5 : true;
    const st = ui.panel.style;
    ui.panel.dataset.theme = dark ? "dark" : "light";
    // latar: pakai warna kotak ketik, kecuali kalau nyaris putih (bar jadi tidak terlihat)
    if (bc && bc.a > 0.9 && lum(bc) < 0.5 === dark && lum(bc) < 0.96) st.setProperty("--kc-bg", "rgb(" + bc.r + ", " + bc.g + ", " + bc.b + ")");
    else st.removeProperty("--kc-bg");
    if (tc && tc.a > 0.9) st.setProperty("--kc-text", "rgb(" + tc.r + ", " + tc.g + ", " + tc.b + ")");
    else st.removeProperty("--kc-text");
  }

  // Kotak ketik situs = leluhur pertama dari editor yang sudutnya membulat.
  function composerBox() {
    let n = P.editor ? P.editor() : null;
    for (let i = 0; i < 12 && n; i++, n = n.parentElement) {
      const r = n.getBoundingClientRect();
      if (r.width >= 280 && parseFloat(getComputedStyle(n).borderTopLeftRadius) >= 10) return n;
    }
    return null;
  }

  // Bar ditempel tepat di atas kotak ketik, selebar kotak itu. Bar tetap anak <body>
  // (tidak diselipkan ke dalam halaman situs) supaya tidak mengganggu React/Angular.
  function place() {
    if (!ui) return;
    const st = ui.panel.style;
    const box = composerBox();
    applyTheme(box);
    const r = box ? box.getBoundingClientRect() : null;
    const h = ui.panel.offsetHeight || 32;
    if (!r || r.width < 280 || r.top - h - 6 < 4) {
      ui.panel.classList.add("kc-float");   // kotak ketik tidak ketemu: kembali ke pojok kanan bawah
      st.left = st.top = st.width = "";
      return;
    }
    ui.panel.classList.remove("kc-float");
    st.left = Math.round(r.left) + "px";
    st.width = Math.round(r.width) + "px";
    st.top = Math.round(r.top - h - 6) + "px";
  }

  function setStatus(kind, text) {
    if (!ui) return;
    ui.panel.dataset.state = kind;
    ui.status.textContent = text;
    ui.status.title = text;
  }

  function render() {
    if (!ui) return;
    ui.btn.replaceChildren(icon(running ? "stop" : "play"), document.createTextNode(running ? "Stop" : "Mulai"));
    ui.btn.title = running ? "Putuskan chat ini dari Kooma AI Chat" : "Sambungkan chat ini ke Kooma AI Chat";
  }

  async function init() {
    for (let i = 0; i < 60 && !P.ready(); i++) await new Promise((r) => setTimeout(r, 500));
    buildUi();
    setStatus("idle", "Belum tersambung");
    render();
    // panel hilang kalau situs menggambar ulang halamannya: pasang lagi
    place();
    setInterval(() => {
      if (!document.getElementById("kc-panel") && ui) (document.body || document.documentElement).appendChild(ui.panel);
      place();
    }, 400);
    window.addEventListener("resize", place);
    document.addEventListener("input", () => setTimeout(place, 0), true);
    // lanjutkan sesi setelah halaman dimuat ulang (mis. tab sempat dibuang Chrome)
    if (store) {
      try {
        const saved = (await store.get(KEY))[KEY];
        if (saved && saved.running && saved.path === location.pathname && location.pathname.length > 5) start(false);
      } catch (e) { /* abaikan */ }
    }
  }

  globalThis.__kcAgent = { start, stop, exchange };
  init();
})();
