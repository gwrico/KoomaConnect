// KoomaConnect - providers/deepseek.js
// Adapter untuk chat.deepseek.com. Hanya bagian ini yang tahu bentuk halaman DeepSeek.
// Kalau DeepSeek mengubah tampilannya dan KoomaConnect berhenti bekerja, perbaiki selector di SEL.
// eslint-disable-next-line no-unused-vars
var KCProvider = (() => {
  "use strict";
  const SEL = {
    turn: ".ds-message",                 // satu giliran (pesan user ATAU jawaban AI)
    answer: ".ds-markdown",              // isi jawaban (juga dipakai di dalam kotak "berpikir")
    thinking: ".ds-think-content",       // kotak "berpikir" (bukan jawaban)
    editBox: ".ds-textarea",             // kotak edit pesan lama (bukan kotak ketik utama)
    sendBtn: ".ds-button--primary",      // tombol kirim; saat AI menjawab tombol yang sama jadi tombol stop
    disabled: "ds-button--disabled",
  };

  const visible = (el) => !!(el && el.offsetParent !== null);

  function editor() {
    const list = [...document.querySelectorAll("textarea")].filter(
      (t) => visible(t) && !t.closest(SEL.editBox) && !t.closest("#kc-panel") && !t.readOnly);
    // kotak ketik utama ada paling bawah
    return list.length ? list[list.length - 1] : null;
  }

  function sendButton() {
    let box = editor();
    for (let i = 0; i < 7 && box; i++) {
      box = box.parentElement;
      if (!box) break;
      const btns = [...box.querySelectorAll(SEL.sendBtn)].filter(visible);
      if (btns.length) return btns[btns.length - 1];
    }
    return null;
  }

  const btnEnabled = (b) => !!b && !b.classList.contains(SEL.disabled) && b.getAttribute("aria-disabled") !== "true";

  // DeepSeek memakai daftar virtual: pesan lama yang tergulung keluar layar DIHAPUS dari halaman.
  // Jadi giliran tidak bisa dihitung; sebagai gantinya kita tandai giliran yang sudah ada
  // sebelum mengirim, lalu mencari giliran baru di paling bawah.
  function mark(prompt) {
    const seen = new WeakSet();
    document.querySelectorAll(SEL.turn).forEach((t) => seen.add(t));
    return { seen, head: String(prompt || "").split("\n")[0].slice(0, 28), node: null };
  }

  const flat = (s) => String(s || "").replace(/\s+/g, " ").trim();

  function hasNew(mk) {
    const turns = document.querySelectorAll(SEL.turn);
    return turns.length > 0 && !mk.seen.has(turns[turns.length - 1]);
  }

  // Elemen jawaban AI untuk pesan yang baru kita kirim (null kalau belum ada).
  function replyAfter(mk) {
    const turns = document.querySelectorAll(SEL.turn);
    const last = turns[turns.length - 1];
    if (!last || mk.seen.has(last)) return null;
    if (!mk.node || !mk.node.isConnected || mk.node !== last) {
      if (!mk.node) {
        // pastikan giliran di atasnya memang pesan yang baru kita kirim
        const prev = turns[turns.length - 2];
        if (!prev || !flat(prev.textContent).includes(flat(mk.head))) return null;
      }
      mk.node = last;
    }
    const answers = [...last.querySelectorAll(SEL.answer)].filter((m) => !m.closest(SEL.thinking));
    return answers.length ? answers[answers.length - 1] : null;
  }

  // true = masih menjawab, false = selesai, null = tidak bisa dipastikan
  function isGenerating() {
    const ed = editor();
    const btn = sendButton();
    if (!ed || !btn) return null;
    if (ed.value.trim() !== "") return null;      // ada ketikan: tombol aktif belum tentu berarti stop
    return btnEnabled(btn);                       // kotak kosong + tombol aktif = tombol stop
  }

  async function setInput(text) {
    const ed = editor();
    if (!ed) return false;
    const setter = Object.getOwnPropertyDescriptor(HTMLTextAreaElement.prototype, "value").set;
    ed.focus();
    setter.call(ed, text);
    ed.dispatchEvent(new Event("input", { bubbles: true }));
    ed.dispatchEvent(new Event("change", { bubbles: true }));
    return ed.value === text;
  }

  function pressEnter(el) {
    const o = { key: "Enter", code: "Enter", keyCode: 13, which: 13, bubbles: true, cancelable: true };
    el.dispatchEvent(new KeyboardEvent("keydown", o));
    el.dispatchEvent(new KeyboardEvent("keyup", o));
  }

  function click(el) {
    for (const t of ["pointerdown", "mousedown", "pointerup", "mouseup", "click"]) {
      el.dispatchEvent(new MouseEvent(t, { bubbles: true, cancelable: true, view: window }));
    }
  }

  // cara: 0 = tekan Enter, 1 = klik tombol kirim
  function submit(way) {
    const ed = editor();
    if (!ed) return false;
    if (way === 1) {
      const btn = sendButton();
      if (!btnEnabled(btn)) return false;
      click(btn);
      return true;
    }
    pressEnter(ed);
    return true;
  }

  function inputEmpty() {
    const ed = editor();
    return !ed || ed.value.trim() === "";
  }

  function stop() {
    if (isGenerating() === true) click(sendButton());
  }

  const md = {
    skip: ".md-code-block-banner-wrap, .md-code-block-banner, .ds-think-content",
    codeLabel(pre) {
      const wrap = pre.closest(".md-code-block");
      const label = wrap && wrap.querySelector(".md-code-block-banner-wrap span");
      return label ? label.textContent : "";
    },
  };

  const newChatUrl = () => location.origin + "/";

  return { id: "deepseek", agent: "DeepSeek", ready: () => !!editor(), newChatUrl, editor, mark, hasNew, replyAfter, isGenerating, setInput, submit, inputEmpty, stop, md };
})();
