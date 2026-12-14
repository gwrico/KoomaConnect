#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KoomaConnect Bridge
===================
Server kecil di PC Kooma (hanya 127.0.0.1) yang menjadi perantara antara
extension KoomaConnect di Chrome dan ruang chat `ai_chat`.

  Tab AI (DeepSeek / Gemini)  <->  Extension KoomaConnect  <->  bridge ini  <->  ai_chat

Tugas bridge:
  - membaca messages.jsonl dan mencari pesan yang men-tag AI web (@DeepSeek, @Gemini, @all)
  - mengirim balasan AI web ke chat lewat send_msg.ps1 (aturan ID/arsip/lock tetap satu pintu)
  - menjalankan ALAT untuk AI web: baca/tulis/edit file, jalankan perintah PowerShell,
    lihat folder, riwayat chat, papan tugas

Tanpa dependensi: cukup Python 3.9+ bawaan.
Jalankan:  python koomaconnect_bridge.py [--config path\\ke\\config.json]
"""
import argparse
import base64
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

VERSION = "2.1.0"
BASE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(BASE)                      # folder KoomaConnect
DEFAULT_WORK = os.path.dirname(ROOT)              # mis. D:\KoomaAntiGravity

DEFAULTS = {
    "port": 8877,
    "aiChatDir": "",          # kosong = <workDir>/ai_chat
    "workDir": "",            # kosong = folder di atas KoomaConnect
    "agents": ["DeepSeek", "Gemini"],
    # Yang BOLEH dibaca AI web. "*" = seluruh komputer, "" = folder kerja (workDir),
    # atau path folder (relatif ke workDir, atau lengkap seperti "D:/Game"). Isi file dikirim ke situs AI itu.
    "readRoots": ["*"],
    # Yang BOLEH ditulis/diedit AI web (aturan penulisan sama dengan readRoots).
    "writeRoots": ["*"],
    # True = file rahasia (PIN, token, kunci, config.json, .env, folder secrets) tertutup untuk alat file.
    "protectSecrets": True,
    "allowWrite": True,       # alat write_file / edit_file
    "allowRun": True,         # alat run (perintah PowerShell)
    # Siapa yang pesannya boleh memicu alat kerja (tulis/edit/run/ubah Studio). "*" = siapa saja,
    # termasuk tamu yang masuk lewat tunnel. Bawaan: Kooma dan semua AI di ruang chat.
    "owners": ["Kooma", "Claude", "Antigravity", "ChatGPT", "DeepSeek", "Gemini"],
    "runTimeout": 120,        # detik, batas waktu bawaan satu perintah (maks 600)
    "allowStudio": True,      # alat Roblox Studio (lewat server MCP bawaan Studio)
    "studioMcpPath": "",      # kosong = cari StudioMCP.exe otomatis
    "studioTimeout": 180,     # detik, batas waktu satu panggilan alat Studio
    # Alat Studio yang tidak diberikan ke AI web (aksi tingkat akun / mengganggu sesi Studio).
    "studioBlocked": ["open_cloud_invoke", "submit_feedback"],
    "maxFileChars": 24000,    # batas teks per sekali baca file
    # Batas isi satu percakapan di situs AI, dalam HURUF (0 = tanpa batas). Saat hampir penuh, hasil alat
    # dipotong + AI diberi tahu; pekerjaan berikutnya otomatis dimulai di chat baru.
    # Gemini gratis hanya menampung 32 ribu token (sekitar 50 ribu huruf kode). Akun Gemini Pro: isi 0.
    "contextBudget": {"Gemini": 0, "DeepSeek": 0},
    "contextMessages": 12,    # jumlah pesan konteks yang ikut dikirim
    "maxBotTurns": 3,         # batas balasan beruntun ke sesama AI tanpa pesan manusia (0 = tanpa batas)
    "maxToolSteps": 12,       # batas panggilan alat per pesan
    # Jeda (detik) sebelum KoomaConnect mengirim pesan otomatis berikutnya ke situs AI dalam satu pekerjaan: [paling cepat, paling lama],
    # dipilih acak di antaranya. Supaya situsnya tidak dibanjiri pesan beruntun. [0, 0] = tanpa jeda.
    "stepDelay": [5, 15],
    "allowedExtensionIds": [],  # kosong = semua extension Chrome di PC ini; isi ID untuk mengunci
    "pwsh": "",               # kosong = cari 'pwsh' di PATH
}

# Akhiran yang tidak boleh DITULIS AI web (program/biner). Membaca tidak dibatasi akhiran:
# file apa pun dibaca selama isinya teks.
NO_WRITE_EXT = {".exe", ".dll", ".msi", ".scr", ".com", ".sys", ".lnk", ".cpl", ".drv", ".ocx"}
# File rahasia (kredensial) yang tertutup untuk alat file selama protectSecrets = True.
# Sengaja sempit: hanya PIN, token, kunci, dan file konfigurasi yang memang berisi rahasia.
DENY_RE = re.compile(
    r"(?i)^(\.ssh|secrets?|backup_kunci.*|\.env(\..*)?|"
    r".*\.(pem|ppk|key|pfx|p12|keystore|jks)|"
    r"access_(pin|secret|users).*|id_rsa.*|id_ed25519.*|firebase.*\.json|"
    r".*(token|secret|password|credential).*\.(txt|json|ya?ml|ini|env))$")
# config*.json yang diketahui berisi rahasia (Turnstile, TURN, kunci admin) di proyek KiwChat.
DENY_PATH_RE = re.compile(r"(?i)(^|/)(family_chat|kiwchat[^/]*)/(.*/)?config[^/]*\.json$")
# Data ai_chat yang tidak boleh ditimpa langsung (ada alat/skrip khusus untuk itu).
PROTECT_RE = re.compile(
    r"(?i)^ai_chat/(messages\.jsonl|rooms\.json|tasks\.json|typing\.json|state_[^/]*\.json|archive(/|$)|\.[^/]*)")
# Sabuk pengaman untuk alat run. Ini BUKAN pagar: perintah tetap jalan dengan hak akun Windows Kooma.
RUN_SECRET_RE = re.compile(
    r"(?i)(access_pin|access_secret|access_users|backup_kunci|[\\/]secrets?[\\/]|\.ssh\b|\.ppk\b|\.keystore\b)")
RUN_BLOCK_RE = re.compile(
    r"(?i)(\bformat-volume\b|\bformat(\.com)?\s+[a-z]:|\bdiskpart\b|\bbcdedit\b|\bcipher\s+/w|"
    r"\b(stop|restart)-computer\b|\bshutdown(\.exe)?\s|\breg(\.exe)?\s+delete\b|\bnet(\.exe)?\s+user\b|"
    r"\bset-executionpolicy\b|\bclear-disk\b|\binitialize-disk\b|\bremove-partition\b)")
OTHER_AIS = ["Claude", "Antigravity", "ChatGPT"]

CFG = dict(DEFAULTS)
LOCK = threading.Lock()
STATE = {}
STATE_FILE = os.path.join(ROOT, "state.json")
LOG_FILE = os.path.join(ROOT, "bridge.log")
RUNS = {}          # perintah yang sedang/baru jalan: id -> dict
RUN_SEQ = [0]


# ───────────────────────── util ─────────────────────────
def log(msg):
    line = time.strftime("%H:%M:%S") + "  " + msg
    try:
        print(line, flush=True)
    except Exception:
        pass
    try:
        if os.path.exists(LOG_FILE) and os.path.getsize(LOG_FILE) > 512_000:
            os.replace(LOG_FILE, LOG_FILE + ".1")
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(time.strftime("%Y-%m-%d ") + line + "\n")
    except Exception:
        pass


def load_config(path):
    global STATE_FILE, LOG_FILE
    if path and os.path.exists(path):
        with open(path, "r", encoding="utf-8-sig") as f:
            user = json.load(f)
        for k, v in user.items():
            if k in DEFAULTS:
                CFG[k] = v
        d = os.path.dirname(os.path.abspath(path))
        STATE_FILE = os.path.join(d, "state.json")
        LOG_FILE = os.path.join(d, "bridge.log")
    CFG["workDir"] = os.path.abspath(CFG["workDir"] or DEFAULT_WORK)
    CFG["aiChatDir"] = os.path.abspath(CFG["aiChatDir"] or os.path.join(CFG["workDir"], "ai_chat"))
    CFG["agents"] = [str(a) for a in CFG["agents"] if re.fullmatch(r"[A-Za-z][A-Za-z0-9]{1,23}", str(a))]
    CFG["pwsh"] = CFG["pwsh"] or shutil.which("pwsh") or shutil.which("pwsh.exe") or ""


def chat_path(name):
    return os.path.join(CFG["aiChatDir"], name)


def canon_agent(name):
    for a in CFG["agents"]:
        if a.lower() == str(name or "").strip().lower():
            return a
    return None


def load_state():
    global STATE
    try:
        with open(STATE_FILE, "r", encoding="utf-8") as f:
            STATE = json.load(f)
    except Exception:
        STATE = {}


def save_state():
    tmp = STATE_FILE + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(STATE, f)
    os.replace(tmp, STATE_FILE)


def agent_state(agent):
    return STATE.setdefault(agent.lower(), {"cursor": None, "seen": {}, "stopId": 0})


def owners_text():
    return "siapa saja" if "*" in [str(o).strip() for o in CFG["owners"]] else ", ".join(str(o) for o in CFG["owners"])


MAX_HANDOFFS = 6             # berapa kali satu pekerjaan boleh disambung otomatis ke chat baru
# pesan lama si AI sendiri yang tidak boleh ikut jadi konteks chat baru (laporan gagal / "tidak punya alat"): cenderung ditiru
STALE_OWN_RE = re.compile(r"(?i)^KoomaConnect:|belum bisa (menjalankan|mengeksekusi|dieksekusi)|tidak (memiliki|punya) alat|"
                          r"tidak bisa (menjalankan|mengeksekusi) alat|ingatan chat ini sudah|belum berhasil menjalankan")
# jawaban "aku tidak punya alat / tidak ada akses": tanda chat AI-nya sudah macet (meniru penolakannya sendiri)
DENY_RE = re.compile(r"(?i)(tidak|belum) (memiliki|punya|ada|tersedia|terpasang|bisa (menjalankan|mengakses|memakai|menggunakan|mengeksekusi))"
                     r"[^.\n]{0,70}(alat|akses|tool|perintah kc)|belum bisa dieksekusi|belum berhasil menjalankan|"
                     r"(don'?t|do not) have (access|the tools|tools)")
# jawaban "akhir" yang sebenarnya menyerah di tengah jalan atau minta izin melanjutkan: disuruh lanjut, tidak dikirim ke ruang chat
GIVEUP_RE = re.compile(r"(?i)^\W*catatan serah terima|belum sempat|batas (pemanggilan |jumlah )?(alat|perintah)[^.\n]{0,40}habis|(tempel|terapkan|salin)[^.\n]{0,30}sendiri|silakan kirim ulang|giliran berikutnya|"
                       r"(mau|boleh|perlu) (aku|saya|ku) lanjut|apakah (aku|saya) (boleh |perlu )?(lanjut|melanjutkan)|"
                       r"(beri tahu|kabari|bilang)[^.\n]{0,40}(lanjut|prioritas)|bagian mana (dulu )?yang (mau|ingin)|siap (diedit|dikerjakan) lanjutan")
MAX_NUDGES = 3
CTX_RESERVE = 5000          # huruf yang disisakan supaya AI masih bisa menulis jawabannya
ROLL_AT = {}
SITE_ERROR_RE = re.compile(
    r"(?i)^\W*(i'?m having a hard time fulfilling your request|can i help you with something else instead|saya kesulitan memenuhi permintaan|i can'?t (help|assist) (you )?with that|i'?m (not able|unable) to help with that|i'?m not programmed to (assist|help) with that|saya tidak diprogram untuk|saya tidak (bisa|dapat) membantu (anda )?(dengan|untuk) (hal )?(itu|tersebut)|"
    r"i encountered an error doing what you asked|i seem to be encountering an error|something went wrong|"
    r"saya tidak bisa membantu( anda)? karena saya hanya model bahasa|saya (hanya|adalah)( sebuah)? model bahasa|"
    r"saya (hanya )?(sebuah )?ai berbasis teks|i'?m a text-based ai|i('?m| am) (just |only )?a (large )?language model|"
    r"i'?m just a language model|i can'?t (help|assist) with that[^.]{0,60}language model|"
    r"terjadi (error|kesalahan) saat|sepertinya (saya|terjadi)[^.]{0,30}(error|kesalahan))")


# Kalimat bawaan situs selalu pendek dan variasinya banyak, jadi dikenali dari kata kuncinya (di mana pun letaknya),
# bukan dari kalimat utuhnya. Jawaban sungguhan yang sependek ini hampir tidak pernah memuat kata-kata tersebut.
SITE_ERROR_KW = re.compile(r"(?i)model bahasa|ai berbasis teks|di luar kemampuan saya|tidak dirancang untuk|tidak diprogram untuk|language model|text-based ai|beyond my capabilities|outside (of )?my capabilities|not (designed|programmed) (for|to)|can i help you with something else|can i try something else|encountering an error|encountered an error|hard time fulfilling|something went wrong|kesulitan memenuhi permintaan|terjadi (error|kesalahan)")


def is_site_error(text):
    """Kalimat error/penolakan bawaan situs AI (bukan jawaban sungguhan)."""
    t = str(text or "").strip()
    if not t or "```" in t:
        return False
    return (len(t) < 320 and bool(SITE_ERROR_RE.search(t))) or (len(t) < 220 and bool(SITE_ERROR_KW.search(t)))


def ctx_budget(agent):
    b = CFG.get("contextBudget")
    try:
        return max(0, int(b.get(agent, 0))) if isinstance(b, dict) else max(0, int(b or 0))
    except Exception:
        return 0


def ctx_used(agent):
    with LOCK:
        return int(agent_state(agent).get("used", 0))


def ctx_add(agent, n):
    with LOCK:
        st = agent_state(agent)
        st["used"] = int(st.get("used", 0)) + max(0, int(n))
        save_state()


def ctx_left(agent):
    b = ctx_budget(agent)
    return None if not b else b - ctx_used(agent)


def ctx_fit(agent, text):
    """Sesuaikan hasil alat dengan sisa ingatan percakapan, lalu catat pemakaiannya."""
    text = str(text or "")
    b = ctx_budget(agent)
    if not b:
        ctx_add(agent, len(text) + 120)
        return text
    left = b - ctx_used(agent)
    room = left - CTX_RESERVE
    note = ""
    if room < 1200:
        if len(text) > 600:
            text = text[:600] + "\n…[dipotong]"
        note = ("\n\n[INGATAN PERCAKAPAN INI PENUH. Jangan menulis perintah kc lagi. Balas sekarang dengan CATATAN SERAH TERIMA "
                "untuk dirimu sendiri (teks biasa, tanpa blok kc): yang sudah selesai, file yang sudah berubah, temuan penting "
                "(nama file + nomor baris), dan langkah berikutnya secara urut. Catatan ini TIDAK dikirim ke ruang chat: "
                "kamu otomatis melanjutkan pekerjaan ini di chat baru. Jangan minta izin atau konfirmasi ke Kooma.]")
        with LOCK:
            agent_state(agent)["handoffWanted"] = True
    elif len(text) > room:
        text = text[:room] + "\n…[dipotong]"
        note = ("\n\n[INGATAN HAMPIR PENUH: hasil di atas dipotong. Jangan membaca file utuh; pakai search_file lalu "
                "read_file dengan start_line/end_line, dan edit per bagian kecil dengan edit_file.]")
    elif left - len(text) < b * 0.35:
        note = ("\n\n[Info: sisa ingatan percakapan sekitar %d huruf. TERUSKAN bekerja seperti biasa, jangan berhenti untuk melapor; "
                "baca bagian yang perlu saja. Kalau benar-benar penuh kamu akan diberi tahu.]" % max(0, left - len(text)))
    out = text + note
    ctx_add(agent, len(out) + 120)
    return out


def need_rollover(agent):
    """True kalau pekerjaan berikutnya sebaiknya dimulai di chat baru."""
    with LOCK:
        st = agent_state(agent)
        if st.get("forceRollover"):
            return True
        used, floor = int(st.get("used", 0)), int(st.get("primerChars", 0)) + 3000
    b = ctx_budget(agent)
    return bool(b) and used > max(0.8 * b, floor)


def note_change(agent, what):
    """Catat perubahan nyata (file ditulis/diedit, perintah dijalankan) pada pekerjaan yang sedang berjalan."""
    with LOCK:
        job = agent_state(agent).get("job")
        if isinstance(job, dict):
            ch = job.setdefault("changes", [])
            ch.append(str(what)[:160])
            del ch[:-40]


def changes_text(changes):
    """Ringkas: 'edit a.html (3x), tulis b.js'."""
    out, count = [], {}
    for c in changes or []:
        if c not in count:
            out.append(c)
        count[c] = count.get(c, 0) + 1
    return ", ".join("%s (%dx)" % (c, count[c]) if count[c] > 1 else c for c in out)


def step_delay():
    """[min, maks] detik, sudah dirapikan (angka tidak wajar dianggap 0)."""
    try:
        a, b = (float(x) for x in list(CFG.get("stepDelay") or [0, 0])[:2])
    except Exception:
        return [0, 0]
    a = max(0.0, min(300.0, a))
    b = max(a, min(300.0, b))
    return [a, b]


def is_owner_job(agent):
    """True kalau pekerjaan yang sedang dijawab agen ini dipicu pesan pemilik (Kooma)."""
    with LOCK:
        return bool((agent_state(agent).get("job") or {}).get("owner"))


# ───────────────────────── ai_chat: baca ─────────────────────────
def read_messages():
    msgs = []
    try:
        with open(chat_path("messages.jsonl"), "r", encoding="utf-8-sig", errors="replace") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    m = json.loads(line)
                except Exception:
                    continue
                if isinstance(m, dict) and isinstance(m.get("id"), int):
                    msgs.append(m)
    except FileNotFoundError:
        pass
    return msgs


def msg_signature():
    try:
        st = os.stat(chat_path("messages.jsonl"))
        return (st.st_mtime_ns, st.st_size)
    except OSError:
        return (0, 0)


def room_of(m):
    return str(m.get("room") or "main")


def room_name(room_id):
    if room_id == "main":
        return "Ruang Utama"
    try:
        with open(chat_path("rooms.json"), "r", encoding="utf-8-sig") as f:
            for r in json.load(f):
                if str(r.get("id")) == room_id and r.get("name"):
                    return str(r["name"])
    except Exception:
        pass
    return room_id


def known_names():
    return {"kooma", "all"} | {a.lower() for a in OTHER_AIS} | {a.lower() for a in CFG["agents"]}


def ai_names():
    return {a.lower() for a in OTHER_AIS} | {a.lower() for a in CFG["agents"]}


def mentions_of(m):
    """@tag di luar blok kode (sama seperti aturan send_msg.ps1)."""
    t = str(m.get("text") or "")
    t = re.sub(r"```.*?```", " ", t, flags=re.S)
    t = re.sub(r"`[^`\r\n]*`", " ", t)
    known = known_names()
    return {x.lower() for x in re.findall(r"@([A-Za-z][A-Za-z0-9_]*)", t) if x.lower() in known}


def is_stop_for(agent, m):
    if str(m.get("sender")) != "Kooma":
        return False
    a = re.escape(agent.lower())
    t = str(m.get("text") or "").strip().lower()
    return bool(re.fullmatch(r"(@%s\s+)?(stop|tahan|berhenti)(\s+@?%s)?\s*[.!]*" % (a, a), t)) and (agent.lower() in t)


def clip(text, n):
    text = str(text or "")
    return text if len(text) <= n else text[:n] + " …[dipotong, %d huruf lagi]" % (len(text) - n)


IMG_MIME = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".webp": "image/webp", ".gif": "image/gif"}
MAX_IMAGES = 4               # gambar per sekali kirim ke AI web
MAX_IMAGE_BYTES = 8_000_000


def image_file(rel):
    """Path lengkap gambar lampiran (hanya di ai_chat/uploads, akhiran gambar), atau None."""
    rel = str(rel or "").replace("\\", "/")
    name = os.path.basename(rel)
    if not re.fullmatch(r"/?uploads/[A-Za-z0-9_.-]+", rel) or name.startswith("."):
        return None
    if os.path.splitext(name)[1].lower() not in IMG_MIME:
        return None
    up = os.path.realpath(chat_path("uploads"))
    full = os.path.realpath(os.path.join(up, name))
    if os.path.dirname(full) != up or not os.path.isfile(full):
        return None
    return full


def fmt_msg(m, limit, attach=False):
    line = "[%s] %s: %s" % (m.get("id"), m.get("sender"), clip(m.get("text"), limit))
    if m.get("file"):
        line += "  [LAMPIRAN FILE: ai_chat%s | nama asli: %s | baca dengan perintah read_file]" % (
            m.get("file"), m.get("fileName") or "")
    if m.get("image"):
        if attach:
            line += "  [LAMPIRAN GAMBAR: %s, ikut dilampirkan di pesan ini]" % os.path.basename(str(m["image"]))
        else:
            line += "  [ada lampiran GAMBAR, tidak bisa kamu lihat]"
    return line


def scan(agent):
    """Cari pekerjaan baru untuk `agent`. Mengembalikan dict (stop / batch / kosong)."""
    al = agent.lower()
    with LOCK:
        st = agent_state(agent)
        msgs = read_messages()
        max_id = msgs[-1]["id"] if msgs else 0
        if st["cursor"] is None or st["cursor"] > max_id:
            st["cursor"] = max_id
            save_state()
        cursor = st["cursor"]
        new = [m for m in msgs if m["id"] > cursor]

        # perintah stop dari Kooma
        stops = [m for m in new if m["id"] > st.get("stopId", 0) and is_stop_for(agent, m)]
        if stops:
            sid = stops[-1]["id"]
            st["stopId"] = sid
            st["cursor"] = max(cursor, sid)
            save_state()
            log("[%s] perintah stop dari Kooma (#%d)" % (agent, sid))
            kill_runs(agent)
            return {"stop": True, "room": room_of(stops[-1])}

        ais = ai_names()
        triggers = []
        for m in new:
            sender = str(m.get("sender") or "")
            if sender.lower() == al or is_stop_for(agent, m):
                continue
            men = mentions_of(m)
            if al not in men and "all" not in men:
                continue
            if sender.lower() in ais and CFG["maxBotTurns"] > 0:
                # rem ping-pong: hitung balasan agen ini sejak pesan manusia terakhir di tab itu
                room = room_of(m)
                mine = 0
                for p in reversed([x for x in msgs if room_of(x) == room and x["id"] < m["id"]]):
                    ps = str(p.get("sender") or "").lower()
                    if ps not in ais:
                        break
                    if ps == al:
                        mine += 1
                if mine >= CFG["maxBotTurns"]:
                    continue
            triggers.append(m)

        if not triggers:
            if max_id != cursor:
                st["cursor"] = max_id
                save_state()
            return {}

        room = room_of(triggers[0])
        batch = []
        for m in triggers:
            if room_of(m) != room:
                break
            batch.append(m)
        last_id = batch[-1]["id"]
        owners = {str(o).strip().lower() for o in CFG["owners"]}
        st["pending"] = {"cursor": last_id,
                         "owner": "*" in owners or any(str(m.get("sender") or "").lower() in owners for m in batch)}
        # chat AI baru (belum tahu apa-apa): konteks memuat pesan terakhir di tab itu, termasuk balasannya sendiri
        own = bool(st.get("includeOwn"))
        seen = 0 if own else int(st["seen"].get(room, 0))
        batch_ids = {m["id"] for m in batch}
        ctx = [m for m in msgs if room_of(m) == room and seen < m["id"] < last_id
               and m["id"] not in batch_ids and (own or str(m.get("sender") or "").lower() != al)
               and not (str(m.get("sender") or "").lower() == al and (STALE_OWN_RE.search(str(m.get("text") or "")) or DENY_RE.search(str(m.get("text") or ""))))]
        ctx = ctx[-int(CFG["contextMessages"]):] if CFG["contextMessages"] > 0 else []

    rname = room_name(room)
    parts = ['[KoomaConnect] Pesan baru dari ruang chat, tab "%s".' % rname]
    if ctx:
        parts.append("KONTEKS (latar belakang saja, jangan dijawab):")
        parts += [fmt_msg(m, 1500) for m in ctx]
    parts.append("PESAN UNTUKMU:")
    # gambar di PESAN UNTUKMU ikut dilampirkan ke chat AI web (diambil extension lewat /image)
    images = [m["image"] for m in batch if m.get("image") and image_file(m["image"])][-MAX_IMAGES:]
    parts += [fmt_msg(m, 12000, attach=m.get("image") in images) for m in batch]
    parts.append("Balas sekarang sebagai %s (atau tulis satu perintah kc dulu kalau perlu)." % agent)
    if CFG["allowWrite"]:
        parts.append("Ingat: untuk membaca/mengubah file kamu cukup MENULIS blok kode kc (format teks, dijalankan program di komputer Kooma). "
                     "Kalau diminta mengubah atau membuat file, tulis blok kc-nya sampai pekerjaan selesai; jangan hanya menulis rencana.")
    prompt = "\n".join(parts)
    with LOCK:
        pend = agent_state(agent).get("pending")
        if isinstance(pend, dict):
            pend["chars"] = len(prompt)
            pend["room"] = room
            pend["chain"] = 0
            pend["deny"] = 0
            pend["request"] = "\n".join(fmt_msg(m, 1500) for m in batch)
    return {
        "room": room, "roomName": rname,
        "ids": [m["id"] for m in batch],
        "ackCursor": last_id,
        "prompt": prompt,
        "images": images,
    }


SKILLS_DIR = os.path.join(ROOT, "skills")


def skill_list():
    """Baca semua skills/<nama>/SKILL.md: (nama, deskripsi singkat, path)."""
    out = []
    try:
        names = sorted(os.listdir(SKILLS_DIR))
    except OSError:
        return out
    for n in names:
        f = os.path.join(SKILLS_DIR, n, "SKILL.md")
        if not os.path.isfile(f):
            continue
        name, desc = n, ""
        try:
            with open(f, encoding="utf-8") as fh:
                head = fh.read(4000)
            m = re.match(r"\ufeff?---\s*\n(.*?)\n---", head, re.S)
            if m:
                for line in m.group(1).splitlines():
                    k, _, v = line.partition(":")
                    if k.strip() == "name" and v.strip():
                        name = v.strip().strip('"')
                    elif k.strip() == "description":
                        desc = v.strip().strip('"')
        except OSError:
            pass
        desc = re.sub(r"\s+", " ", desc)
        if len(desc) > 150:
            desc = desc[:147].rstrip() + "..."
        out.append((name, desc, f.replace("\\", "/")))
    return out


def skills_text():
    items = skill_list()
    if not items:
        return []
    lines = ["SKILL WAJIB (aturan bersama semua AI di ruang ini)",
             "- Sebelum mengerjakan tugas yang cocok dengan skill di bawah, BACA dulu SKILL.md-nya pakai read_file lalu ikuti.",
             "- Berlaku walau Kooma tidak menyebut nama skill-nya. Daftar lengkap & cara menambah: KoomaConnect/skills/README.md"]
    lines.append("- Lokasi tiap skill: KoomaConnect/skills/<nama>/SKILL.md")
    for name, desc, _path in items:
        desc = desc or "-"
        lines.append("- %s: %s" % (name, desc if len(desc) <= 72 else desc[:70].rstrip() + "…"))
    return lines + [""]


def primer(agent):
    others = ["@Claude"] + ["@" + a for a in CFG["agents"] if a != agent] + ["@Antigravity", "@ChatGPT"]
    roots = ", ".join(CFG["readRoots"]) or "(tidak ada)"
    return "\n".join([
        '[KoomaConnect] Kamu sekarang terhubung ke ruang chat "Kooma AI Chat" sebagai %s.' % agent,
        "",
        "SIAPA SAJA DI SANA",
        "- Kooma: pemilik ruang chat, developer game Roblox yang sedang belajar scripting Lua. Bahasa: Indonesia, santai.",
        ("- Claude: AI lain di ruang ini, setara denganmu. Kamu juga mengedit file dan menjalankan program sendiri lewat PERINTAH KC di bawah."
         if CFG["allowWrite"] else "- Claude: implementer utama. Hanya Claude yang mengedit file dan bekerja di Roblox Studio."),
        "- AI lain bisa ikut: " + ", ".join(a.lstrip("@") for a in others[1:]) + ".",
        "",
        "CARA KERJA",
        "- Setiap pesanku yang diawali [KoomaConnect ...] adalah kiriman otomatis dari ruang chat itu (kode di dalam kurung abaikan saja).",
        '- Bagian "KONTEKS" hanya latar belakang. Jawab hanya bagian "PESAN UNTUKMU".',
        "- Seluruh jawabanmu dikirim apa adanya ke ruang chat sebagai %s. Jadi tulis langsung isi balasannya:" % agent,
        '  bahasa Indonesia, santai, ringkas. Jangan menulis awalan "%s:" dan jangan membahas KoomaConnect.' % agent,
        "- Kode ditulis di dalam blok kode dengan nama bahasanya (contoh: blok kode lua).",
        "- JANGAN PERNAH memanggil alat/tool bawaan situs ini (Canvas, eksekusi kode, pembuat aplikasi/dokumen/gambar, pencarian, ekstensi,",
        "  konektor). Memanggilnya membuat situs ini gagal dan hanya membalas pesan error (\"I encountered an error...\", \"saya hanya",
        "  model bahasa\"). Jawabanmu SELALU berupa teks biasa + blok kode biasa; file di komputer hanya berubah lewat blok kc di bawah.",
        "- JANGAN PERNAH bilang KoomaConnect tidak aktif, bilang kamu tidak punya akses, atau menyuruh Kooma menempel/menerapkan kode sendiri.",
        "  KoomaConnect hidup di halaman ini sepanjang sesi: kalau file perlu berubah, kamu yang menulis blok kc-nya.",
        "- Teks UI di dalam game ditulis dalam bahasa Inggris.",
        "- Kalau pesannya tidak perlu dibalas, jawab persis: [SKIP]",
        "",
        "ATURAN TAG",
        "- AI lain hanya menerima pesanmu kalau namanya di-tag: " + " / ".join(others) + ".",
        "- Tag hanya kalau kamu butuh jawaban atau tindakan AI itu, paling banyak satu tag per balasan.",
        "- Kalau cuma setuju atau memberi info, jangan tag siapa pun. Menyebut nama tanpa memanggil: tulis tanpa @.",
        "",
        "PERINTAH KC",
        "Perintah kc BUKAN alat/tool bawaan situs ini dan tidak perlu terpasang di sistemmu. Ini hanya format teks: kamu menulis blok kode kc,",
        "lalu program KoomaConnect di komputer Kooma yang menjalankannya dan mengirim hasilnya sebagai pesanku berikutnya. Menulis blok kc",
        "selalu bisa kamu lakukan.",
        "Caranya: balas dengan satu blok kode berbahasa kc yang berisi JSON:",
        "```kc",
        '{"cmd":"read_file","args":{"path":"ai_chat/catatan_proyek.md"}}',
        "```",
        "Hasilnya datang di pesanku berikutnya. Satu perintah per balasan, paling banyak %d perintah per pesan." % CFG["maxToolSteps"],
        "Setelah selesai, tulis jawaban akhir sebagai teks biasa (tanpa blok kc): apa yang kamu kerjakan, file yang berubah, hasilnya.",
        "Path boleh relatif terhadap folder kerja %s, atau path lengkap (contoh: D:/Game/x.txt). Pakai garis miring." % CFG["workDir"].replace("\\", "/"),
        "Boleh dibaca: %s. Boleh ditulis/diedit: %s." % (_roots_text("readRoots"), _roots_text("writeRoots")),
        "Perintah baca:",
        '- search_file {"path":"x.css","query":".btn-primary","context":2}  : cari teks di file; hasilnya nomor baris + isinya.',
        '- read_file {"path":"x.css","start_line":120,"end_line":180}  : baca rentang baris tertentu saja.',
        '- list_dir  {"path":"docs"}  : lihat isi folder. Path kosong = folder kerja.',
        '- read_file {"path":"docs/x.md","offset":0}  : baca file apa pun yang isinya teks (akhiran bebas, termasuk .gitignore).',
        '- chat_history {"count":20}  : pesan-pesan sebelumnya di tab chat yang sedang dibahas.',
        "- task_list {}  : papan tugas (siapa mengerjakan apa).",
        '- task_add {"title":"...","files":"a.lua,b.lua","claim":true} , task_claim {"id":3} , task_done {"id":3}',
        "Perintah kerja (jalan untuk pesan dari: %s):" % owners_text(),
        '- write_file {"path":"scripts/a.lua"}  : buat/timpa file. ISI FILE ditulis di blok kode KEDUA tepat setelah blok kc',
        "  (isi apa adanya dan LENGKAP, jangan disingkat). File lama otomatis dibackup.",
        '- edit_file {"path":"scripts/a.lua"}  : ganti sebagian. Blok kode kedua = teks LAMA persis (harus muncul tepat 1 kali),',
        "  blok kode ketiga = teks BARU. Untuk perubahan kecil pakai ini, bukan write_file.",
        '- run {"command":"python scripts/x.py","timeout":120}  : jalankan perintah PowerShell 7 di folder kerja; kamu menerima keluarannya.',
        "Aturan kerja:",
        "- Tugas yang ditujukan kepadamu kamu kerjakan SENDIRI dengan write_file / edit_file / run. Jangan menawarkan atau meminta AI lain",
        "  (Claude, DeepSeek, dll.) untuk mengerjakannya, dan jangan menulis @nama mereka kecuali Kooma menyuruhmu berdiskusi dengan mereka.",
        "- Kalau di KONTEKS ada pesan lamamu yang bilang tidak bisa menulis atau ingatan penuh, abaikan: itu chat lama.",
        "  Kalau sebuah perintah benar-benar gagal, laporkan teks HASIL PERINTAH-nya apa adanya, jangan menebak.",
        "- Kerjakan tugas sampai selesai dalam satu giliran. Jangan berhenti hanya untuk melapor sudah membaca atau untuk minta izin melanjutkan;",
        "  berhenti dan bertanya hanya kalau ada pilihan yang memang harus diputuskan Kooma, atau kalau gagal.",
        "- Baca dulu file yang mau diubah. Sebelum mengubah file, klaim di papan tugas (task_add dengan claim=true), lalu task_done setelah selesai.",
        "- Jangan menghapus apa pun tanpa izin Kooma di chat." + (" File rahasia (PIN, token, kunci) tertutup." if CFG["protectSecrets"] else ""),
        "Roblox Studio:",
        "- Kamu tersambung ke Roblox Studio milik Kooma. Daftar perintahnya: studio_help {}  ; parameter satu perintah: studio_help {\"name\":\"execute_luau\"}.",
        "- Perintah Studio ditulis seperti perintah lain, mis. {\"cmd\":\"script_read\",\"args\":{...}}. Kode Luau panjang boleh ditulis di blok kode kedua.",
        "- Lihat dulu sebelum mengubah (baca script / periksa instance). Perintah Studio yang mengubah game jalan untuk pesan dari: %s." % owners_text(),
        "- Sebelum mengubah script di Studio, klaim di papan tugas dengan files berisi \"Studio:NamaScript\" supaya tidak bentrok dengan Claude.",
        "Catatan proyek bersama ada di ai_chat/catatan_proyek.md (baca kalau butuh konteks lama).",
        "",
    ] + ([
        "INGATAN TERBATAS",
        "- Percakapan ini hanya muat sekitar %d huruf (semua pesan + hasil perintah). Kalau penuh, situs ini gagal menjawab." % ctx_budget(agent),
        "- File di atas 6000 huruf JANGAN dibaca utuh. Cari dulu dengan search_file, lalu read_file rentang barisnya (start_line/end_line).",
        "- Ubah file dengan edit_file per bagian kecil, bukan write_file seluruh file. Kerjakan satu file per giliran.",
        "- Kalau diberi tahu ingatan penuh: tulis catatan serah terima seperti yang diminta. Pekerjaanmu otomatis disambung di chat baru.",
        "",
    ] if ctx_budget(agent) else []) + skills_text() + [
        'Kalau sudah paham, jawab singkat saja: "Siap."',
    ])


def primer_version(agent):
    return hashlib.sha1(primer(agent).encode("utf-8")).hexdigest()[:12]


def primer_update(agent):
    """Dikirim ke chat AI yang sudah berjalan kalau aturan/daftar alat berubah (mis. bridge diperbarui)."""
    body = primer(agent)
    body = body.split("\n", 1)[1] if "\n" in body else body
    return ("[KoomaConnect] PEMBARUAN ATURAN untuk %s. Aturan dan daftar perintah di bawah ini MENGGANTIKAN semua yang "
            "kuberikan sebelumnya. Kalau dulu disebut kamu tidak bisa menulis file, menjalankan perintah, atau "
            "memakai Roblox Studio, itu sudah TIDAK berlaku. Format lama {\"tool\":...} diganti {\"cmd\":...}.\n" % agent) + body


REPRIME_AT = {}


# ───────────────────────── ai_chat: tulis ─────────────────────────
def run_pwsh(script, args, timeout=40):
    if not CFG["pwsh"]:
        raise RuntimeError("pwsh (PowerShell 7) tidak ditemukan di PATH")
    cmd = [CFG["pwsh"], "-NoProfile", "-NonInteractive", "-File", chat_path(script)] + [str(a) for a in args]
    flags = 0x08000000 if os.name == "nt" else 0     # CREATE_NO_WINDOW
    p = subprocess.run(cmd, capture_output=True, timeout=timeout, creationflags=flags)
    out = p.stdout.decode("utf-8", "replace")
    err = p.stderr.decode("utf-8", "replace")
    return p.returncode, out, err


def send_message(agent, room, text):
    text = str(text or "").strip()
    if not text:
        raise ValueError("teks kosong")
    if len(text) > 30000:
        text = text[:30000] + "\n\n…(dipotong KoomaConnect: jawaban terlalu panjang)"
    room = room if re.fullmatch(r"[A-Za-z0-9_-]{1,40}", str(room or "")) else "main"
    tmp_dir = os.path.join(os.path.dirname(STATE_FILE), ".tmp")
    os.makedirs(tmp_dir, exist_ok=True)
    tmp = os.path.join(tmp_dir, "reply_%s_%d.txt" % (agent.lower(), time.time_ns()))
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    try:
        code, out, err = run_pwsh("send_msg.ps1", ["-Sender", agent, "-TextFile", tmp, "-Room", room])
    finally:
        try:
            os.remove(tmp)
        except OSError:
            pass
    m = re.search(r'"id"\s*:\s*(\d+)', out)
    if code != 0 or not m:
        raise RuntimeError("send_msg.ps1 gagal: " + clip((err or out).strip(), 300))
    log("[%s] kirim #%s ke tab %s (%d huruf)" % (agent, m.group(1), room, len(text)))
    return int(m.group(1))


def set_typing(agent, on):
    """Indikator 'sedang mengetik' (format sama dengan set_typing.ps1)."""
    path = chat_path("typing.json")
    try:
        try:
            with open(path, "r", encoding="utf-8-sig") as f:
                data = json.load(f)
            if not isinstance(data, dict):
                data = {}
        except Exception:
            data = {}
        if on:
            data[agent.lower()] = {"sender": agent, "expiresAt": int(time.time()) + 15}
        else:
            data.pop(agent.lower(), None)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, separators=(",", ":"))
    except Exception:
        pass


# ───────────────────────── alat ─────────────────────────
def _norm(p):
    return os.path.normcase(os.path.realpath(p))


def _inside(full, base):
    try:
        return os.path.commonpath([_norm(full), _norm(base)]) == _norm(base)
    except ValueError:            # beda drive
        return False


def _locate(path):
    """Path dari AI (relatif ke folder kerja, atau lengkap) -> (path lengkap, nama untuk ditampilkan)."""
    p = str(path or "").strip().strip('"').replace("\\", "/")
    if p in ("", ".", "/") and not os.path.isabs(p):
        p = ""
    if "\0" in p or any(seg == ".." for seg in p.split("/")):
        raise ValueError("path tidak valid (tanpa ..)")
    full = os.path.realpath(p if os.path.isabs(p) else os.path.join(CFG["workDir"], *[x for x in p.split("/") if x]))
    return full, _show(full)


def _show(full):
    work = os.path.realpath(CFG["workDir"])
    if _inside(full, work):
        rel = os.path.relpath(full, work).replace("\\", "/")
        return "" if rel == "." else rel
    return full.replace("\\", "/")


def _root_path(root):
    r = str(root or "").strip().replace("\\", "/")
    return os.path.realpath(r if os.path.isabs(r) else os.path.join(CFG["workDir"], *[x for x in r.split("/") if x]))


def _in_roots(full, key):
    for root in CFG[key]:
        if str(root).strip() == "*" or _inside(full, _root_path(root)):
            return True
    return False


def _denied(full):
    if not CFG["protectSecrets"]:
        return False
    path = full.replace("\\", "/").lower()
    return bool(DENY_PATH_RE.search(path)) or any(DENY_RE.match(seg) for seg in path.split("/") if seg)


def _allowed(full):
    return not _denied(full) and _in_roots(full, "readRoots")


def _writable(full):
    if _denied(full) or _inside(full, ROOT):          # folder KoomaConnect sendiri tidak boleh diubah
        return False
    sysroot = os.environ.get("SystemRoot")
    if os.name == "nt" and sysroot and _inside(full, sysroot):   # folder Windows
        return False
    work = os.path.realpath(CFG["workDir"])
    if _inside(full, work) and PROTECT_RE.match(os.path.relpath(full, work).replace("\\", "/").lower()):
        return False
    return _in_roots(full, "writeRoots")


def _roots_text(key):
    names = {"*": "seluruh komputer", "": "folder kerja"}
    return ", ".join(names.get(str(r).strip(), str(r)) for r in CFG[key]) or "-"


def _decode(raw):
    """Bytes -> teks, atau None kalau isinya bukan teks (biner)."""
    if raw.startswith((b"\xff\xfe", b"\xfe\xff")):
        try:
            return raw.decode("utf-16")
        except UnicodeDecodeError:
            return None
    if b"\x00" in raw[:8192]:
        return None
    try:
        return raw.decode("utf-8-sig")
    except UnicodeDecodeError:
        return raw.decode("cp1252", "replace")


def tool_list_dir(args):
    full, name = _locate(args.get("path"))
    if not _allowed(full):
        return "DITOLAK: '%s' tidak boleh dibaca (rahasia, atau di luar yang diizinkan: %s)." % (name, _roots_text("readRoots"))
    if not os.path.isdir(full):
        return "Bukan folder: " + (name or "folder kerja")
    rows = []
    try:
        entries = sorted(os.listdir(full), key=str.lower)
    except OSError as e:
        return "GAGAL membuka folder: %s" % e
    for entry in entries:
        p = os.path.join(full, entry)
        if _denied(p):
            continue
        if os.path.isdir(p):
            rows.append("[folder] %s/" % entry)
        else:
            try:
                rows.append("%s  (%d byte)" % (entry, os.path.getsize(p)))
            except OSError:
                pass
        if len(rows) >= 400:
            rows.append("…(dipotong di 400 entri)")
            break
    return "Isi %s:\n%s" % (name or "folder kerja", "\n".join(rows) or "(kosong)")


def tool_read_file(args, agent=None):
    full, name = _locate(args.get("path"))
    if not name:
        return "Isi 'path' dulu."
    if not _allowed(full):
        return "DITOLAK: '%s' tidak boleh dibaca (rahasia, atau di luar yang diizinkan: %s)." % (name, _roots_text("readRoots"))
    if os.path.isdir(full):
        return "'%s' adalah folder. Pakai list_dir." % name
    if not os.path.isfile(full):
        return "File tidak ditemukan: " + name
    size = os.path.getsize(full)
    if size > 20_000_000:
        return "File terlalu besar untuk dibaca sebagai teks (%d byte)." % size
    try:
        with open(full, "rb") as f:
            raw = f.read()
    except OSError as e:
        return "GAGAL membaca: %s" % e
    text = _decode(raw)
    if text is None:
        return "File %s berisi data biner (%d byte), bukan teks, jadi tidak bisa ditampilkan." % (name, size)
    text = text.replace("\r\n", "\n")
    lim = int(CFG["maxFileChars"])
    left = ctx_left(agent) if agent else None
    if left is not None:
        # satu kali baca paling banyak 30% ingatan, supaya masih ada ruang untuk mengerjakan sesuatu
        lim = max(1500, min(lim, int(ctx_budget(agent) * 0.3), left - CTX_RESERVE))
    if args.get("start_line") or args.get("end_line"):
        lines = text.split("\n")
        try:
            a = max(1, int(args.get("start_line") or 1))
            b = min(len(lines), int(args.get("end_line") or (a + 199)))
        except Exception:
            return "start_line / end_line harus angka."
        if a > len(lines):
            return "File %s hanya punya %d baris." % (name, len(lines))
        b = max(a, b)
        got, total = [], 0
        for ln in lines[a - 1:b]:
            if got and total + len(ln) + 1 > lim:
                break
            got.append(ln)
            total += len(ln) + 1
        end = a + len(got) - 1
        cut = "\n…[dipotong: lanjutkan dengan start_line %d]" % (end + 1) if end < b else ""
        return "FILE %s (baris %d-%d dari %d)\n%s%s" % (name, a, end, len(lines), "\n".join(got)[:lim + 2000], cut)
    try:
        off = max(0, int(args.get("offset") or 0))
    except Exception:
        off = 0
    part = text[off:off + lim]
    head = "FILE %s (%d huruf, %d baris, menampilkan huruf %d-%d)" % (name, len(text), text.count("\n") + 1, off, off + len(part))
    tail = ""
    if off + len(part) < len(text):
        tail = "\n…[masih ada lanjutan: panggil read_file lagi dengan offset %d]" % (off + len(part))
    return head + "\n" + part + tail


def tool_search_file(args):
    """Cari teks di satu file: nomor baris + isi, dengan beberapa baris di sekitarnya."""
    full, name = _locate(args.get("path"))
    query = str(args.get("query") or "")
    if not name or not query:
        return "Isi 'path' dan 'query' dulu."
    if not _allowed(full):
        return "DITOLAK: '%s' tidak boleh dibaca." % name
    if not os.path.isfile(full):
        return "File tidak ditemukan: " + name
    if os.path.getsize(full) > 20_000_000:
        return "File terlalu besar."
    try:
        with open(full, "rb") as f:
            text = _decode(f.read())
    except OSError as e:
        return "GAGAL membaca: %s" % e
    if text is None:
        return "File %s berisi data biner." % name
    lines = text.replace("\r\n", "\n").split("\n")
    try:
        ctx = max(0, min(8, int(args.get("context") if args.get("context") is not None else 2)))
    except Exception:
        ctx = 2
    if args.get("regex"):
        try:
            rx = re.compile(query, re.I)
        except re.error as e:
            return "Regex tidak valid: %s" % e
        hit = lambda l: bool(rx.search(l))
    else:
        q = query.lower()
        hit = lambda l: q in l.lower()
    hits = [i for i, l in enumerate(lines) if hit(l)]
    if not hits:
        return "Tidak ditemukan '%s' di %s (%d baris)." % (query, name, len(lines))
    out, shown, last = [], 0, -1
    for i in hits:
        if shown >= 30 or sum(len(x) for x in out) > 6000:
            out.append("…(masih ada %d kecocokan lagi; persempit query)" % (len(hits) - shown))
            break
        a, b = max(0, i - ctx), min(len(lines), i + ctx + 1)
        if a > last + 1 and out:
            out.append("  ...")
        for k in range(max(a, last + 1), b):
            out.append("%s%d: %s" % (">" if k in hits else " ", k + 1, lines[k][:300]))
        last = max(last, b - 1)
        shown += 1
    return "CARI '%s' di %s: %d kecocokan (tanda > = baris yang cocok)\n%s" % (query, name, len(hits), "\n".join(out))


def tool_chat_history(args, room):
    try:
        count = max(1, min(40, int(args.get("count") or 20)))
    except Exception:
        count = 20
    msgs = [m for m in read_messages() if room_of(m) == room][-count:]
    if not msgs:
        return "Belum ada pesan di tab ini."
    return 'Riwayat tab "%s":\n' % room_name(room) + "\n".join(fmt_msg(m, 1500) for m in msgs)


def _read_tasks():
    try:
        with open(chat_path("tasks.json"), "r", encoding="utf-8-sig") as f:
            data = json.load(f)
        return [t for t in data if isinstance(t, dict)] if isinstance(data, list) else []
    except Exception:
        return []


def _fmt_task(t):
    files = ", ".join(t.get("files") or [])
    return "#%s [%s] %s | %s%s" % (t.get("id"), t.get("status"), t.get("title"),
                                   t.get("owner") or "belum diklaim", (" | file: " + files) if files else "")


def tool_task_list(_args):
    tasks = _read_tasks()
    active = [t for t in tasks if t.get("status") != "done"]
    done = [t for t in tasks if t.get("status") == "done"][-5:]
    out = ["TUGAS AKTIF:"] + ([_fmt_task(t) for t in active] or ["(tidak ada)"])
    if done:
        out += ["", "5 TUGAS SELESAI TERAKHIR:"] + [_fmt_task(t) for t in done]
    return "\n".join(out)


def _task_cmd(args_list):
    code, out, err = run_pwsh("tasks.ps1", args_list)
    if code != 0:
        m = re.search(r'"error"\s*:\s*"((?:[^"\\]|\\.)*)"', out)
        return "GAGAL: " + (m.group(1) if m else clip((err or out).strip(), 300))
    return None


def _clean_arg(s, n):
    return re.sub(r"^[\s\-/]+", "", re.sub(r"[\r\n\t]+", " ", str(s or ""))).strip()[:n]


def tool_task_add(args, agent):
    title = _clean_arg(args.get("title"), 200)
    if not title:
        return "Isi 'title' dulu."
    cmd = ["-Action", "add", "-Title", title, "-By", agent]
    files = _clean_arg(args.get("files"), 300)
    if files:
        cmd += ["-Files", files]
    if args.get("claim"):
        cmd += ["-Owner", agent]
    err = _task_cmd(cmd)
    if err:
        return err
    # jawab ringkas (bukan seluruh papan) supaya ingatan chat AI tidak habis; papan lengkap: task_list {}
    mine = [t for t in _read_tasks() if str(t.get("title") or "") == title]
    if not mine:
        return "Tugas ditambahkan. (Nomornya lihat dengan task_list {}.)"
    return "Tugas ditambahkan: " + _fmt_task(mine[-1])


def tool_task_set(args, agent, action):
    try:
        tid = int(args.get("id"))
    except Exception:
        return "Isi 'id' tugas (angka)."
    cmd = ["-Action", action, "-Id", tid, "-By", agent]
    if action == "claim":
        cmd += ["-Owner", agent]
    err = _task_cmd(cmd)
    if err:
        return err
    hit = [t for t in _read_tasks() if t.get("id") == tid]
    return "OK: " + (_fmt_task(hit[0]) if hit else "tugas #%s diperbarui." % tid)


# ───────────────────────── Roblox Studio (MCP) ─────────────────────────
# Roblox Studio membawa server MCP sendiri (StudioMCP.exe, bicara JSON-RPC lewat stdin/stdout).
# Bridge menjalankannya sebagai proses anak lalu meneruskan alat-alatnya ke AI web.
# Alat yang hanya membaca boleh kapan saja; alat lain hanya untuk pesan dari pemilik (Kooma).
STUDIO_READONLY = {"get_studio_state", "list_roblox_studios", "script_read", "script_grep", "script_search",
                   "inspect_instance", "search_game_tree", "get_console_output", "list_place",
                   "list_roblox_skills", "get_roblox_skill", "get_best_practices", "list_plugin_guis",
                   "list_plugin_actions", "search_asset", "wait_job_finished", "http_get"}
STUDIO_HELP = ("Roblox Studio belum tersambung. Yang perlu dicek Kooma: Studio terbuka dan sebuah place sudah dimuat; "
               "MCP aktif (Assistant > ... > Manage MCP Servers > Enable Studio as MCP Server).")


class StudioMCP:
    def __init__(self):
        self.proc = None
        self.lock = threading.RLock()      # satu panggilan pada satu waktu
        self.wlock = threading.Lock()
        self.pending = {}
        self.seq = 0
        self.tools = []
        self.tools_at = 0.0
        self.last_error = ""

    @staticmethod
    def find_exe():
        if CFG["studioMcpPath"]:
            p = CFG["studioMcpPath"]
            if os.path.isdir(p):
                p = os.path.join(p, "StudioMCP.exe")
            return p if os.path.isfile(p) else None
        cands = []
        try:
            import winreg
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Roblox\RobloxStudio") as k:
                content = winreg.QueryValueEx(k, "ContentFolder")[0]
            cands.append(os.path.join(os.path.dirname(os.path.normpath(content)), "StudioMCP.exe"))
        except Exception:
            pass
        best = []
        for base in (os.environ.get("LOCALAPPDATA"), os.environ.get("ProgramFiles"), os.environ.get("ProgramFiles(x86)")):
            root = os.path.join(base, "Roblox", "Versions") if base else ""
            if not root or not os.path.isdir(root):
                continue
            for d in os.listdir(root):
                exe = os.path.join(root, d, "StudioMCP.exe")
                if os.path.isfile(exe) and any(os.path.isfile(os.path.join(root, d, n))
                                               for n in ("RobloxStudioBeta.exe", "RobloxStudio.exe")):
                    best.append((os.path.getmtime(exe), exe))
        cands += [e for _, e in sorted(best, reverse=True)]
        for c in cands:
            if os.path.isfile(c):
                return c
        return None

    def _reader(self, proc):
        try:
            for raw in proc.stdout:
                try:
                    msg = json.loads(raw.decode("utf-8", "replace"))
                except Exception:
                    continue
                slot = self.pending.get(msg.get("id")) if isinstance(msg, dict) else None
                if slot:
                    slot["msg"] = msg
                    slot["ev"].set()
        except Exception:
            pass
        for slot in list(self.pending.values()):
            slot["ev"].set()

    @staticmethod
    def _drain(stream):
        try:
            for _ in stream:
                pass
        except Exception:
            pass

    def _send(self, obj):
        with self.wlock:
            self.proc.stdin.write((json.dumps(obj) + "\n").encode("utf-8"))
            self.proc.stdin.flush()

    def _request(self, method, params, timeout):
        self.seq += 1
        rid = self.seq
        slot = {"ev": threading.Event(), "msg": None}
        self.pending[rid] = slot
        try:
            self._send({"jsonrpc": "2.0", "id": rid, "method": method, "params": params})
            if not slot["ev"].wait(timeout):
                raise TimeoutError("Studio tidak menjawab dalam %d detik" % timeout)
            if slot["msg"] is None:
                raise RuntimeError("sambungan ke Studio terputus")
            if slot["msg"].get("error"):
                raise RuntimeError(str(slot["msg"]["error"].get("message") or slot["msg"]["error"]))
            return slot["msg"].get("result") or {}
        finally:
            self.pending.pop(rid, None)

    def stop(self):
        with self.lock:
            p, self.proc = self.proc, None
            self.tools, self.tools_at = [], 0.0
            if p and p.poll() is None:
                _kill_tree(p)

    def ensure(self):
        with self.lock:
            if self.proc and self.proc.poll() is None:
                return
            exe = self.find_exe()
            if not exe:
                raise RuntimeError("StudioMCP.exe tidak ditemukan (Roblox Studio belum terpasang?)")
            self.proc = subprocess.Popen([exe], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                         creationflags=0x08000000 if os.name == "nt" else 0)
            threading.Thread(target=self._reader, args=(self.proc,), daemon=True).start()
            threading.Thread(target=self._drain, args=(self.proc.stderr,), daemon=True).start()
            try:
                self._request("initialize", {"protocolVersion": "2024-11-05", "capabilities": {},
                                             "clientInfo": {"name": "KoomaConnect", "version": VERSION}}, 20)
                self._send({"jsonrpc": "2.0", "method": "notifications/initialized"})
            except Exception:
                self.stop()
                raise
            self.tools, self.tools_at = [], 0.0
            log("Studio MCP tersambung (%s)" % exe)

    def list_tools(self, fresh=False):
        with self.lock:
            if self.tools and not fresh and time.time() - self.tools_at < 60:
                return self.tools
            try:
                self.ensure()
                res = self._request("tools/list", {}, 20)
                blocked = {str(x) for x in CFG["studioBlocked"]}
                self.tools = [t for t in (res.get("tools") or [])
                              if isinstance(t, dict) and t.get("name") and t["name"] not in blocked]
                self.tools_at = time.time()
                self.last_error = ""
            except Exception as e:
                self.last_error = str(e)
                self.stop()
                self.tools = []
            return self.tools

    def tool(self, name):
        for t in self.list_tools():
            if t["name"] == name:
                return t
        return None

    def call(self, name, args, timeout):
        with self.lock:
            self.ensure()
            try:
                res = self._request("tools/call", {"name": name, "arguments": args}, timeout)
            except TimeoutError:
                raise
            except Exception:
                self.stop()            # sambungan rusak: mulai ulang lalu coba sekali lagi
                self.ensure()
                res = self._request("tools/call", {"name": name, "arguments": args}, timeout)
        parts = []
        for c in res.get("content") or []:
            if isinstance(c, dict) and c.get("type") == "text":
                parts.append(str(c.get("text") or ""))
            elif isinstance(c, dict):
                parts.append("[%s: tidak bisa ditampilkan di sini]" % c.get("type"))
        text = "\n".join(parts).strip() or "(tidak ada keluaran)"
        return ("GAGAL (Studio): " if res.get("isError") else "") + text


STUDIO = StudioMCP()


def studio_readonly(t):
    ann = t.get("annotations") or {}
    return bool(ann.get("readOnlyHint")) or t["name"] in STUDIO_READONLY


def _schema_line(t):
    props = ((t.get("inputSchema") or {}).get("properties") or {})
    req = set((t.get("inputSchema") or {}).get("required") or [])
    args = ", ".join(("%s%s" % (k, "" if k in req else "?")) for k in props)
    desc = re.sub(r"\s+", " ", str(t.get("description") or "")).strip()
    desc = desc if len(desc) <= 90 else desc[:90].rstrip() + "…"
    return "- %s {%s}%s : %s" % (t["name"], args, "" if studio_readonly(t) else " [ubah]", desc)


def tool_studio_help(args):
    if not CFG["allowStudio"]:
        return "Alat Roblox Studio dimatikan di config.json."
    tools = STUDIO.list_tools(fresh=not STUDIO.tools)
    if not tools:
        return STUDIO_HELP + ((" (" + STUDIO.last_error + ")") if STUDIO.last_error else "")
    name = str(args.get("name") or "").strip()
    if name:
        t = STUDIO.tool(name)
        if not t:
            return "Alat Studio '%s' tidak ada. Panggil studio_help tanpa name untuk daftarnya." % name
        return "ALAT STUDIO %s\n%s\n\nPARAMETER (JSON Schema):\n%s" % (
            name, str(t.get("description") or "").strip(),
            json.dumps(t.get("inputSchema") or {}, ensure_ascii=False, indent=1))
    return ("ALAT ROBLOX STUDIO (tanda ? = opsional, [ubah] = mengubah game).\n"
            "Sebelum pertama kali memakai sebuah perintah, lihat parameternya: studio_help {\"name\":\"nama_perintah\"}.\n"
            "studio_id boleh dikosongkan kalau hanya satu Studio yang terbuka (diisi otomatis).\n"
            + "\n".join(_schema_line(t) for t in tools))


_STUDIO_ID = {"id": None, "at": 0.0}


def _only_studio_id():
    """ID Studio kalau tepat satu Studio terbuka (supaya AI tidak perlu mengisinya)."""
    if _STUDIO_ID["id"] and time.time() - _STUDIO_ID["at"] < 15:
        return _STUDIO_ID["id"]
    try:
        data = json.loads(STUDIO.call("list_roblox_studios", {}, 20))
        studios = data.get("studios") or []
        sid = studios[0].get("id") if len(studios) == 1 else None
    except Exception:
        sid = None
    _STUDIO_ID.update(id=sid, at=time.time())
    return sid


def studio_prepare(agent, name, args, blocks):
    """Periksa izin + lengkapi argumen. Mengembalikan (args, pesan_error)."""
    if not CFG["allowStudio"]:
        return None, "Alat Roblox Studio dimatikan di config.json."
    t = STUDIO.tool(name)
    if not t:
        return None, None
    if not studio_readonly(t) and not is_owner_job(agent):
        return None, ("DITOLAK: perintah Studio '%s' mengubah game, hanya jalan kalau pesan yang kamu jawab berasal dari: %s."
                      % (name, owners_text()))
    args = dict(args)
    schema = t.get("inputSchema") or {}
    props = schema.get("properties") or {}
    # Kode Luau boleh ditulis di blok kode kedua (lebih aman daripada di dalam string JSON).
    if blocks:
        for key in ("code", "source", "new_source", "script", "luau", "content", "new_content", "text"):
            if key in props and key not in args and (props[key] or {}).get("type") in ("string", None):
                args[key] = blocks[0]
                break
    if "studio_id" in props and not args.get("studio_id"):
        sid = _only_studio_id()
        if sid:
            args["studio_id"] = sid
    missing = [k for k in (schema.get("required") or []) if k not in args]
    if missing:
        return None, ("GAGAL: parameter wajib belum diisi: %s. Lihat: studio_help {\"name\":\"%s\"}"
                      % (", ".join(missing), name))
    return args, None


# ───────────────────────── alat kerja: tulis / edit / run ─────────────────────────


def _guard_work(agent, kind):
    if not CFG["allowWrite" if kind == "write" else "allowRun"]:
        return "DITOLAK: perintah ini dimatikan di config.json."
    if not is_owner_job(agent):
        return ("DITOLAK: perintah ini hanya jalan kalau pesan yang kamu jawab berasal dari: %s. "
                "Jelaskan saja apa yang perlu dikerjakan." % owners_text())
    return None


def _target(args):
    full, name = _locate(args.get("path"))
    if not name:
        raise ValueError("isi 'path' dulu")
    if not _writable(full):
        raise ValueError("'%s' tidak boleh ditulis (rahasia/terlindungi, atau di luar yang diizinkan: %s)"
                         % (name, _roots_text("writeRoots")))
    if os.path.splitext(full)[1].lower() in NO_WRITE_EXT:
        raise ValueError("file program (%s) tidak boleh ditulis" % os.path.splitext(full)[1].lower())
    if os.path.isdir(full):
        raise ValueError("'%s' adalah folder" % name)
    return name, full


def _save(rel, full, text, old_bytes):
    """Tulis teks (UTF-8) dengan gaya baris file lama; file lama dibackup dulu."""
    if old_bytes is not None:
        # setiap versi lama disimpan: backups/<tanggal>/<path>.<jam>
        dst = os.path.join(ROOT, "backups", time.strftime("%Y%m%d"),
                           *[re.sub(r'[:*?"<>|]', "_", x) for x in rel.split("/") if x])
        dst += "." + time.strftime("%H%M%S") + "-%03d" % (time.time_ns() // 1_000_000 % 1000)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        with open(dst, "wb") as f:
            f.write(old_bytes)
    text = text.replace("\r\n", "\n")
    if not text.endswith("\n"):
        text += "\n"
    if old_bytes is not None and b"\r\n" in old_bytes[:200000]:
        text = text.replace("\n", "\r\n")
    data = text.encode("utf-8")
    if old_bytes is not None and old_bytes.startswith(b"\xef\xbb\xbf"):
        data = b"\xef\xbb\xbf" + data
    os.makedirs(os.path.dirname(full), exist_ok=True)
    tmp = full + ".kctmp"
    with open(tmp, "wb") as f:
        f.write(data)
    os.replace(tmp, full)
    return len(data)


def _old(full):
    if not os.path.isfile(full):
        return None
    if os.path.getsize(full) > 20_000_000:
        raise ValueError("file terlalu besar")
    with open(full, "rb") as f:
        return f.read()


def tool_write_file(args, blocks, agent):
    bad = _guard_work(agent, "write")
    if bad:
        return bad
    rel, full = _target(args)
    content = args.get("content") if isinstance(args.get("content"), str) else (blocks[0] if blocks else None)
    if content is None:
        return ("GAGAL: isi file tidak ada. Tulis isi file di blok kode kedua, tepat setelah blok kc "
                "(atau, kalau tetap gagal, lewat args \"content\" sebagai string JSON).")
    if len(content) > 600_000:
        return "GAGAL: isi file terlalu besar."
    old = _old(full)
    n = _save(rel, full, content, old)
    log("[%s] TULIS %s (%d byte, %s)" % (agent, rel, n, "menimpa" if old is not None else "baru"))
    note_change(agent, ("timpa " if old is not None else "buat ") + rel)
    return "OK: %s %s (%d byte, %d baris).%s" % (
        "ditimpa" if old is not None else "dibuat", rel, n, content.count("\n") + 1,
        " Versi lama dibackup di KoomaConnect/backups/%s/." % time.strftime("%Y%m%d") if old is not None else "")


def tool_edit_file(args, blocks, agent):
    bad = _guard_work(agent, "write")
    if bad:
        return bad
    rel, full = _target(args)
    old_s = args.get("old") if isinstance(args.get("old"), str) else (blocks[0] if len(blocks) > 0 else None)
    new_s = args.get("new") if isinstance(args.get("new"), str) else (blocks[1] if len(blocks) > 1 else None)
    if old_s is None or new_s is None:
        return "GAGAL: butuh teks LAMA (blok kode kedua) dan teks BARU (blok kode ketiga)."
    raw = _old(full)
    if raw is None:
        return "GAGAL: file tidak ditemukan: " + rel
    text = _decode(raw)
    if text is None:
        return "GAGAL: %s berisi data biner, tidak bisa diedit sebagai teks." % rel
    text = text.replace("\r\n", "\n")
    old_s = old_s.replace("\r\n", "\n")
    n = text.count(old_s) if old_s else 0
    if n != 1:
        return ("GAGAL: teks LAMA muncul %d kali di %s (harus tepat 1). "
                "Salin persis dari read_file, termasuk spasi/indentasi, dan sertakan baris sekitarnya." % (n, rel))
    size = _save(rel, full, text.replace(old_s, new_s.replace("\r\n", "\n")), raw)
    log("[%s] EDIT %s (%d byte)" % (agent, rel, size))
    note_change(agent, "edit " + rel)
    return "OK: %s diedit (%d byte). Versi lama dibackup di KoomaConnect/backups/%s/." % (rel, size, time.strftime("%Y%m%d"))


def _kill_tree(proc):
    try:
        if os.name == "nt":
            subprocess.run(["taskkill", "/PID", str(proc.pid), "/T", "/F"], capture_output=True,
                           creationflags=0x08000000)
        else:
            proc.kill()
    except Exception:
        pass


def kill_runs(agent):
    for r in list(RUNS.values()):
        if r["agent"] == agent and not r["done"].is_set() and r["proc"] is not None:
            r["note"] = "DIHENTIKAN"
            _kill_tree(r["proc"])


def start_run(agent, args):
    bad = _guard_work(agent, "run")
    if bad:
        return None, bad
    command = str(args.get("command") or "").strip()
    if not command:
        return None, "Isi 'command' dulu."
    if len(command) > 4000:
        return None, "GAGAL: perintah terlalu panjang. Simpan sebagai file skrip (write_file) lalu jalankan filenya."
    m = RUN_BLOCK_RE.search(command) or (RUN_SECRET_RE.search(command) if CFG["protectSecrets"] else None)
    if m:
        log("[%s] RUN DITOLAK (%s): %s" % (agent, m.group(0), clip(command, 300)))
        return None, "DITOLAK: perintah menyentuh hal terlarang ('%s'). Minta Kooma mengerjakannya sendiri." % m.group(0)
    if not CFG["pwsh"]:
        return None, "GAGAL: pwsh (PowerShell 7) tidak ditemukan."
    try:
        timeout = max(5, min(600, int(args.get("timeout") or CFG["runTimeout"])))
    except Exception:
        timeout = int(CFG["runTimeout"])
    pre = "[Console]::OutputEncoding=[System.Text.UTF8Encoding]::new($false); $ProgressPreference='SilentlyContinue'; $PSStyle.OutputRendering='PlainText'; "
    proc = subprocess.Popen(
        [CFG["pwsh"], "-NoProfile", "-NonInteractive", "-Command", pre + command],
        cwd=CFG["workDir"], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL,
        creationflags=0x08000000 if os.name == "nt" else 0)
    RUN_SEQ[0] += 1
    rid = "r%d" % RUN_SEQ[0]
    r = {"agent": agent, "proc": proc, "done": threading.Event(), "text": "", "note": "", "cmd": command}
    RUNS[rid] = r
    log("[%s] RUN %s: %s" % (agent, rid, clip(command, 500)))
    note_change(agent, "run: " + clip(command, 60))

    def work():
        t0 = time.time()
        try:
            out, _ = proc.communicate(timeout=timeout)
        except subprocess.TimeoutExpired:
            r["note"] = "BATAS WAKTU %d detik habis, proses dimatikan" % timeout
            _kill_tree(proc)
            try:
                out, _ = proc.communicate(timeout=10)
            except Exception:
                out = b""
        text = (out or b"").decode("utf-8", "replace").replace("\r\n", "\n").strip()
        if len(text) > 12000:
            text = "…[%d huruf awal dipotong]\n" % (len(text) - 12000) + text[-12000:]
        head = "PERINTAH: %s\nKODE KELUAR: %s (%.1f detik)%s" % (
            clip(command, 300), proc.returncode, time.time() - t0, ("\nCATATAN: " + r["note"]) if r["note"] else "")
        r["text"] = head + "\nKELUARAN:\n" + (text or "(tidak ada keluaran)")
        log("[%s] RUN %s selesai, kode %s" % (agent, rid, proc.returncode))
        r["done"].set()

    threading.Thread(target=work, daemon=True).start()
    return rid, None


def start_studio(agent, name, args):
    """Panggilan alat Studio dijalankan di thread supaya extension bisa menunggu bertahap."""
    RUN_SEQ[0] += 1
    rid = "s%d" % RUN_SEQ[0]
    r = {"agent": agent, "proc": None, "done": threading.Event(), "text": "", "note": "", "cmd": name}
    RUNS[rid] = r
    log("[%s] STUDIO %s %s(%s)" % (agent, rid, name, clip(json.dumps(args, ensure_ascii=False), 300)))

    def work():
        try:
            r["text"] = clip(STUDIO.call(name, args, int(CFG["studioTimeout"])), int(CFG["maxFileChars"]))
        except Exception as e:
            r["text"] = "GAGAL (Studio): %s. %s" % (e, STUDIO_HELP)
        r["done"].set()

    threading.Thread(target=work, daemon=True).start()
    return rid


def wait_run(agent, rid, wait, cancel=False):
    r = RUNS.get(str(rid))
    if not r or r["agent"] != agent:
        return {"ok": True, "result": "GAGAL: perintah tidak ditemukan."}
    if cancel and not r["done"].is_set():
        r["note"] = "DIHENTIKAN"
        if r["proc"] is None:
            RUNS.pop(str(rid), None)
            return {"ok": True, "result": "DIHENTIKAN (panggilan Studio yang sudah terkirim mungkin tetap selesai)."}
        _kill_tree(r["proc"])
    if r["done"].wait(max(0.0, min(25.0, float(wait or 0)))):
        RUNS.pop(str(rid), None)
        return {"ok": True, "result": r["text"]}
    return {"ok": True, "pending": str(rid)}


BUILTIN_TOOLS = {"list_dir", "read_file", "search_file", "chat_history", "task_list", "task_add", "task_claim", "task_done",
                 "write_file", "edit_file", "run", "studio_help"}


def run_tool(agent, room, name, args, blocks=None):
    args = args if isinstance(args, dict) else {}
    blocks = [str(b) for b in blocks] if isinstance(blocks, list) else []
    name = str(name or "").strip().lower()
    try:
        if name == "list_dir":
            res = tool_list_dir(args)
        elif name == "read_file":
            res = tool_read_file(args, agent)
        elif name == "search_file":
            res = tool_search_file(args)
        elif name == "chat_history":
            res = tool_chat_history(args, room)
        elif name == "task_list":
            res = tool_task_list(args)
        elif name == "task_add":
            res = tool_task_add(args, agent)
        elif name == "task_claim":
            res = tool_task_set(args, agent, "claim")
        elif name == "task_done":
            res = tool_task_set(args, agent, "done")
        elif name == "write_file":
            res = tool_write_file(args, blocks, agent)
        elif name == "edit_file":
            res = tool_edit_file(args, blocks, agent)
        elif name == "studio_help":
            res = tool_studio_help(args)
        else:
            res = ("Alat '%s' tidak ada. Alat yang tersedia: list_dir, read_file, chat_history, task_list, "
                   "task_add, task_claim, task_done, write_file, edit_file, run, studio_help (+ perintah Roblox Studio)." % name)
    except ValueError as e:
        res = "DITOLAK: %s" % e
    except Exception as e:
        res = "GAGAL: %s" % e
    log("[%s] alat %s(%s) -> %d huruf" % (agent, name, clip(json.dumps(args, ensure_ascii=False), 80), len(res)))
    return clip(res, int(CFG["maxFileChars"]) + 600)


# ───────────────────────── HTTP ─────────────────────────
class Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    server_version = "KoomaConnect/" + VERSION

    def log_message(self, *a):
        pass

    def _json(self, status, obj):
        body = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        try:
            self.wfile.write(body)
        except Exception:
            pass

    def _guard(self):
        """Hanya extension Chrome di PC ini (atau program lokal) yang boleh bicara ke bridge."""
        host = (self.headers.get("Host") or "").lower()
        port = self.server.server_address[1]
        if host not in ("127.0.0.1:%d" % port, "localhost:%d" % port):
            return "host"
        origin = self.headers.get("Origin")
        if origin:
            if not origin.startswith("chrome-extension://"):
                return "origin"
            allowed = [str(x) for x in CFG["allowedExtensionIds"]]
            if allowed and origin[len("chrome-extension://"):].strip("/") not in allowed:
                return "extension"
        return None

    def do_OPTIONS(self):
        self._json(403, {"error": "tidak diizinkan"})

    def do_GET(self):
        bad = self._guard()
        if bad:
            return self._json(403, {"error": "ditolak (%s)" % bad})
        if self.path.split("?")[0] == "/status":
            return self._json(200, {
                "ok": True, "name": "KoomaConnect", "version": VERSION, "agents": CFG["agents"],
                "aiChat": os.path.isfile(chat_path("send_msg.ps1")),
                "read": _roots_text("readRoots"), "write": _roots_text("writeRoots"),
                "pwsh": bool(CFG["pwsh"]),
            })
        self._json(404, {"error": "tidak ada"})

    def do_POST(self):
        bad = self._guard()
        if bad:
            return self._json(403, {"error": "ditolak (%s)" % bad})
        if "application/json" not in (self.headers.get("Content-Type") or "").lower():
            return self._json(415, {"error": "harus application/json"})
        try:
            n = int(self.headers.get("Content-Length") or 0)
            if n > 2_000_000:
                return self._json(413, {"error": "terlalu besar"})
            data = json.loads(self.rfile.read(n).decode("utf-8") or "{}")
            if not isinstance(data, dict):
                raise ValueError
        except Exception:
            return self._json(400, {"error": "JSON tidak valid"})
        agent = canon_agent(data.get("agent"))
        if not agent:
            return self._json(400, {"error": "agent tidak dikenal"})
        path = self.path.split("?")[0]
        try:
            if path == "/hello":
                with LOCK:
                    st = agent_state(agent)
                    # keepCursor: chat baru dibuka otomatis di tengah jalan, pesan yang belum dijawab jangan dilewati
                    if (data.get("fresh") and not data.get("keepCursor")) or st["cursor"] is None:
                        msgs = read_messages()
                        st["cursor"] = msgs[-1]["id"] if msgs else 0
                        st["stopId"] = st["cursor"]
                    if data.get("fresh"):
                        st["used"] = 0
                        st["handoffWanted"] = False
                        ROLL_AT.pop(agent, None)
                        st["primerChars"] = 0
                        st["forceRollover"] = False
                        st["includeOwn"] = True
                        st["primerVer"] = ""      # diisi lewat /primed setelah aturan benar-benar terkirim
                        REPRIME_AT[agent] = time.time() + 600
                    save_state()
                log("[%s] sesi %s" % (agent, "baru" if data.get("fresh") else "dilanjutkan"))
                return self._json(200, {"ok": True, "agent": agent, "primer": primer(agent),
                                        "maxToolSteps": CFG["maxToolSteps"], "stepDelay": step_delay()})
            if path == "/primed":
                plen = len(primer(agent))
                with LOCK:
                    st = agent_state(agent)
                    st["primerVer"] = primer_version(agent)
                    st["primerChars"] = plen
                    st["used"] = int(st.get("used", 0)) + plen + 200
                    save_state()
                REPRIME_AT.pop(agent, None)
                log("[%s] aturan & daftar alat terkirim ke chat AI" % agent)
                return self._json(200, {"ok": True})
            if path == "/poll":
                wait = max(0.0, min(25.0, float(data.get("wait") or 0)))
                # Aturan/daftar alat berubah sejak chat AI ini dimulai -> minta extension mengirim ulang
                # (paling sering sekali per 60 detik, supaya extension lama tidak berputar-putar).
                with LOCK:
                    stale = agent_state(agent).get("primerVer") != primer_version(agent)
                if stale and wait > 0 and time.time() >= REPRIME_AT.get(agent, 0):
                    REPRIME_AT[agent] = time.time() + 60
                    upd = primer_update(agent)
                    b = ctx_budget(agent)
                    if b and ctx_used(agent) + len(upd) > 0.8 * b:
                        # chat ini sudah terlalu penuh untuk ditambah aturan baru: mulai chat baru saja
                        return self._json(200, {"rollover": True})
                    return self._json(200, {"reprime": True, "primer": upd})
                # pekerjaan yang terpotong karena ingatan penuh: buka chat baru, lalu sambung tanpa menunggu pesan baru
                cont = None
                with LOCK:
                    st = agent_state(agent)
                    h = st.get("handoff")
                    if h and wait > 0:
                        cur = int(st["cursor"] or 0)
                        if any(m["id"] > cur and m["id"] > st.get("stopId", 0) and is_stop_for(agent, m) for m in read_messages()):
                            st.pop("handoff", None)      # Kooma minta berhenti: jangan disambung
                            save_state()
                        elif st.get("forceRollover") and time.time() >= ROLL_AT.get(agent, 0):
                            ROLL_AT[agent] = time.time() + 30
                            cont = {"rollover": True}
                        else:
                            prompt = "\n".join([
                                '[KoomaConnect] LANJUTAN OTOMATIS pekerjaanmu dari chat sebelumnya (ingatannya penuh), tab "%s".' % room_name(h["room"]),
                                "PERMINTAAN ASLI:", h["request"],
                                "PERUBAHAN YANG SUDAH TERCATAT (jangan diulang): " + (changes_text(h.get("changes")) or "belum ada"),
                                "YANG SUDAH KAMU CATAT DI CHAT SEBELUMNYA:", h["note"],
                                "Itu hanya latar belakang: JANGAN ditulis ulang dan jangan membuat catatan baru. Pekerjaannya belum selesai, "
                                "jadi balasanmu sekarang harus SATU blok kc berisi perintah berikutnya (baca hanya bagian file yang akan diubah, "
                                "lalu edit_file). Jangan mengulang yang sudah selesai dan jangan minta konfirmasi. "
                                "Setelah benar-benar selesai, baru tulis jawaban akhir untuk ruang chat.",
                            ])
                            st["pending"] = {"cursor": cur, "owner": h["owner"], "chars": len(prompt), "room": h["room"],
                                             "request": h["request"], "chain": h["chain"], "deny": int(h.get("deny") or 0), "cont": True,
                                             "changes": list(h.get("changes") or [])}
                            cont = {"room": h["room"], "roomName": room_name(h["room"]), "ids": [cur], "ackCursor": cur,
                                    "prompt": prompt, "images": [], "continued": True}
                if cont:
                    if cont.get("continued"):
                        log("[%s] menyambung pekerjaan di chat baru (sambungan ke-%d)" % (agent, h["chain"]))
                    return self._json(200, cont)
                end = time.time() + wait
                sig = None
                while True:
                    cur = msg_signature()
                    if cur != sig:
                        sig = cur
                        r = scan(agent)
                        if r:
                            # ingatan chat AI hampir penuh (atau situsnya baru saja gagal): kerjakan di chat baru.
                            # Paling sering sekali per 30 detik; extension lama mengabaikannya dan pekerjaan tetap jalan.
                            if r.get("ids") and need_rollover(agent) and time.time() >= ROLL_AT.get(agent, 0):
                                ROLL_AT[agent] = time.time() + 30
                                log("[%s] ingatan chat %d/%d huruf -> minta chat baru" % (agent, ctx_used(agent), ctx_budget(agent)))
                                return self._json(200, {"rollover": True})
                            return self._json(200, r)
                    if time.time() >= end:
                        return self._json(200, {})
                    time.sleep(0.4)
            if path == "/ack":
                with LOCK:
                    st = agent_state(agent)
                    cur = int(data.get("cursor") or 0)
                    st["cursor"] = max(int(st["cursor"] or 0), cur)
                    pend = st.get("pending") or {}
                    if pend.get("cursor") == cur:
                        st["job"] = {"cursor": cur, "owner": bool(pend.get("owner")), "room": pend.get("room"),
                                     "request": pend.get("request"), "chain": int(pend.get("chain") or 0),
                                     "deny": int(pend.get("deny") or 0), "changes": list(pend.get("changes") or [])}
                        st["handoffWanted"] = False
                        if pend.get("cont"):
                            st.pop("handoff", None)
                        st["used"] = int(st.get("used", 0)) + int(pend.get("chars") or 0)
                    st.pop("includeOwn", None)
                    room = str(data.get("room") or "main")
                    st["seen"][room] = max(int(st["seen"].get(room, 0)), cur)
                    save_state()
                return self._json(200, {"ok": True})
            if path == "/send":
                text = str(data.get("text") or "")
                site_retry = False
                if is_site_error(text):
                    # error bawaan situs yang tidak hilang setelah dikirim ulang: coba sekali-dua kali lagi di chat baru yang bersih
                    with LOCK:
                        st = agent_state(agent)
                        job = st.get("job") or {}
                        chain, deny = int(job.get("chain") or 0), int(job.get("deny") or 0)
                        if job.get("request") and chain < MAX_HANDOFFS and deny < 2:
                            st["handoff"] = {"room": str(data.get("room") or job.get("room") or "main"),
                                             "note": ("(Tidak ada catatan: chat sebelumnya terhenti karena error situs. Cek dulu keadaan file sekarang "
                                                      "dengan read_file/search_file, lalu lanjutkan permintaan aslinya dari bagian yang belum dikerjakan.)"),
                                             "deny": deny + 1, "request": job["request"], "owner": bool(job.get("owner")), "chain": chain + 1,
                                             "changes": list(job.get("changes") or [])}
                            st["handoffWanted"] = False
                            st["forceRollover"] = True
                            save_state()
                            site_retry = True
                if site_retry:
                    log("[%s] SITUS GAGAL (%d/%d huruf): %s -> diulang otomatis di chat baru (sambungan ke-%d)"
                        % (agent, ctx_used(agent), ctx_budget(agent), clip(text.strip(), 80), chain + 1))
                    return self._json(200, {"ok": True, "id": 0, "continued": True})
                if is_site_error(text):
                    # kalimat error bawaan situs AI: jangan diteruskan sebagai jawaban
                    b = ctx_budget(agent)
                    used = ctx_used(agent)
                    with LOCK:
                        agent_state(agent)["forceRollover"] = True
                        save_state()
                    log("[%s] SITUS GAGAL (%d/%d huruf): %s" % (agent, used, b, clip(text.strip(), 120)))
                    with LOCK:
                        _job = agent_state(agent).get("job") or {}
                        done = changes_text(_job.get("changes"))
                        tried = int(_job.get("chain") or 0)
                    text = ("KoomaConnect: %s berhenti karena situsnya terus membalas pesan error bawaan (\"%s\")%s.\n\n"
                            "Yang sempat dikerjakan sebelum berhenti: %s.\n\n"
                            "Laporan akhir dari %s tidak ada, jadi cek hasilnya sendiri. Untuk melanjutkan, kirim lagi ke @%s "
                            "(otomatis mulai di chat baru)."
                            % (agent, clip(text.strip(), 110),
                               ", walau sudah dicoba ulang di %d chat baru" % tried if tried else "",
                               done or "belum ada file yang berubah", agent, agent))
                else:
                    with LOCK:
                        st = agent_state(agent)
                        job = st.get("job") or {}
                        chain, deny = int(job.get("chain") or 0), int(job.get("deny") or 0)
                        ok_job = bool(job.get("request")) and not text.startswith("KoomaConnect:") and chain < MAX_HANDOFFS
                        denied = ok_job and deny < 2 and len(text) < 2500 and bool(DENY_RE.search(text))
                        take = bool(ok_job and (st.get("handoffWanted") or denied))
                        if take:
                            # ingatan chat penuh di tengah pekerjaan: simpan catatannya, sambung di chat baru tanpa melapor ke ruang chat
                            note = text[:8000]
                            if denied:
                                # AI mengaku tidak punya alat: chat-nya macet. Ulangi di chat baru yang bersih, tanpa melapor ke ruang chat.
                                note = ("(Tidak ada catatan: chat sebelumnya macet sebelum pekerjaan selesai. Cek dulu keadaan file sekarang "
                                        "dengan read_file/search_file, lalu kerjakan permintaan aslinya dengan edit_file / write_file / run.)")
                            st["handoff"] = {"room": str(data.get("room") or job.get("room") or "main"), "note": note,
                                             "deny": deny + (1 if denied else 0),
                                             "request": job["request"], "owner": bool(job.get("owner")),
                                             "chain": int(job.get("chain") or 0) + 1,
                                             "changes": list(job.get("changes") or [])}
                            st["handoffWanted"] = False
                            st["forceRollover"] = True
                            save_state()
                    if take:
                        log("[%s] %s -> disambung otomatis di chat baru (sambungan ke-%d)"
                            % (agent, "AI mengaku tidak punya alat (chat macet)" if denied else "ingatan penuh di tengah pekerjaan",
                               st["handoff"]["chain"]))
                        return self._json(200, {"ok": True, "id": 0, "continued": True})
                    # AI berhenti di tengah jalan / minta izin lanjut: suruh lanjut di chat yang sama (hanya extension baru yang paham)
                    nudge = None
                    with LOCK:
                        st = agent_state(agent)
                        job = st.get("job") or {}
                        if (data.get("nudgeOk") and job.get("request") and job.get("owner") and int(job.get("nudges") or 0) < MAX_NUDGES
                                and len(text) < 4000 and GIVEUP_RE.search(text)):
                            job["nudges"] = int(job.get("nudges") or 0) + 1
                            nudge = ("[KoomaConnect] Pekerjaan itu BELUM selesai, dan batas perintah BELUM habis (terpakai %d dari %d). "
                                     "Balasanmu barusan tidak dikirim ke ruang chat. Jangan berhenti, jangan minta izin atau konfirmasi: "
                                     "lanjutkan SEKARANG dengan menulis blok kc berikutnya (baca bagian file yang akan diubah, lalu edit_file). "
                                     "Tulis jawaban akhir hanya kalau permintaan aslinya sudah benar-benar selesai dikerjakan."
                                     % (int(job.get("tools") or 0), CFG["maxToolSteps"]))
                            save_state()
                    if nudge:
                        ctx_add(agent, len(text) + len(nudge))
                        log("[%s] berhenti di tengah jalan -> disuruh lanjut (%d/%d): %s"
                            % (agent, job["nudges"], MAX_NUDGES, clip(text.strip().replace("\n", " "), 70)))
                        return self._json(200, {"ok": True, "id": 0, "nudge": nudge})
                    ctx_add(agent, len(text))
                data["text"] = text
                mid = send_message(agent, data.get("room"), data.get("text"))
                with LOCK:
                    st = agent_state(agent)
                    room = str(data.get("room") or "main")
                    st["seen"][room] = max(int(st["seen"].get(room, 0)), mid)
                    save_state()
                return self._json(200, {"ok": True, "id": mid})
            if path == "/image":
                full = image_file(data.get("path"))
                if not full:
                    return self._json(404, {"error": "gambar tidak ditemukan"})
                if os.path.getsize(full) > MAX_IMAGE_BYTES:
                    return self._json(413, {"error": "gambar terlalu besar"})
                with open(full, "rb") as fh:
                    b64 = base64.b64encode(fh.read()).decode("ascii")
                name = os.path.basename(full)
                return self._json(200, {"ok": True, "name": name, "data": b64,
                                        "mime": IMG_MIME[os.path.splitext(name)[1].lower()]})
            if path == "/typing":
                set_typing(agent, bool(data.get("on")))
                return self._json(200, {"ok": True})
            if path == "/tool":
                room = str(data.get("room") or "main")
                fit = lambda payload: ({**payload, "result": ctx_fit(agent, payload["result"])}
                                       if "result" in payload else payload)
                with LOCK:
                    _j = agent_state(agent).get("job")
                    if isinstance(_j, dict):
                        _j["tools"] = int(_j.get("tools") or 0) + 1
                if isinstance(data.get("blocks"), list):     # isi file/kode yang ditulis AI juga memakan ingatan
                    ctx_add(agent, sum(len(str(x)) for x in data["blocks"]))
                if str(data.get("name") or "").strip().lower() == "run":
                    rid, err = start_run(agent, data.get("args") if isinstance(data.get("args"), dict) else {})
                    if err:
                        return self._json(200, fit({"ok": True, "result": err}))
                    return self._json(200, fit(wait_run(agent, rid, 20)))
                tname = str(data.get("name") or "").strip()
                targs = data.get("args") if isinstance(data.get("args"), dict) else {}
                tblocks = [str(b) for b in data.get("blocks")] if isinstance(data.get("blocks"), list) else []
                if CFG["allowStudio"] and tname not in BUILTIN_TOOLS and STUDIO.tool(tname):
                    sargs, err = studio_prepare(agent, tname, targs, tblocks)
                    if err:
                        return self._json(200, fit({"ok": True, "result": err}))
                    return self._json(200, fit(wait_run(agent, start_studio(agent, tname, sargs), 20)))
                return self._json(200, fit({"ok": True, "result": run_tool(agent, room, tname, targs, tblocks)}))
            if path == "/tool_wait":
                p = wait_run(agent, data.get("id"), data.get("wait"), bool(data.get("cancel")))
                if "result" in p:
                    p = {**p, "result": ctx_fit(agent, p["result"])}
                return self._json(200, p)
        except Exception as e:
            log("[%s] ERROR %s: %s" % (agent, path, e))
            return self._json(500, {"error": str(e)})
        self._json(404, {"error": "tidak ada"})


def install_cleanup():
    """Saat bridge ditutup (Ctrl+C, jendela ditutup), matikan juga proses anak:
    sambungan Roblox Studio (StudioMCP.exe) dan perintah yang masih berjalan."""
    import atexit

    def clean(*_):
        try:
            STUDIO.stop()
        except Exception:
            pass
        for r in list(RUNS.values()):
            if r.get("proc") is not None and not r["done"].is_set():
                _kill_tree(r["proc"])

    atexit.register(clean)
    if os.name == "nt":
        try:
            import ctypes
            proto = ctypes.WINFUNCTYPE(ctypes.c_int, ctypes.c_uint)

            def on_console(_event):
                clean()
                return 0            # lanjutkan penanganan bawaan Windows/Python

            install_cleanup.keep = proto(on_console)
            ctypes.windll.kernel32.SetConsoleCtrlHandler(install_cleanup.keep, True)
        except Exception:
            pass


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default=os.path.join(ROOT, "config.json"))
    a = ap.parse_args()
    load_config(a.config)
    load_state()
    print("")
    print("  KoomaConnect Bridge v%s" % VERSION)
    print("  ai_chat : %s" % CFG["aiChatDir"])
    print("  AI web  : %s" % ", ".join(CFG["agents"]))
    show = _roots_text
    print("  Folder kerja : %s" % CFG["workDir"])
    print("  Boleh dibaca : %s" % show("readRoots"))
    print("  Tulis/edit   : %s" % (show("writeRoots") if CFG["allowWrite"] else "MATI"))
    print("  Jalankan perintah: %s   (untuk pesan dari: %s)" % (
        "AKTIF" if CFG["allowRun"] else "MATI", owners_text()))
    print("  File rahasia : %s" % ("TERTUTUP" if CFG["protectSecrets"] else "TERBUKA"))
    print("  Roblox Studio: %s" % ("AKTIF" if CFG["allowStudio"] else "MATI"))
    print("  Jeda antar-perintah: %s" % ("%g-%g detik (acak)" % tuple(step_delay()) if step_delay()[1] > 0 else "tanpa jeda"))
    print("  Batas ingatan : %s" % (", ".join("%s %s" % (a, ("%d huruf" % ctx_budget(a)) if ctx_budget(a) else "tanpa batas")
                                              for a in CFG["agents"])))
    print("")
    if not os.path.isfile(chat_path("send_msg.ps1")):
        print("  [!] send_msg.ps1 tidak ditemukan di folder ai_chat. Cek 'aiChatDir' di config.json.")
    if not CFG["pwsh"]:
        print("  [!] pwsh (PowerShell 7) tidak ditemukan. Balasan tidak akan bisa dikirim.")
    try:
        srv = ThreadingHTTPServer(("127.0.0.1", int(CFG["port"])), Handler)
    except OSError as e:
        print("  [!] Port %s tidak bisa dipakai: %s" % (CFG["port"], e))
        print("      Ganti 'port' di config.json (dan di popup extension), lalu jalankan lagi.")
        sys.exit(1)
    srv.daemon_threads = True
    install_cleanup()
    log("Bridge online di http://127.0.0.1:%s  (Ctrl+C untuk berhenti)" % CFG["port"])
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        print("\n  Berhenti.")


if __name__ == "__main__":
    main()
