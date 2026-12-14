// KoomaConnect - core/md.js
// Mengubah isi jawaban AI (elemen DOM) menjadi teks Markdown, supaya blok kode,
// daftar, dan huruf tebal tetap utuh saat dikirim ke Kooma AI Chat.
// Tidak memakai innerHTML sama sekali (aman untuk situs dengan Trusted Types).
// eslint-disable-next-line no-unused-vars
var KCMd = (() => {
  "use strict";
  const DROP = new Set(["script", "style", "button", "svg", "noscript", "template", "img", "textarea", "input", "select"]);
  const BLOCKS = new Set(["div", "section", "article", "header", "footer", "main", "figure", "details", "summary"]);

  function toMarkdown(root, opts) {
    opts = opts || {};
    const skip = opts.skip || "";
    const codeBlocks = [];

    function codeLang(pre) {
      let lang = "";
      const code = pre.querySelector("code[class*='language-']") || (pre.matches("[class*='language-']") ? pre : null);
      if (code) {
        const m = /language-([A-Za-z0-9+#_.-]+)/.exec(code.className || "");
        if (m) lang = m[1];
      }
      if (!lang && typeof opts.codeLabel === "function") {
        try { lang = opts.codeLabel(pre) || ""; } catch (e) { lang = ""; }
      }
      lang = String(lang).trim().toLowerCase();
      return /^[a-z0-9+#_.-]{1,20}$/.test(lang) ? lang : "";
    }

    function fence(pre) {
      const code = (pre.textContent || "").replace(/ /g, " ").replace(/\n+$/, "");
      const lang = codeLang(pre);
      codeBlocks.push({ lang, code });
      return "\n\n\u0000CB" + (codeBlocks.length - 1) + "\u0000\n\n";
    }

    function kids(n) {
      let s = "";
      for (const c of n.childNodes) s += walk(c);
      return s;
    }

    function wrap(mark, text) {
      const m = /^(\s*)([\s\S]*?)(\s*)$/.exec(text);
      return m[2] ? m[1] + mark + m[2] + mark + m[3] : text;
    }

    function list(n, ordered) {
      let i = parseInt(n.getAttribute("start"), 10) || 1;
      const out = [];
      for (const li of n.children) {
        if (li.tagName !== "LI") continue;
        const body = kids(li).trim().replace(/\n{2,}/g, "\n");
        const lines = body.split("\n");
        const mark = ordered ? i++ + ". " : "- ";
        out.push(mark + lines[0] + lines.slice(1).map((l) => "\n" + (l ? "   " + l : "")).join(""));
      }
      return out.join("\n");
    }

    function table(n) {
      const rows = [];
      for (const tr of n.querySelectorAll("tr")) {
        const cells = [...tr.children].filter((c) => c.tagName === "TD" || c.tagName === "TH")
          .map((c) => kids(c).replace(/\s*\n+\s*/g, " ").replace(/\|/g, "\\|").trim());
        if (cells.length) rows.push(cells);
      }
      if (!rows.length) return "";
      const width = Math.max(...rows.map((r) => r.length));
      const line = (r) => "| " + Array.from({ length: width }, (_, k) => r[k] || "").join(" | ") + " |";
      return [line(rows[0]), "|" + " --- |".repeat(width), ...rows.slice(1).map(line)].join("\n");
    }

    function walk(n) {
      if (n.nodeType === 3) return n.nodeValue.replace(/ /g, " ").replace(/[ \t\r\n]+/g, " ");
      if (n.nodeType !== 1) return "";
      const tag = n.tagName.toLowerCase();
      if (DROP.has(tag)) return "";
      if (skip && n.matches(skip)) return "";
      if (tag === "br") return "\n";
      if (tag === "pre") return fence(n);
      if (tag === "p") return "\n\n" + kids(n).trim() + "\n\n";
      if (/^h[1-6]$/.test(tag)) return "\n\n" + "#".repeat(Number(tag[1])) + " " + kids(n).trim() + "\n\n";
      if (tag === "strong" || tag === "b") return wrap("**", kids(n));
      if (tag === "em" || tag === "i") return wrap("*", kids(n));
      if (tag === "del" || tag === "s") return wrap("~~", kids(n));
      if (tag === "code") {
        const t = n.textContent || "";
        return t ? "`" + t + "`" : "";
      }
      if (tag === "a") {
        const t = kids(n).trim();
        const href = n.getAttribute("href") || "";
        if (!t) return "";
        return /^https?:\/\//i.test(href) && href !== t ? "[" + t + "](" + href + ")" : t;
      }
      if (tag === "ul" || tag === "ol") return "\n\n" + list(n, tag === "ol") + "\n\n";
      if (tag === "blockquote") {
        return "\n\n" + kids(n).trim().replace(/\n{3,}/g, "\n\n").split("\n").map((l) => "> " + l).join("\n") + "\n\n";
      }
      if (tag === "hr") return "\n\n---\n\n";
      if (tag === "table") return "\n\n" + table(n) + "\n\n";
      if (tag === "thead" || tag === "tbody" || tag === "tr" || tag === "td" || tag === "th") return kids(n);
      if (BLOCKS.has(tag)) return "\n\n" + kids(n) + "\n\n";
      return kids(n);
    }

    let md = walk(root);
    md = md.split("\n").map((l) => l.replace(/[ \t]+$/, "")).join("\n");
    md = md.replace(/\n{3,}/g, "\n\n").trim();
    md = md.replace(/\u0000CB(\d+)\u0000/g, (_, i) => {
      const b = codeBlocks[Number(i)];
      const ticks = b.code.includes("```") ? "````" : "```";
      return ticks + b.lang + "\n" + b.code + "\n" + ticks;
    });
    return { md, codeBlocks };
  }

  // Cari panggilan alat di jawaban AI: blok kode berisi JSON {"tool":"nama","args":{...}}.
  function findToolCall(result) {
    const tryParse = (s) => {
      s = String(s || "").trim();
      if (!s.startsWith("{")) return null;
      try {
        const o = JSON.parse(s);
        // format baru {"cmd":...}; format lama {"tool":...} tetap diterima
        const name = o && typeof o === "object" ? (typeof o.cmd === "string" ? o.cmd : o.tool) : null;
        if (typeof name === "string" && name.trim()) {
          return { tool: name.trim(), args: o.args && typeof o.args === "object" ? o.args : {} };
        }
      } catch (e) { /* bukan JSON */ }
      return null;
    };
    // Blok kode SETELAH blok kc ikut dikirim: dipakai write_file (isi file) dan edit_file (lama, baru).
    const list = result.codeBlocks || [];
    for (let i = 0; i < list.length; i++) {
      const b = list[i];
      if (b.lang && !["kc", "json", ""].includes(b.lang)) continue;
      const c = tryParse(b.code);
      if (c) {
        c.blocks = list.slice(i + 1).map((x) => x.code);
        return c;
      }
    }
    const whole = tryParse(result.md);
    if (whole) { whole.blocks = []; return whole; }
    // AI kadang membungkus perintahnya dengan tag <kc>...</kc> (bukan blok kode): tetap dikenali.
    // Blok kode yang ada di jawaban itu dipakai sebagai isi (write_file / edit_file).
    const tagged = /<kc>\s*(\{[\s\S]*?\})\s*<\/kc>/i.exec(result.md || "");
    if (tagged) {
      const c = tryParse(tagged[1]);
      if (c) { c.blocks = list.map((x) => x.code); return c; }
    }
    return null;
  }

  // Jawaban yang tampaknya berisi panggilan alat tetapi JSON-nya tidak utuh (terpotong/rusak).
  function looksBrokenToolCall(result) {
    if (findToolCall(result)) return false;
    if ((result.codeBlocks || []).some((b) => b.lang === "kc")) return true;
    return /```\s*kc\b/.test(result.md || "") || /<\/?kc>/i.test(result.md || "") || /\{\s*"(cmd|tool)"\s*:\s*"/.test(result.md || "");
  }

  return { toMarkdown, findToolCall, looksBrokenToolCall };
})();
