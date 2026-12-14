// KoomaConnect - popup: status bridge + pengaturan port
const DEFAULT_PORT = 8877;
const dot = document.getElementById("dot");
const state = document.getElementById("state");
const portEl = document.getElementById("port");

async function check() {
  const r = await chrome.runtime.sendMessage({ type: "kc-api", path: "/status", timeout: 4000 });
  if (r && r.ok && r.data && r.data.name === "KoomaConnect") {
    dot.className = "dot ok";
    const warn = !r.data.aiChat ? " (folder ai_chat tidak ditemukan)" : !r.data.pwsh ? " (pwsh tidak ditemukan)" : "";
    state.textContent = "Bridge online v" + r.data.version + warn;
  } else {
    dot.className = "dot bad";
    state.textContent = "Bridge offline";
  }
}

chrome.storage.local.get("port").then(({ port }) => {
  portEl.value = Number(port) || DEFAULT_PORT;
  check();
});

document.getElementById("save").addEventListener("click", async () => {
  const p = Math.round(Number(portEl.value));
  if (!(p >= 1024 && p <= 65535)) return;
  await chrome.storage.local.set({ port: p });
  state.textContent = "Memeriksa bridge…";
  check();
});
