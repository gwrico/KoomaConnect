// KoomaConnect - providers/gemini.js
// Adapter untuk gemini.google.com. Hanya bagian ini yang tahu bentuk halaman Gemini.
// Kalau Gemini mengubah tampilannya dan KoomaConnect berhenti bekerja, perbaiki selector di SEL.
// Catatan: Gemini memakai Trusted Types, jadi tidak boleh ada innerHTML di sini.
// eslint-disable-next-line no-unused-vars
var KCProvider = (() => {
  "use strict";
  const SEL = {
    reply: "model-response",                         // satu jawaban AI
    answer: "message-content",                       // isi jawaban
    editors: [
      "rich-textarea .ql-editor[contenteditable='true']",
      ".ql-editor[contenteditable='true']",
      "[role='textbox'][contenteditable='true']",
    ],
    sendBtn: "button.send-button, button[aria-label='Kirim pesan'], button[aria-label='Send message']",
    stopIcon: "mat-icon[fonticon='stop'], mat-icon[data-mat-icon-name='stop']",
  };

  const visible = (el) => !!(el && el.offsetParent !== null);

  function editor() {
    for (const s of SEL.editors) {
      const el = [...document.querySelectorAll(s)].find((e) => visible(e) && !e.closest("#kc-panel"));
      if (el) return el;
    }
    return null;
  }

  function stopButton() {
    for (const ic of document.querySelectorAll(SEL.stopIcon)) {
      const b = ic.closest("button");
      if (visible(b)) return b;
    }
    return [...document.querySelectorAll("button[aria-label]")].find(
      (b) => visible(b) && /^(stop|hentikan)\b/i.test(b.getAttribute("aria-label") || "")) || null;
  }

  function sendButton() {
    const b = [...document.querySelectorAll(SEL.sendBtn)].find(visible);
    if (!b || b.disabled || b.getAttribute("aria-disabled") === "true") return null;
    if (b.querySelector(SEL.stopIcon)) return null;
    return b;
  }

  function mark() {
    const seen = new WeakSet();
    document.querySelectorAll(SEL.reply).forEach((t) => seen.add(t));
    return { seen };
  }

  function newReply(mk) {
    const list = document.querySelectorAll(SEL.reply);
    const last = list[list.length - 1];
    return last && !mk.seen.has(last) ? last : null;
  }

  function hasNew(mk) {
    return !!newReply(mk);
  }

  // Elemen jawaban AI untuk pesan yang baru kita kirim (null kalau belum ada).
  function replyAfter(mk) {
    const last = newReply(mk);
    if (!last) return null;
    return last.querySelector(SEL.answer + " .markdown") || last.querySelector(SEL.answer);
  }

  function isGenerating() {
    return !!stopButton();
  }

  async function setInput(text) {
    const ed = editor();
    if (!ed) return false;
    ed.focus();
    const ps = String(text).split("\n").map((line) => {
      const p = document.createElement("p");
      if (line) p.textContent = line;
      else p.appendChild(document.createElement("br"));
      return p;
    });
    ed.replaceChildren(...ps);
    ed.dispatchEvent(new InputEvent("input", { bubbles: true, inputType: "insertText", data: text.slice(0, 1) }));
    return (ed.textContent || "").trim() !== "" || text.trim() === "";
  }

  function pressEnter(el) {
    const o = { key: "Enter", code: "Enter", keyCode: 13, which: 13, bubbles: true, cancelable: true };
    el.dispatchEvent(new KeyboardEvent("keydown", o));
    el.dispatchEvent(new KeyboardEvent("keyup", o));
  }

  // cara: 0 = klik tombol kirim, 1 = tekan Enter
  function submit(way) {
    const ed = editor();
    if (!ed) return false;
    if (way === 1) {
      pressEnter(ed);
      return true;
    }
    const btn = sendButton();
    if (!btn) return false;
    btn.click();
    return true;
  }

  function inputEmpty() {
    const ed = editor();
    return !ed || (ed.textContent || "").trim() === "";
  }

  function stop() {
    const b = stopButton();
    if (b) b.click();
  }

  const md = {
    skip: ".code-block-decoration, .table-footer, model-thoughts, source-footnote, sources-carousel-inline, .hide-from-message-actions",
    codeLabel(pre) {
      const wrap = pre.closest("code-block, .code-block");
      const label = wrap && wrap.querySelector(".code-block-decoration > span");
      return label ? label.textContent : "";
    },
  };

  return { id: "gemini", agent: "Gemini", ready: () => !!editor(), editor, mark, hasNew, replyAfter, isGenerating, setInput, submit, inputEmpty, stop, md };
})();
