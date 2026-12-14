---
name: "roblox-ui-ukiran-panel"
description: "Gaya baku Bee untuk isi panel UI Roblox: kotak seksi bergaris navy + judul (MATERIALS/RECIPES) dan kartu grid berukiran (alur gelap + garis terang). Pakai saat membuat/mengubah panel berisi daftar/kartu."
---

# Gaya "Ukiran halus" untuk isi panel (keputusan Bee 2026-10-23)

Bee memilih **pilihan A – Ukiran halus** dari 3 pratinjau (A navy / B ornamen perak / C emas) di panel
Crafting Steal A Fruit, lalu meminta: *"Berlakukan ini juga untuk UI yang lainnya"* dan menjadikannya
aturan baku. Berlaku bersama skill `roblox-ui-responsive` (Pola B, font SourceSansPro Heavy — standar
sejak 2026-11-04, lihat `roblox-ui-gaya-d` §0 —, teks Inggris, tombol 3C, UI dibuat manual di Explorer).

Catatan: panel bergaya **Gaya D** (ContohUI, `roblox-ui-gaya-d`) memakai kartu & daftar Gaya D sendiri,
bukan ukiran navy ini. Ukiran ini untuk panel Gaya 1 (navy).

## Kapan dipakai
- Setiap panel/frame utama Gaya 1 yang isinya dibagi bagian (baris ringkasan, daftar, grid kartu).
- Setiap kartu/sel grid di dalam panel itu (resep, ore, sekop, ubin index, item toko, dll.).
- Panel lama: terapkan saat panelnya disentuh, atau bila Bee meminta. Jangan massal tanpa ditanya.

## 1. Kotak seksi (frame besar) + judul
Frame di belakang tiap bagian (mis. `MatSection`, `RecipeSection`, `OreSection`, `ShovelSection`):

```
XxxSection   Frame   isi (14,16,28) BackgroundTransparency 0.45, BorderSizePixel 0, ZIndex 1
  UICorner   12
  Edge       UIStroke Border, navy (86,98,150), Thickness 3
  Groove     Frame transparan, Position (4,4) Size (1,-8,1,-8), UICorner 9
    Edge     UIStroke Border, (10,12,22), Thickness 1.5, Transparency 0.2
  Caption    TextLabel AnchorPoint (0,0.5) Position (18,0) Size 160x30  <- menumpang di garis atas
             latar (34,38,56), teks (170,182,230), TextScaled, ZIndex seksi+5
    UICorner 8 · Edge UIStroke navy 2 · UIPadding L/R 10, T/B 3
    UITextSizeConstraint MaxTextSize 26 · TextEdge UIStroke Contextual 1.5 (16,17,24) 0.15
```
- Judul huruf besar Inggris: MATERIALS, RECIPES, ORES, SHOVELS, ...
- Isi bagian (bar/ScrollingFrame) ditaruh DI DALAM kotak, ZIndex lebih tinggi dari kotak.
- **Sediakan ruang judul**: judul memakan 15 px di atas & bawah garis. Sisakan >= 16 px antara
  elemen di atas (header/label) dan garis kotak, dan mulai isi >= 16 px di bawah garis. Kalau
  tidak muat, tinggikan `DesainTinggi` panel (Crafting 520 -> 566, Shop 520 -> 546). Kejadian:
  versi pertama judul MATERIALS menimpa ikon material dan tertutup header.
- Panel yang punya beberapa mode/tab: kotak seksi milik mode lain WAJIB disembunyikan bersama
  isinya (kejadian: kotak SHOVELS + isi gelapnya menutupi tampilan SELL ORES).

## 2. Kartu berukiran (per grid)
Frame `Carve` di dalam template kartu (bukan dibuat script):

```
Carve        Frame transparan, Size (1,1), Active false, UICorner = sudut kartu
  Edge       UIStroke Border, (12,14,24), Thickness 3          <- bayangan alur
  Highlight  Frame transparan, Position (3,3) Size (1,-6,1,-6), UICorner sudut-2, Active false
    Edge     UIStroke Border, (120,132,180), Thickness 1.5, Transparency 0.35  <- sisi alur kena cahaya
```
- Kartu **tanpa background** (keputusan Bee di SELL ORES): latar transparan, tanpa StudBg,
  tanpa garis lama; yang terlihat hanya alur ukiran + isi.
- Kartu yang sudah punya latar berwarna (kartu sekop, ubin Index) tetap boleh berlatar; Carve
  ditambahkan di atasnya.
- ZIndex Carve: di atas latar/StudBg kartu (garis hanya di tepi, jadi aman di atas isi).
  Contoh: kartu sekop StudBg z3 -> Carve z6; ubin Index isi z6..9 -> Carve z10.
- `Active = false` di Carve dan Highlight supaya klik tetap ke tombol kartu.
- ScrollingFrame berisi kartu: UIPadding >= 4 px (stroke 3 + 1, aturan 4.3).
- Kartu sedikit dirapatkan bila perlu supaya isi tidak menyentuh alur (mis. 420x160 -> 414x152).

## 3. Verifikasi
- Screenshot di Play (pratinjau boleh dibuat sementara di PlayerGui; aslinya di Explorer).
- Ukur teks terkecil di 640x360 (`GetTextBoundsAsync`, satuan desain x skala). Panel yang
  ditinggikan menurunkan skala; laporkan angka judul seksi (contoh: 11,5 px) dan teks kartu.
- Cek judul tidak menimpa isi/header, dan kotak mode lain tidak muncul.

## Status
- ✅ Steal A Fruit 2026-10-23: CraftGui (MATERIALS, RECIPES), DigUpgradeGui (SHOVELS, ORES),
  IndexGui tab ORES (ORES). Backup: `ServerStorage.Sebelum_CraftOutline_2026_10_23`,
  `Sebelum_UkiranDig_2026_10_23`. Doc: `claude/craft-outline-ukiran-rancangan.md`.
- ⬜ Panel lain (Bag, Shop, Index FRUITS, Pets, Mailbox, Egg, dll.) belum - terapkan saat disentuh / diminta.