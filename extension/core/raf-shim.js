// KoomaConnect - core/raf-shim.js  (jalan di dunia halaman / "MAIN world", khusus DeepSeek)
//
// Masalah: DeepSeek menggambar teks jawaban lewat requestAnimationFrame. Di tab yang tidak
// terlihat, Chrome TIDAK menjalankan requestAnimationFrame, jadi teks di halaman berhenti di
// tengah jalan padahal jawabannya sudah selesai. KoomaConnect lalu membaca teks yang terpotong.
//
// Solusi: semua callback requestAnimationFrame dicatat. Saat tab tersembunyi dan KoomaConnect
// sedang menunggu jawaban, core/agent.js mengirim event "kc-raf-flush" dan callback yang
// tertunda dijalankan di sini. Saat tab terlihat, semuanya berjalan seperti biasa.
(() => {
  "use strict";
  if (window.__kcRafShim) return;
  window.__kcRafShim = true;

  const realRaf = window.requestAnimationFrame.bind(window);
  const realCancel = window.cancelAnimationFrame.bind(window);
  const pending = new Map(); // id -> callback

  window.requestAnimationFrame = function (cb) {
    let id = 0;
    id = realRaf((t) => {
      pending.delete(id);
      cb(t);
    });
    pending.set(id, cb);
    return id;
  };

  window.cancelAnimationFrame = function (id) {
    pending.delete(id);
    return realCancel(id);
  };

  window.addEventListener("kc-raf-flush", () => {
    if (!document.hidden) return;
    const t0 = performance.now();
    // callback boleh meminta frame berikutnya; dibatasi supaya animasi tanpa akhir tidak memacetkan tab
    for (let round = 0; round < 400 && pending.size && performance.now() - t0 < 40; round++) {
      for (const [id, cb] of [...pending]) {
        if (!pending.has(id)) continue;
        pending.delete(id);
        realCancel(id);
        try { cb(performance.now()); } catch (e) { setTimeout(() => { throw e; }); }
      }
    }
  });
})();
