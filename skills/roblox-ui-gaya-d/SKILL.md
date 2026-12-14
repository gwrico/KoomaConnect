---
name: "roblox-ui-gaya-d"
description: "Gaya D (ContohUI) + font standar SourceSansPro Heavy untuk UI Roblox Bee; menggantikan aturan font Comic Neue di roblox-ui-responsive. Pakai saat membuat/mengubah UI, panel, tombol, atau teks."
---

# Gaya D ("Style D" / ContohUI) + Font standar SourceSansPro Heavy (keputusan Bee 2026-11-04)

Dipakai BERSAMA `roblox-ui-responsive`, `roblox-ui-toggle-button`, `roblox-ui-ukiran-panel`.
Kalau isi skill ini bertentangan dengan skill itu, **skill ini yang menang** (lebih baru).
Percakapan dengan Bee: bahasa Indonesia. Teks di game: bahasa Inggris (§1B responsive).

## 0. FONT STANDAR: SourceSansPro Heavy (menggantikan §1D Comic Neue)

Bee 2026-11-04: *"jadikan SourceSansPro Heavy menjadi standar font kita"*. Berlaku untuk SEMUA teks
baru (UI, BillboardGui, SurfaceGui, template, teks dari script) di semua gaya (1, 2, C, D).

```lua
label.FontFace = Font.new("rbxasset://fonts/families/SourceSansPro.json", Enum.FontWeight.Heavy)
```

- Jangan `.Font = Enum.Font.X` (memaksa weight lain). Selalu `.FontFace`.
- Mengukur lebar teks: paling akurat `TextService:GetTextBoundsAsync` dengan `FontFace` di atas.
  Kalau fungsi butuh `Enum.Font` (`GetTextSize`):
  - `Enum.Font.Cartoon` (Comic Neue) 7-11% LEBIH LEBAR dari SSP Heavy -> aman (sedikit longgar).
  - `Enum.Font.SourceSansBold` 1,5-3% LEBIH SEMPIT dari Heavy -> bisa overflow, JANGAN dipakai.
  - Terukur (ukuran 40): "The quick brown fox jumps over 123" Heavy 528 / Cartoon 564 / SourceSansBold 520.
- Pengecualian font TEMA tetap: Creepster (Halloween), Inconsolata (DevRing), PressStart2P.
- Steal A Fruit SUDAH dimigrasi 2026-11-04: 3.450 teks + 27 script (39 tempat). Backup script
  `ServerStorage.Sebelum_FontSSPHeavy_2026_11_04`. `StarterGui.ContohUI` sengaja TIDAK diubah
  (referensi asli). Uji Play: 926 teks tampil, TextFits=false 0.
- Proyek lain: teks baru langsung SSP Heavy; migrasi teks lama hanya kalau Bee minta.
- Di bagian lain skill responsive yang masih menyebut "Comic Neue Angular Bold" (§1D, §3D
  notifikasi, §5, checklist 27e, contoh kode): baca sebagai SourceSansPro Heavy.

## 1. Kapan memakai Gaya D

- Bee menyebut "Style D", "gaya D", "seperti ContohUI"; ATAU
- UI baru di **Steal A Fruit**: `ServerStorage.ReferensiUI.ContohUI` (dipindah dari StarterGui 2026-11-10 supaya tidak terkirim ke pemain) adalah referensi wajib tampilan UI project
  ini (Bee 2026-11-04) -> panel/popup baru memakai Gaya D.
- Place **Desa** (keputusan Bee 2026-12-02): SEMUA UI memakai Gaya D, termasuk HUD (HOME/SELL,
  bar Cian), KECUALI tas/inventory dan hotbar (tetap grid hitam transparan gaya Grow a Garden).
  Tombol MUSIC/BAG di topbar Roblox dan feed notifikasi dibiarkan (tanya Bee kalau mau diubah).
  Sudah dikonversi: SellGui, SeedShopGui, GearShopGui, RequestGui, TradeGui, MusicGui,
  HudButtonsGui, CianGui. Backup `ServerStorage.Sebelum_GayaD_Semua_2026_12_02`.
- Area yang sudah punya gaya lain (Dig = Gaya 2, panel navy lama = Gaya 1) tetap gayanya sampai
  Bee minta diganti. Satu panel tidak mencampur gaya.
- Toggle HUD (tombol buka/tutup panel, ON/OFF) tetap ikut `roblox-ui-toggle-button` (tanpa
  latar & outline). Tab di DALAM panel dan tombol X bukan toggle -> pakai gaya tombol Gaya D.

## 2. Ciri khas Gaya D (sumber: `ServerStorage.ReferensiUI.ContohUI.ItemShop`, contoh jadi: `ServerStorage.ReferensiUI.AuraStoreContohGui`)

- Panel gelap TEMBUS PANDANG (dunia terlihat), header kuning ber-stud, tab warna-warni ber-stud
  (TANPA garis kilap miring & TANPA outline hijau tab aktif, lihat §2b), kartu sewarna tab, harga hijau bergradasi, tombol Buy hijau / abu.
- **Semua ukuran pakai Scale**, termasuk `UICorner` (scale) dan `UIStroke` dengan
  **`StrokeSizingMode = ScaledSize`** (tebal = pecahan ukuran elemen). Isi panel otomatis
  proporsional berapa pun ukuran panel -> TIDAK perlu UIScale.
- **Garis ganda per objek**: satu objek boleh punya beberapa UIStroke dengan
  `BorderStrokePosition` Outer / Inner (garis luar hitam + garis dalam terang). Ini BERFUNGSI
  (terbukti di screenshot) - aturan lama "satu UIStroke per objek" (§4.16 responsive) sudah usang.
- **Gradasi dua tone di atas BackgroundColor3 berwarna** (UIGradient mengalikan): titik 0-0.42
  warna lebih gelap, 0.44-1 putih -> bagian bawah gelap, atas = warna asli. Pengecualian sah dari
  aturan "latar wajib putih" (§4.15 responsive) KHUSUS Gaya D. Pewarna script menulis
  `BackgroundColor3` + titik gradasi bawah, bukan latar putih.
- Tombol: `TextButton` Text "" + anak `TextLabel` (0.9 x 0.901) TextScaled ber-UIStroke
  Contextual hitam (29,29,29). Latar tombol berwarna + gradasi dua tone + `StudTexture`
  (tanpa `ShineFrame`, §2b).
- Teks: TextScaled, tanpa UITextSizeConstraint (ukuran ikut panel). Ukuran WAJIB diukur (§5).

## 2b. TANPA garis kilap putih miring & TANPA outline hijau tab (keputusan Bee 2026-12-02)

Bee (panel SELL Desa): *"garis transparan putih ini tidak usah, di semua button UI jangan ada ya"*
dan *"outline hijau pada tab dipilih juga tidak usah ada"*.
- `ShineFrame` (Frame putih transparan + UIGradient bergaris miring) TIDAK dipakai lagi di tombol,
  tab, tombol X, maupun kartu, di semua UI baru. Saat menyalin dari ContohUI / AuraStoreContohGui,
  hapus semua `ShineFrame`.
- Tab yang dipilih TIDAK diberi outline hijau (`SelectedStroke`). Penanda tab aktif: tab aktif warna
  penuh (`BackgroundTransparency` 0), tab lain sedikit pudar (`BackgroundTransparency` 0.35).
  Saat menyalin dari ContohUI / AuraStoreContohGui, hapus `SelectedStroke` di tab dan ganti baris
  script yang menyalakannya.
- Outline hijau penanda kartu yang sedang DIPEGANG (bukan tab) belum diputuskan Bee: tanya dulu
  sebelum menghapus atau menambahkannya di panel lain.
- Yang tetap: warna + gradasi dua tone, `StudTexture`, garis luar hitam + garis dalam.

### Catatan teks (terukur di Desa 2026-12-02)
- `UITextSizeConstraint.MaxTextSize` dihitung dalam PIKSEL LAYAR, tidak ikut `UIScale`. Di panel
  Pola B skala 1,38 (PC 1080p), Max 28 mengunci teks jadi 20 satuan desain. Kalau panel pakai
  UIScale: Max dinaikkan (100) dan ukuran teks diatur lewat TINGGI kotak teksnya.
- Mematikan `TextWrapped` pada label `TextScaled` ikut mematikan `TextScaled` (teks jadi 14 px
  tetap, kecil sekali). Biarkan `TextWrapped = true`; atur satu baris lewat tinggi kotak.
- Karena MaxTextSize berupa piksel sedangkan UIStroke IKUT UIScale, panel yang membesar membuat
  garis teks menelan huruf (judul jadi gumpalan hitam - Bee: "JELEK BANGET"). Solusi baku di Desa
  (KebunClient): simpan batas desain di Attribute `DesainMax` tiap UITextSizeConstraint lalu set
  `MaxTextSize = DesainMax x Skala.Scale` setiap skala berubah (juga untuk klon template lewat
  DescendantAdded). Teks & garisnya jadi proporsional di semua layar.
- Dialog kecil (mis. GIFT 516x348) jangan diskalakan sendiri sampai memenuhi layar: Attribute
  `PatokanTinggi` di Root (= tinggi panel utama, 702) membuat skalanya sama dengan panel lain.
- `fillIcon` / pengisi ViewportFrame hanya boleh menghapus Model/Camera/BasePart, supaya
  UICorner & UIStroke kotak ikon Gaya D tidak ikut terhapus.

## 3. Angka baku (salin dari ContohUI / AuraStoreContohGui, jangan dikarang)

Warna garis hitam baku = (29,29,29). Semua stroke `ScaledSize`.

**Panel** - BG (22,15,0) + UIGradient Rot -90 putih, Transparency 0.19 -> 0.44 · UICorner 0.02 ·
Stroke Outer (29,29,29) 0.007 + Inner (118,119,125) 0.005 (ZIndex 5).

**Header** - Pos (0.5,0.0652) Size (1,0.13) AP (0.5,0.5) · BG (255,200,0) · UICorner 0.13 ·
UIGradient Rot -90 [0 (255,170,0), 0.42 (208,191,0), 0.44 putih, 1 putih] ·
Stroke Outer (29,29,29) 0.054 + Inner (226,143,0) 0.04 + Inner putih 0.08 T0.45 (Z0) ·
`StudTexture` ImageLabel rbxassetid://104602770604106, ScaleType Tile, TileSize (0.12,0,1,0), IT 0.5.
- Judul: TextLabel Pos (0.333,0.5) Size (0.375,0.722) putih, stroke Contextual (29,29,29) 0.07,
  + `WhiteOutline` = salinan teks yang sama di belakang (Z0, TextTransparency 1) dengan stroke
  Contextual PUTIH 0.11 -> halo putih di luar garis hitam.
- Ikon: Pos (0.075,0.5) Size (0.138,0.947) + ARC 0.95, Z5 (gambar; emoji boleh sementara).
- Tombol X: Pos (0.93,0.5) Size (0.75,0.75) + ARC 1 · BG putih + UIGradient Rot 90
  [0 (255,57,209), 0.61 (255,43,47), 0.67 (255,0,4), 1 (255,25,29)] · UICorner 0.1 ·
  Stroke Outer (29,29,29) 0.054 + Inner (191,191,191) 0.045 T0.44 · StudTexture IC hitam IT 0.15 +
  StudTexture rbxassetid://71210323305203 IT 0.85 · label "X" stroke 0.054.

**Tab** - wadah Pos (0.5,0.2) Size (0.945,0.069), UIListLayout Horizontal Padding 0.05 Center.
Tiap tab Size (0.3,1) · UICorner 0.1 · Stroke Outer (29,29,29) 0.09 + Inner putih 0.06 T0.5 ·
StudTexture IT0 · label stroke 0.065.
Tanpa `SelectedStroke`: tab aktif BackgroundTransparency 0, tab lain 0.35 (§2b).

| Tema | BG tab | Gradasi bawah tab (0 / 0.42) | Kartu BG @0.2 | Garis kartu | Garis dalam |
|---|---|---|---|---|---|
| Kuning | 255,200,0 | 255,170,0 / 208,191,0 | 104,52,0 | 255,200,0 | 221,158,0 |
| Biru | 0,179,255 | 0,141,207 / 0,185,188 | 0,74,124 | 51,173,255 | 24,162,221 |
| Merah/pink | 255,42,99 | 193,42,123 / 202,49,52 | 122,15,28 | 255,45,85 | 221,29,71 |

**Daftar** - `Items` CanvasGroup Pos (0.5,0.631) Size (0.999,0.733) Clips · garis abu `Gray(ignore)`
(118,119,125) Pos (0.5,0.0015) Size (1,0.01) · satu ScrollingFrame per tab, Size (1,1), bar 6,
UIListLayout Vertical Center Top, spacer `Ignore` LayoutOrder -999.
- Kartu Scale relatif KANVAS, jadi `AutomaticCanvasSize` tidak bisa dipakai (pengecualian sah).
  Rumus untuk n kartu: `k = max(1.2, n*0.482 + 0.08)` -> `CanvasSize = (0,0,k,0)`,
  kartu `Size = (0.955,0, 0.442/k,0)`, `Padding = 0.04/k`. Hasil: tinggi kartu & jarak sama di
  semua tab, tanpa ruang kosong.
- CanvasGroup render ke tekstur -> ukur FPS HP kalau banyak panel memakainya.

**Kartu** - BG tema @0.2 + UIGradient Rot -90 [0 (186,186,186), 1 putih] · UICorner 0.05 ·
Stroke Inner garis-kartu 0.025 + Outer (29,29,29) 0.02 · StudTexture IT0.75 (UIGradient Rot 39
Transparency [0 0, .29 .77, .52 .17, .79 .52, 1 0]) · StudTexture rbxassetid://83121223297484 Crop
IT0.97 · `InnerStroke` Frame (0.954,0.859) stroke Outer garis-dalam
0.075 T0.64.
- `Item` (kotak ikon) Pos (0.175,0.5) Size (0.7,0.7) ARC 1, UICorner 0.05, stroke tema Inner 0.025 +
  Outer hitam 0.02; `InnerStroke` 0.875 stroke tema 0.075 T0.64; `Icon` 0.8-0.95;
  `UnderIconRay` rbxassetid://119816198925779 Size 1.23 IT0.7 Z0;
  `UnderIconPattern` rbxassetid://71210323305203 Size 0.95 IT0.86 Z0.
- `ItemName` Pos (0.515,0.21) Size (0.392,0.174) rata kiri (242,242,242) stroke 0.1.
- `Stock` (baris info) Pos (0.485,0.37) Size (0.331,0.135) (207,207,207) stroke 0.1.
- `Price` Pos (0.497,0.533) Size (0.354,0.205) putih + UIGradient Rot 90 [(44,255,58) -> (208,255,0)].
- `Buy` Pos (0.444,0.752) Size (0.242,0.191): hijau BG (123,255,0) gradasi Rot -90
  [0 (36,195,0), .17 (43,161,0), .33 putih], stroke Outer hitam 0.08 + Inner (195,255,0) 0.04.
  Abu (habis/Owned/Locked): BG (110,110,110) tanpa gradasi, Inner (116,116,116), teks (171,171,171).
- `RobuxBuy` Pos (0.635,0.752) Size (0.106,0.191) BG (255,26,244) gradasi [0 (166,0,195),
  .17 (94,0,131), .33 putih]. Hapus kalau item tidak dijual Robux.
- Tag (`Rarity`) Pos (0.8385,0.215) Size (0.25,0.2) + ARC 4.38, BG warna tag, gradasi fade kiri
  Transparency [0 1, .047 1, .18 0, 1 0]. (Lebar 0.25, bukan 0.209 ContohUI - supaya >= 12 px di HP.)

## 4. Ukuran panel: mode "Gabungan" (keputusan Bee 2026-11-04)

- PC / layar besar: PERSIS ContohUI (lebar 45%, tinggi 75% ruang di bawah topbar, bentuk 1.015).
- HP / layar pendek: kalau tinggi versi ContohUI < `TinggiMinimal` (360), panel dibesarkan
  sampai 90% tinggi layar penuh dengan BENTUK SAMA (tidak melebar -> kartu tidak renggang, zona
  analog kiri-bawah & tombol lompat kanan-bawah tetap bebas).
- ScreenGui `IgnoreGuiInset = true`, `ScreenInsets = DeviceSafeInsets`. Panel TANPA
  UIAspectRatioConstraint (script yang mengatur). Attribute di panel: `Aspek` 1.015,
  `PecahanLebar` 0.45, `PecahanTinggi` 0.75, `TinggiMinimal` 360, `MarginHP` 0.9,
  `MarginLebarHP` 0.94.
- Penggerak (LocalScript `UkuranPanel` di dalam ScreenGui):

```lua
local GuiService = game:GetService("GuiService")
local gui = script.Parent
local panel = gui:WaitForChild("AuraStore") -- ganti nama panel

local function num(nama, cadangan)
	local v = tonumber(panel:GetAttribute(nama))
	return v or cadangan
end

local function sync()
	local vp = gui.AbsoluteSize
	if vp.X <= 0 or vp.Y <= 0 then return end
	local inset = GuiService:GetGuiInset().Y
	local aspek = num("Aspek", 1.015)
	local ruangY = vp.Y - inset
	local h = math.min(num("PecahanTinggi", 0.75) * ruangY, num("PecahanLebar", 0.45) * vp.X / aspek)
	local tengahY = inset + ruangY / 2
	if h < num("TinggiMinimal", 360) then
		h = math.min(num("TinggiMinimal", 360), num("MarginHP", 0.9) * vp.Y, num("MarginLebarHP", 0.94) * vp.X / aspek)
		tengahY = vp.Y / 2
	end
	h = math.floor(h)
	panel.AnchorPoint = Vector2.new(0.5, 0.5)
	panel.Size = UDim2.fromOffset(math.floor(h * aspek), h)
	panel.Position = UDim2.new(0.5, 0, 0, math.floor(tengahY))
end

gui:GetPropertyChangedSignal("AbsoluteSize"):Connect(sync)
panel.AttributeChanged:Connect(sync)
sync()
```

- Terukur: PC 1920x1080 -> 785x774 (sama ContohUI). HP 640x360 -> 328x324 (x 156-484).
  Tablet 1024x768 -> 460x453.
- Teks HP 640x360 (SSP Heavy): judul 26,4 · tab 20 · nama 17,9 · info 13,6 · harga 21,4 ·
  Buy 17,9 · tag 13,6 px. (Versi ContohUI murni: info 9,3 / tag 7,9 px - terlalu kecil.)
- Opsi lain yang sudah dipratinjau & TIDAK dipilih: "Standar Inventory" 1000x620 (PC melebar,
  kartu renggang, di HP menutupi analog & tombol lompat).
- Modal / ExclusivePanels / HUD_KEEP berisi TouchGui tetap ikut §3B responsive saat panel
  disambungkan ke sistem.

## 5. Membuat panel Gaya D baru

1. Di **Edit mode**, clone `ServerStorage.ReferensiUI.AuraStoreContohGui` ke StarterGui (sudah Gaya D + UkuranPanel + SSP
   Heavy) - atau `ContohUI.ItemShop` lalu terapkan §0, §3 tag, §4. Bungkus dengan
   `ChangeHistoryService` supaya satu Undo. Struktur dibuat di Explorer, bukan runtime (§2 responsive).
2. Ganti judul (label + WhiteOutline), ikon, nama tab, isi kartu, warna tema (tabel §3).
3. Ganti warna lewat fungsi dengan TOLERANSI - perbandingan `Color3 == Color3.fromRGB(...)`
   GAGAL karena pembulatan float (kejadian 2026-11-04: kartu biru tetap kuning):

```lua
local function near(c, r, g, b)
	return math.abs(c.R*255-r) < 1.5 and math.abs(c.G*255-g) < 1.5 and math.abs(c.B*255-b) < 1.5
end
```

4. Daftar dinamis: satu kartu template `Visible=false` per ScrollingFrame, script clone + isi,
   kanvas pakai rumus §3. Pisahkan build/update (§4C responsive).
5. Panel baru `Visible = false` di Edit. Setelah semua uji, CEK LAGI di Edit bahwa panel
   masih `Visible=false` (kejadian 2026-11-04: AuraStore ditemukan Visible=true di Edit).

## 6. Verifikasi (wajib)

1. Screenshot di Play untuk SETIAP tab (sembunyikan gui lain sementara di client saja).
2. Pratinjau HP tanpa ganti device: di Play buat ScreenGui sementara berisi "layar palsu"
   Frame 640x360 (UIScale 1.4 supaya terbaca di screenshot), gambar perkiraan tombol topbar
   kiri-atas, stik (110 px, kiri-bawah) dan tombol lompat (70 px, kanan-bawah), lalu clone panel ke
   dalamnya dengan ukuran hasil rumus §4. Bandingkan berdampingan bila ada pilihan.
3. Ukur `TextBounds.Y` teks penting (bagi UIScale pratinjau) - semua >= 12 px di 640x360.
   Hitung TextFits=false = 0.
4. Panel tidak menimpa zona stik & tombol lompat di 640x360.
5. Console tanpa error. Laporan memuat tabel angka + baris `Cek HP:`.

## 7. Status

- Referensi: `ServerStorage.ReferensiUI.ContohUI` (ItemShop: TURRETS/CORES/OTHER) - JANGAN diubah. Keduanya dipindah dari StarterGui 2026-11-10 (audit): jangan dikembalikan ke StarterGui, karena ikut terkirim ke semua pemain.
- Contoh jadi: `ServerStorage.ReferensiUI.AuraStoreContohGui.AuraStore` (BASIC T1-4 kuning, RARE T5-8 biru,
  MYTHIC T9-11 merah; data SpeedConfig.Aura + nama AuraClient; ikon emoji sementara), mode
  Gabungan, SSP Heavy. Belum disambungkan ke sistem Aura. Doc project:
  `claude/contohui-studi-aura-store-contoh-2026-11-04.md`, `claude/font-ssp-heavy-aura-gabungan-2026-11-04.md`.