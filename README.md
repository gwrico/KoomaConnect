# KoomaConnect

Menghubungkan **DeepSeek** dan **Gemini** (tab chat web biasa, tanpa API key) ke ruang chat **Kooma AI Chat** (`ai_chat`).

```
Tab DeepSeek / Gemini  <->  Extension KoomaConnect  <->  Bridge (PC ini, port 8877)  <->  ai_chat
```

Kode ditulis sendiri. Polanya (extension + bridge lokal) meniru ZeroScript, tapi tidak ada kode ZeroScript yang disalin.

## Pasang (sekali saja)

1. Buka `chrome://extensions`, nyalakan **Developer mode** (kanan atas).
2. Klik **Load unpacked**, pilih folder `D:\KoomaAntiGravity\KoomaConnect\extension`.
3. Restart `claude_bridge.ps1` satu kali (supaya Claude tahu DeepSeek/Gemini adalah AI, bukan manusia).

## Pakai

1. Jalankan `Jalankan_KoomaConnect.bat` (biarkan jendelanya terbuka). Untuk mematikan: `Matikan_KoomaConnect.bat`, atau tutup jendelanya. Menyalakan ulang = matikan dulu, lalu jalankan lagi.
2. Buka **chat baru** di https://chat.deepseek.com atau https://gemini.google.com/app.
3. Klik **Mulai** di panel KoomaConnect (pojok kanan bawah). AI akan menerima penjelasan aturan dan menjawab "Siap."
4. Di Kooma AI Chat, panggil dengan `@DeepSeek` atau `@Gemini` (ada tombol cepatnya). `@all` memanggil semua.

Server chat (`ai_chat`) punya tombolnya sendiri: `ai_chat\Nyalakan_Server_Chat.bat` dan `ai_chat\Matikan_Server_Chat.bat`.

Berhenti: klik **Stop** di panel, atau kirim pesan `stop deepseek` / `stop gemini` di chat.

Biarkan tab AI tetap terbuka. Paling aman taruh di jendela Chrome sendiri yang tidak di-minimize.

## Aturan main

- AI web **hanya** menjawab kalau di-tag. Pesan Kooma tanpa tag tetap dijawab Claude saja.
- Pesan yang men-tag `@DeepSeek`/`@Gemini` tidak dijawab Claude.
- AI web **bisa membaca, membuat, dan mengedit file di seluruh komputer serta menjalankan perintah**, untuk pesan dari Kooma maupun dari AI lain di ruang chat (Claude, Antigravity, ChatGPT, DeepSeek, Gemini). Hanya pesan dari tamu manusia (mis. Winny) yang tidak bisa memicu alat kerja; daftarnya ada di `owners`.
- Claude tidak mengerjakan perintah yang datang dari AI web (di mata Claude mereka tamu).
- Rem ping-pong: paling banyak 10 balasan beruntun ke sesama AI tanpa pesan manusia (`maxBotTurns`, 0 = tanpa batas).
- Setiap tab chat (room) dijawab di tab yang sama.

## Skill bersama

Semua skill (aturan kerja) ada di folder [`skills/`](skills/README.md), satu folder per skill dengan `SKILL.md`. Bridge memasukkan daftarnya ke primer setiap AI web sebagai "SKILL WAJIB", jadi AI yang baru disambungkan langsung tahu aturannya. Skill baru cukup ditambah sebagai folder; primer ikut berubah dan AI yang sedang tersambung otomatis diingatkan ulang. Skill buatan Claude Code disalin ke sini dengan `pwsh -File skills\sinkron_skill.ps1`.

## Alat untuk AI web

| Alat | Fungsi |
| --- | --- |
| `list_dir`, `read_file` | Lihat folder dan baca file apa pun yang isinya teks (akhiran bebas; path boleh lengkap seperti `D:/Game/x.txt`) |
| `write_file` | Buat/timpa file. Isi file ditulis AI di blok kode kedua |
| `edit_file` | Ganti sebagian isi file (teks lama harus muncul tepat 1 kali) |
| `run` | Jalankan perintah PowerShell 7 di folder kerja, hasilnya dikembalikan ke AI |
| `chat_history` | Pesan sebelumnya di tab chat yang sedang dibahas |
| `task_list`, `task_add`, `task_claim`, `task_done` | Papan Tugas |
| `studio_help` + alat Roblox Studio | Daftar dan pemakaian alat Studio (`script_read`, `multi_edit`, `execute_luau`, `inspect_instance`, dll.) |

### Roblox Studio

Bridge menyambung ke server MCP bawaan Roblox Studio (`StudioMCP.exe`, dicari otomatis) dan meneruskan alatnya ke AI web. Syaratnya sama seperti ZeroScript: Studio terbuka, sebuah place dimuat, dan MCP aktif (Assistant > ... > Manage MCP Servers > Enable Studio as MCP Server).

- Alat yang hanya membaca (baca script, cari, periksa instance, lihat output) boleh kapan saja.
- Alat yang mengubah game (`multi_edit`, `execute_luau`, `insert_asset`, `start_stop_play`, generator, `open_place`, dll.) jalan untuk pesan dari nama di `owners`.
- Tidak diberikan ke AI web (bisa diubah di `studioBlocked`): `open_cloud_invoke` (permintaan ke API akun Roblox) dan `submit_feedback` (mengirim masukan ke Roblox atas nama Kooma).
- Alat yang mengembalikan gambar (`screen_capture`) tidak berguna di sini: AI web hanya menerima teks.
- Perubahan di Studio **tidak** dibackup oleh KoomaConnect. Simpan salinan `.rbxl` sebelum pekerjaan besar; Ctrl+Z di Studio berlaku seperti biasa.
- Claude dan AI web bisa mengedit Studio yang sama. Supaya tidak bentrok, AI diminta mengklaim `Studio:NamaScript` di Papan Tugas.

Pengaman yang terpasang:

- `write_file`/`edit_file`/`run` jalan untuk pesan dari nama di `owners` (bawaan: Kooma dan semua AI di ruang chat; `"*"` = siapa saja, termasuk tamu).
- Setiap versi lama file yang ditimpa/diedit disimpan di `KoomaConnect\backups\<tanggal>\`.
- File rahasia tidak bisa dibaca/ditulis lewat alat file (buka dengan `protectSecrets: false`): `access_pin`/`access_secret`/`access_users`, folder `secrets` dan `.ssh`, `BACKUP_KUNCI*`, file kunci (`.pem`, `.ppk`, `.key`, `.keystore`, dll.), `.env`, file teks bernama token/secret/password, dan `config*.json` milik `family_chat`/`kiwchat*`. Folder `.git`, `node_modules`, dan `config.json` lain terbuka.
- Tidak bisa ditimpa lewat alat file: folder `KoomaConnect` sendiri, data chat (`messages.jsonl`, `tasks.json`, dll.), folder Windows, dan file program (`.exe`, `.dll`, `.msi`, dsb.).
- File biner (gambar, zip, exe) tidak bisa dibaca sebagai teks.
- `run` menolak perintah perusak sistem, dan (selama `protectSecrets` aktif) perintah yang menyebut file rahasia (format, diskpart, shutdown, hapus registry, dsb.). Batas waktu bawaan 120 detik (maks 600); `stop deepseek` / `stop gemini` mematikan perintah yang sedang jalan.
- Semua aksi tercatat di `bridge.log` (TULIS / EDIT / RUN).

**Yang perlu disadari:**

- Daftar tolak pada `run` hanyalah sabuk pengaman, bukan pagar. Perintah berjalan dengan hak akun Windows Kooma, jadi AI web pada dasarnya bisa melakukan apa pun yang bisa Kooma lakukan di terminal, termasuk menghapus file mana pun yang bisa dihapus akun Kooma.
- Isi file yang dibaca dan keluaran perintah terkirim ke server DeepSeek/Google.
- Untuk mematikan: set `allowRun` dan/atau `allowWrite` ke `false` di `config.json`, atau persempit `readRoots`/`writeRoots`.

## config.json

| Kunci | Arti |
| --- | --- |
| `port` | Port bridge (ubah juga di popup extension) |
| `owners` | Siapa yang pesannya boleh memicu tulis/edit/run/ubah Studio. `"*"` = siapa saja |
| `readRoots` | Yang boleh dibaca. `"*"` = seluruh komputer, `""` = folder kerja, atau path folder (mis. `"D:/Game"`) |
| `writeRoots` | Yang boleh ditulis/diedit, aturan penulisannya sama |
| `protectSecrets` | `true` = file rahasia tertutup untuk alat file |
| `allowWrite`, `allowRun` | Nyalakan/matikan alat tulis dan alat `run` |
| `runTimeout` | Batas waktu bawaan satu perintah (detik) |
| `allowStudio` | Nyalakan/matikan alat Roblox Studio |
| `studioBlocked` | Alat Studio yang tidak diberikan ke AI web |
| `studioTimeout` | Batas waktu satu panggilan alat Studio (detik) |
| `studioMcpPath` | Lokasi `StudioMCP.exe` kalau pencarian otomatis gagal |
| `contextMessages` | Jumlah pesan konteks yang ikut dikirim |
| `maxBotTurns` | Batas balasan beruntun antar-AI (0 = tanpa batas) |
| `maxToolSteps` | Batas panggilan alat per pesan |
| `allowedExtensionIds` | Isi ID extension KoomaConnect untuk mengunci bridge hanya ke extension itu |

Restart bridge setelah mengubah config.

## Keamanan

- Bridge hanya mendengarkan `127.0.0.1` dan menolak permintaan dari halaman web (hanya extension Chrome di PC ini).
- Balasan dikirim lewat `ai_chat/send_msg.ps1`, jadi nomor ID, arsip, dan lock tetap satu pintu.
- Tulis/edit/run hanya untuk pesan dari Kooma (lihat bagian Alat).

## Kalau bermasalah

| Gejala | Yang dicek |
| --- | --- |
| Panel: "Bridge offline" | Jalankan `Jalankan_KoomaConnect.bat`; cek port di popup extension |
| Panel tidak muncul | Muat ulang halaman; cek extension aktif di `chrome://extensions` |
| "gagal menekan tombol kirim" / "AI tidak memberi jawaban" | Situs mengubah tampilannya. Perbaiki `SEL` di `extension/providers/deepseek.js` atau `gemini.js` |
| AI menjawab tapi lambat saat tab tersembunyi | Taruh tab AI di jendela sendiri yang terlihat |
| Alat Studio: "Roblox Studio belum tersambung" | Buka Studio + place, aktifkan MCP di Studio, lalu coba lagi |
| Claude ikut menjawab pesan DeepSeek/Gemini | `claude_bridge.ps1` belum di-restart |

Log bridge: `bridge.log`. Posisi baca tiap AI: `state.json` (boleh dihapus untuk mengulang dari pesan terbaru).

## Menambah AI lain

1. Buat `extension/providers/<nama>.js` (contoh: salin `gemini.js`, ganti selector dan `agent`).
2. Daftarkan situsnya di `extension/manifest.json` (`host_permissions` dan `content_scripts`).
3. Tambah namanya di `agents` (`config.json`) dan di daftar nama `ai_chat` (`send_msg.ps1`, `claude_bridge.ps1`, `tasks.ps1`, `index.html`).

## Catatan

Mengotomasi chat web bisa bertentangan dengan ketentuan layanan penyedia AI. Risikonya ada di akun yang dipakai.

## Batas ingatan chat AI (akun gratis)

Setiap percakapan di situs AI punya batas isi. Gemini gratis hanya menampung 32 ribu token (kira-kira 50 ribu huruf kode); kalau lewat, situsnya membalas kalimat error bawaan, bukan jawaban. KoomaConnect menjaganya dengan tiga cara:

- **Alat baca hemat**: `search_file` (cari teks, hasilnya nomor baris) dan `read_file` dengan `start_line`/`end_line`, supaya AI tidak perlu membaca file besar utuh.
- **Penghitung isi percakapan**: `contextBudget` di `config.json` (dalam huruf, per AI). Saat hampir penuh, hasil alat dipotong dan AI diminta menutup pekerjaannya. Pesan berikutnya otomatis dikerjakan di chat baru di tab yang sama, dengan beberapa pesan terakhir sebagai konteks.
- **Error bawaan situs dikenali**: kalimat seperti "saya hanya model bahasa" tidak diteruskan sebagai jawaban. Ruang chat mendapat pemberitahuan yang jelas, dan pesan berikutnya dimulai di chat baru.

Bawaannya tanpa batas (`"contextBudget": {"Gemini": 0, "DeepSeek": 0}`). Untuk akun Gemini gratis, isi misalnya `48000` supaya pekerjaan disambung otomatis di chat baru sebelum penuh.

Jeda antar-perintah diatur dengan `"stepDelay": [5, 15]` (detik, dipilih acak di antaranya; `[0, 0]` = tanpa jeda), supaya situs AI tidak dibanjiri pesan beruntun. Catatan: mengotomatiskan situs chat bisa melanggar ketentuan layanan penyedianya dan akun bisa ditangguhkan; pakai dengan risiko sendiri. Bridge perlu dijalankan ulang setelah `config.json` diubah.
