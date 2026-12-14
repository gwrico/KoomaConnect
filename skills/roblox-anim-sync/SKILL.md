---
name: roblox-anim-sync
description: "Aturan wajib Bee untuk sistem sync dance/animasi multi-player di Roblox (speed, crossfade, replika, koreksi fase). Pakai saat membuat/mengedit/mengecek script sync dance, AdjustSpeed, AnimationTrack, atau leader-follower."
---

# Sync Dance / Animasi Multi-Player (Roblox)

Tujuan: lead + semua follower (bisa 30+ orang) tampil SEFASE dan SEHALUS di layar siapa pun,
termasuk saat lead mengubah speed atau ganti dance. Aturan di bawah lahir dari bug nyata di
project Space Club — jangan diulang.

## Prinsip dasar

1. **Satu sumber kebenaran = model server**: `startTime`, `speed`, `applyAt` dari server, dibaca
   semua client lewat `workspace:GetServerTimeNow()`. Posisi yang benar SELALU dihitung dari
   rumus `((now - startTime) * speed) % Length`, bukan dari track pemain lain.
2. **Jangan percaya replikasi Roblox untuk fase**: replika track pemain lain selalu telat sebesar
   ping pemiliknya (beda-beda tiap orang). Tiap client harus MENYETEL SENDIRI replika semua penari
   yang modelnya diketahui (TimePosition + AdjustSpeed lokal) dari model server.
3. **Pemilik track harus "pendiam"**: Play/Stop/AdjustSpeed/TimePosition dari pemilik ter-replikasi ke
   semua pemain dan datang telat. Makin banyak event, makin kacau di layar orang lain.

## Larangan keras (penyebab bug "ada yang kecepetan, ada yang kepelanan")

- **JANGAN ramp/ease AdjustSpeed** (Heartbeat lerp speed lama→baru). Selama ramp posisi
  tertinggal ≈ Δspeed × setengah durasi ramp, lalu harus dikejar; dan tiap frame ramp = satu
  AdjustSpeed yang ikut ter-replikasi. Speed diganti INSTAN, satu event, tepat di `applyAt`.
- **JANGAN AdjustSpeed/ramp lokal pada replika pemain lain berdasarkan tebakan** sambil membiarkan
  replikasi aslinya juga masuk — dua sumber saling timpa ("mundur lalu naik lagi"). Kalau menyetel
  replika lokal, lakukan dari model server, dan pemiliknya tidak boleh mengirim event koreksi
  beruntun.
- **JANGAN bedakan crossfade leader vs follower** (mis. follower 0.08 dtk, leader 0.35 dtk).
  Panjang blend TIDAK mempengaruhi sinkron fase (TimePosition disamakan di frame yang sama dengan
  Play); yang telat cuma mulainya (ping). Fade time ikut ter-replikasi, jadi follower yang
  crossfade-nya pendek terlihat patah di layar lead juga. Semua pakai `AnimConfig.CrossfadeTime`.
- **JANGAN `SPEED_APPLY_DELAY` < 0.3 dtk**. Client dengan delay satu arah > delay itu menerima paket
  sesudah `applyAt` lewat → ganti speed telat → meleset → koreksi lagi. 0.30 dtk menampung ping
  ~600 ms. Solo (tanpa follower) boleh `applyAt = now`.
- **JANGAN loop koreksi dengan nudge speed (±%) sebagai pengejar utama sesudah ganti speed** —
  nudge ter-replikasi dan kelihatan sebagai kecepetan/kepelanan. Selisih kecil di momen ganti speed
  (≤ 1 frame × Δspeed) langsung di-snap TimePosition SAAT ITU JUGA (tidak kelihatan karena gerakan
  memang sedang berubah). Nudge hanya untuk drift kecil rutin.
- **JANGAN prediksi fase leader dari `track.TimePosition` replika atau dari ping** (sudah dicoba dua
  kali, hasilnya lebih parah). Fase hanya dari model server.

## Pola yang benar

**Server (`AnimationService`)**
- `broadcastSpeedChange`: `applyAt = now + SPEED_APPLY_DELAY` (0.30); fase dijaga kontinu tepat di
  `applyAt`: `newStart = applyAt - (applyAt - ls.startTime) * ls.speed / newSpeed`.
- Payload lengkap (startTime/speed/applyAt/seq) via `FireClient` hanya ke anggota chain
  (leader + follower). Ke semua client cukup ping ringan `discoveryOnly` (+ speed & startTime)
  saat mulai/ganti dance, dan satu paket `modelOnly` 0.4 dtk sesudah slider berhenti — supaya
  penonton di luar chain juga punya model fase.
- Slider di client di-throttle (≈0.15 dtk) + flush saat dilepas; rate limit server ≥ 10/dtk.

**Client (`DancePanel.Wire`)**
- `applySpeedNow` di `task.delay(applyAt - now)`: `AdjustSpeed` instan → snap TimePosition ke
  model kalau selisih > deadzone (0.03). Tidak ada ramp.
- Satu fungsi koreksi `correctTrackPhase(track, startTime, speed, enforceSpeed)` dipakai untuk
  track sendiri DAN replika: |diff| ≤ 0.03 biarkan; 0.03–0.25 nudge speed proporsional maks ±30%;
  > 0.25 snap TimePosition. Loop tiap 0.25 dtk.
- Model replika (`dancerStates[uid]`): dari payload lengkap (anggota chain, "hard" → speed
  replika dipaksa ikut model) atau dari discovery/modelOnly (penonton, "soft" → kalau speed replika
  beda dari model dan bukan nudge kita, JANGAN sentuh: ada perubahan speed yang belum kita tahu).
  Anggota chain = `leaderUserId == LP.UserId` atau `LP:GetAttribute("syncedPlayerId") == leaderUserId`.
- Cari replika track berdasarkan **AnimationId** (`track.Animation.AnimationId`), bukan Priority
  (Priority belum tentu ter-replikasi).
- Speed replika pemain lain diganti tepat di `applyAt` (task.delay), lalu snap posisi; sampai
  `applyAt` lewat, loop koreksi menahan diri (`pendingApplyAt`).
- `playDance`: set `TimePosition = expected` di frame yang sama dengan `Play`; kalau `Length` masih 0,
  tunggu aset lalu re-crossfade singkat (0.15) — jangan snap instan setelah crossfade selesai.
- Bersihkan `dancerStates[uid]` saat player keluar; key hasil RemoteFunction dipaksa `tonumber`.

## Batas yang tidak bisa dihilangkan kode (jelaskan jujur ke Bee)

- Selisih sisa = akurasi jam server antar device (~10–30 ms) — di bawah 1 frame, tidak terlihat.
- Follower dengan delay satu arah > `SPEED_APPLY_DELAY` mengalami jeda sesaat di layarnya sendiri
  (bukan di layar orang lain).
- Aset animasi yang belum terunduh (Length 0) baru bisa disamakan setelah siap — preload semua aset
  saat join.

## Cara kerja & tes

- Laporkan temuan + penyebab dulu, jangan ubah apa pun sebelum Bee setuju.
- Tes solo di Play via MCP: matikan `RKDKCW_WelcomeScreen.Enabled` (bisa nyala lagi — cek ulang),
  `RKDKCW_DancePanel.Enabled = true`, klik row/preset via `user_mouse_input` x/y (koordinat GUI
  tanpa inset; tool menambah inset sendiri). Pasang sampler Heartbeat (StringValue di PlayerGui)
  yang mencatat tiap perubahan `track.Speed` dan lompatan posisi: hasil benar = satu lompatan speed
  per klik, tidak ada nilai antara, tidak ada nudge susulan.
- Kasus lead + follower sungguhan hanya bisa diuji di live server / Test dengan ≥2 client — minta
  Bee mengecek dan laporkan sebagai belum teruji multi-client.