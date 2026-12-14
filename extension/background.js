// KoomaConnect - background (service worker)
// Semua komunikasi ke bridge lokal lewat sini: halaman situs AI tidak pernah
// menghubungi 127.0.0.1 secara langsung. Timer juga dijalankan di sini karena
// timer di tab yang tidak terlihat diperlambat oleh Chrome.
const DEFAULT_PORT = 8877;

async function bridgeBase() {
  const { port } = await chrome.storage.local.get("port");
  const p = Number(port) || DEFAULT_PORT;
  return "http://127.0.0.1:" + p;
}

async function callBridge(path, body, timeoutMs) {
  const ctl = new AbortController();
  const timer = setTimeout(() => ctl.abort(), timeoutMs || 28000);
  try {
    const res = await fetch((await bridgeBase()) + path, {
      method: body === undefined ? "GET" : "POST",
      headers: body === undefined ? {} : { "Content-Type": "application/json" },
      body: body === undefined ? undefined : JSON.stringify(body),
      signal: ctl.signal,
      cache: "no-store",
    });
    let data = {};
    try { data = await res.json(); } catch (e) { /* bukan JSON */ }
    return { ok: res.ok, status: res.status, data };
  } catch (e) {
    return { ok: false, status: 0, error: String((e && e.message) || e) };
  } finally {
    clearTimeout(timer);
  }
}

chrome.runtime.onMessage.addListener((msg, sender, sendResponse) => {
  if (!msg || sender.id !== chrome.runtime.id) return false;
  if (msg.type === "kc-sleep") {
    setTimeout(() => sendResponse({ ok: true }), Math.max(0, Math.min(Number(msg.ms) || 0, 25000)));
    return true;
  }
  if (msg.type === "kc-api") {
    callBridge(msg.path, msg.body, msg.timeout).then(sendResponse);
    return true;
  }
  return false;
});
