---
name: ui-anti-slop
description: Standar wajib Kooma untuk UI web/app (KiwChat, ai_chat, website, PWA, admin) supaya tidak terlihat "AI slop" - zero emoji UI (pakai ikon garis SVG sprite), tanpa pill ber-border neon, header 1 baris, kontras jelas di tema gelap & terang, inline code amber, ergonomi HP/PWA, plus checklist screenshot. Pakai SETIAP kali membuat/mengubah HTML/CSS/JS tampilan, tombol, tab, header, chip, bubble chat, atau komponen UI web, meski Kooma tidak menyebut "AI slop". Bukan untuk UI Roblox (pakai skill roblox-ui-*).
---

# UI Anti-AI-Slop & UI Craft (web/app)

Tujuan: tampilan terasa seperti aplikasi native buatan tim produk (Telegram/Slack/Linear/WhatsApp), bukan template AI. Berlaku di HP & PC, tema gelap & terang.

## 1. Zero emoji di UI
- Tombol, tab, header, menu, status, badge, toast, placeholder: **tanpa emoji** (☰ 💬 🔔 📋 ☀️ 🌙 📥 🔍 ✚ ✕ ⏳ 📄 ↓ ■ dll.).
- Pakai **ikon garis SVG seragam**: satu sprite `<svg hidden><symbol id="i-nama" viewBox="0 0 24 24">…</symbol></svg>`, dipanggil `<svg class="ic"><use href="#i-nama"/></svg>`.
- CSS ikon: `fill:none; stroke:currentColor; stroke-width:1.8; stroke-linecap:round; stroke-linejoin:round;` ukuran 16-20px, warna ikut `currentColor`.
- Helper JS kecil (`ic(name)`, `setBtn(el, icon, label)`) supaya ikon yang diganti dinamis tetap konsisten.
- Emoji boleh hanya di **konten user** (isi pesan, stiker), bukan di chrome UI.

## 2. Larangan layout "AI slop"
- Pill teks ber-border neon/hijau untuk sub-tab -> ganti **strip ikon (icon-only)** atau **underline tab** bersih; item aktif cukup latar netral lembut.
- Badge versi (`v4.7` neon) & subtitle marketing ("Real-Time • Markdown • Foto…") di header app -> hapus; versi cukup teks kecil di footer/menu.
- Kotak ber-border berlapis-lapis, card di dalam card, glow/gradient neon, bubble "pelangi" dengan border warna menyala -> pakai permukaan netral, 1 level elevasi.
- Tombol aksi warna neon menyala & tombol merah besar di composer -> warna aksen kalem, tombol sekunder kontekstual.
- Logo dengan glow, shadow berlebihan, terlalu banyak radius berbeda -> minimalis, radius konsisten (6/9/12/999).

## 3. Kontras & keterbacaan
- Chip/tombol penting tidak boleh tenggelam: teks `var(--text)`/`var(--text-soft)` (bukan `--muted`), latar terangkat lembut (`rgba(255,255,255,.07)` gelap, `#eef2f7` terang), **tanpa border kaku**.
- Identitas warna (per AI/user/kategori) cukup lewat **dot 6px** atau aksen nama, bukan border tebal.
- **Inline code / nama file / script / alamat** = teks **amber hangat** (`#f6cf78` gelap, `#b45309` terang) + latar tipis, tanpa border. Link tetap warna link + underline halus.
- Semua warna lewat CSS variable dengan pasangan `[data-theme="light"]`; cek kontras teks >= 4.5:1.

## 4. Ergonomi mobile & PWA
- Header **1 baris** ramping (~52px): kiri menu/judul/status titik; kanan ikon cari, **toggle tema (matahari/bulan)**, notifikasi. Teks status hanya saat ada masalah (mis. terputus).
- Di HP: cari = ikon yang membuka bar cari menimpa header; tidak ada input lebar permanen.
- Placeholder singkat ("Tulis pesan..."), `font-size:16px` di input HP (cegah auto-zoom iOS), `line-height` + tinggi cukup agar tidak terpotong.
- Tombol sekunder (Stop, dll.) jangan menjepit kotak ketik; taruh di bar status kontekstual.
- Footer bubble 1 baris kompak; `env(safe-area-inset-*)` untuk iOS standalone PWA; tidak ada overflow horizontal.
- Toggle tema tersedia 1 ketuk (header), tersimpan di `localStorage`, sinkron dengan tombol tema lain.

## 5. Checklist sebelum lapor selesai
1. Backup file dulu (`backup_YYYYMMDD_nama/`).
2. Grep emoji di markup/JS UI -> harus 0 di chrome UI.
3. Screenshot (puppeteer, mis. `website_tools/shot_aichat.js` / `shot_polish.js`): **PC 1440 & HP 390**, **tema gelap & terang** -> buka gambarnya dan lihat sendiri.
4. Cek: tidak ada error console/pageerror, semua `<use href>` ada symbol-nya, `scrollWidth <= innerWidth`, ID elemen & fitur lama tetap jalan.
5. Laporkan jujur apa yang belum dites.
