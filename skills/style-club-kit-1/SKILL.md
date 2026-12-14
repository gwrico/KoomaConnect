---
name: "style-club-kit-1"
description: "Gaya UI Roblox \"Style Club Kit 1\" (graphite + cyan, patokan panel Music CLUB RADIO). Pakai HANYA saat Bee menyebut Style Club Kit 1 untuk membuat/mengubah UI."
---

# Style Club Kit 1 (gaya UI milik Bee)

Patokan: `StarterGui.MusicGui` di RUANG GELAP (placeId 83001846871422), dibuat 2026-11-16 dari gambar referensi Bee.
Ciri khas: panel graphite gelap, garis tipis abu kebiruan, aksen cyan yang HEMAT (sudut panel, tab aktif, progress, badge),
font Montserrat, dan dua kolom yang tetap dua kolom di PC maupun HP.

## 0. Kapan dipakai
- HANYA kalau Bee menyebut "Style Club Kit 1" / "Club Kit 1" (keputusan Bee 2026-11-16). Bukan default.
- Aturan umum dari skill `roblox-ui-responsive` TETAP berlaku: UI dibangun di Explorer (bukan Instance.new saat runtime,
  kecuali clone template daftar), Pola B, ukur 5 layar, cek HP, performa daftar, teks pemain bahasa Inggris.
- Yang DIGANTIKAN skill ini (hanya untuk UI bergaya Club Kit 1): font (Montserrat, bukan Comic Neue / SourceSansPro),
  palet (bukan navy/kayu/tema abu), gaya tombol (bukan gradasi+kilau).
- Satu panel/area tidak boleh mencampur Club Kit 1 dengan gaya lain.
- Di proyek yang punya watcher pewarna global (RUANG GELAP: `SPS.BDevTemaAbu`), ScreenGui Club Kit 1 diberi
  Attribute `TemaSendiri = true` dan watcher-nya melewati gui itu.

## 1. Palet
| Kunci | Hex | Dipakai untuk |
|---|---|---|
| Panel | #10161C | latar panel utama |
| Surface | #151F27 | kotak input/pencarian, toast |
| Row | #121A21 | baris daftar |
| RowHover | #18242D | hover baris (PC) |
| RowSelected | #1C5560 | baris terpilih (fill cyan gelap) |
| Cyan | #53E6F4 | AKSEN saja |
| Text | #F5F7FA | teks utama, ikon |
| TextDim | #A6BACB | teks sekunder, tab tidak aktif, placeholder |
| Border | #536976 | garis panel & kotak input |
| BorderSoft | #26343E | garis pemisah, garis baris |
| Track | #3A4752 | track slider/progress, badge angka |
| OnCyan | #08262B | teks di atas cyan (badge LIVE) |
| Art | #0B1116 | latar gambar/thumbnail |
| Error | #FF7A7A | garis toast gagal |

Aturan cyan: hanya untuk garis bawah tab aktif, isi progress/slider, badge LIVE, aksen sudut, ikon judul,
garis baris terpilih, dan garis toast berhasil. JANGAN untuk latar besar, border tebal neon, atau semua tombol.
Tanpa glow berlebihan; tanpa animasi ramai.

## 2. Tipografi
Font: `Font.new("rbxasset://fonts/families/Montserrat.json", weight)` lewat `.FontFace` (jangan `.Font = Enum`).

| Peran | Ukuran desain | Weight | Warna |
|---|---|---|---|
| Judul panel ("MUSIC") | 36 | ExtraBold | Text |
| Subjudul header ("CLUB RADIO") | 20 | SemiBold | TextDim |
| Judul isi utama (judul lagu) | 34 → mengecil sampai 18 | Bold | Text |
| Tab | 23 | Bold | aktif Text, lain TextDim |
| Judul baris | 24 | Bold | Text |
| Sub baris / info / placeholder / angka | 20 | Medium/SemiBold | TextDim atau Text |
| Label kecil ("NOW PLAYING") | 20 | SemiBold | TextDim |
| Badge ("LIVE", angka) | 20 | ExtraBold/Bold | OnCyan / Text |

- TIDAK ada teks di bawah 20 desain (lebar desain 1040 → 12 px di 640×360 dengan skala 0,6; 13,8 px di 740×360).
- TextScaled TIDAK dipakai menyeluruh. TextSize tetap + `UITextSizeConstraint` (MaxTextSize = TextSize).
- Teks panjang: `TextTruncate = AtEnd`.
- Judul utama yang panjang MENGECIL SENDIRI (pilihan Bee): ukur dengan `TextService:GetTextBoundsAsync`
  di satuan desain, turunkan dari 34 sampai muat, paling kecil 18, baru dipotong "...". Lihat §7.

## 3. Komponen baku (satuan desain, panel lebar 1040)

### 3.1 Panel
- Frame `MainPanel`, AnchorPoint (0.5,0.5), Position (0.5,0.5), Size offset (1040, tinggi adaptif 380–520).
- `BackgroundColor3 = Panel`, BackgroundTransparency 0, `UICorner` 20, `UIStroke` Border 1,5 tr 0,15.
- `UIGradient` Rotation 90, putih → RGB(205,210,214) (gelap halus ke bawah = kedalaman).
- `UIScale` bernama `BDevSkala` (digerakkan script, §5). Visible=false di Edit.
- Aksen sudut: Frame `AccentTL` (34×34, ClipsDescendants, posisi (-2,-2)) berisi Frame `Ring` 70×70 di (4,4) dengan
  `UICorner` 22 + `UIStroke` Cyan 3. `AccentBR` sama, AnchorPoint (1,1) di (1,2,1,2), Ring di (-40,-40).

### 3.2 Header (tinggi 62, ringkas 52)
Semua anak Y = Scale 0.5 (ikut tinggi header).
- `EqIcon` ImageLabel 38×38 di x 38, ImageColor3 Cyan.
- `Title` x 90, 132×44, TextSize 36 ExtraBold.
- `Divider` Frame 2×26 di x 232, warna Border.
- `Subtitle` x 252, 200×28, TextSize 20 SemiBold TextDim, HURUF BESAR.
- `CloseButton` ImageButton transparan 64×64, AnchorPoint (1,0) di (1,-8,0,0); anak `Icon` 28×28 di tengah
  tinggi header (script: Y = tinggiHeader/2). Area sentuh tetap 64, tidak keluar panel.
- `Line` Frame 1 px BorderSoft di bawah header, inset 2 kiri-kanan.

### 3.3 Body dua kolom
- Kolom kiri 333 lebar (±32%), kolom kanan mulai x 361, lebar (1,-389).
- `ColumnDivider` Frame 1 px BorderSoft di x 333, (0,18) tinggi (1,-26).
- Susunan dua kolom DIPERTAHANKAN di HP (jangan jadi atas-bawah).

### 3.4 Kartu gambar besar (artwork)
- ImageLabel persegi, latar Art, `UICorner` 10, `UIStroke` BorderSoft 1,5, ScaleType Crop.
- Ukuran adaptif: `clamp(tinggiBody - atas - jarak - tinggiInfo - bawah, 92, 196)`.
- Tombol kecil di pojok (mis. favorit): ImageButton transparan 56×56 (area sentuh), anak `Bg` lingkaran Panel tr 0,25
  berukuran `clamp(art*0.19, 26, 36)`, ikon putih ±56% Bg.

### 3.5 Blok info (di bawah artwork, x 44, lebar 262–278)
Label kecil (20) → judul (34 Bold) → sub (22 Medium TextDim) → badge LIVE (76×28, Cyan, UICorner 13, teks OnCyan 20)
→ progress (tinggi 6, track Track, isi Cyan, UICorner 3) → waktu (20 SemiBold, "01:24 / 03:42").
Mode ringkas: label kecil disembunyikan, semua naik 22.

### 3.6 Tab
- Frame `Tabs` tinggi 48, `UIListLayout` horizontal Padding 18, VerticalAlignment Center.
- Tiap tab TextButton transparan, Text "", tinggi 64 (area sentuh, = 44 px di skala HP 0,69), anak `Label` 23 Bold.
- Tab dengan angka: Label kiri + `Badge` 32×26 (Track, UICorner 5, angka 20 Bold), badge selalu tampil (angka 0 boleh).
- `Underline` Frame Cyan tinggi 4, UICorner 2, di bawah tab aktif; posisi & lebar di-tween 0,18 s (Quad).
  Untuk tab ber-badge, garis hanya selebar tulisan.
- `TabLine` Frame 1 px BorderSoft di y 52.

### 3.7 Kotak pencarian
Frame Surface tinggi 42 (ringkas 38), UICorner 9, UIStroke Border 1,2 tr 0,25; ikon search 22×22 di x 18;
TextBox x 52 lebar (1,-64), TextSize 20 Medium, PlaceholderText "Search ..." warna TextDim, ClearTextOnFocus=false.
Filter di-debounce 0,12 s, hanya mengubah Visible baris.

### 3.8 Daftar + baris (template)
- ScrollingFrame transparan, AutomaticCanvasSize Y, ScrollBarThickness 4 warna Border tr 0,2,
  VerticalScrollBarInset ScrollBar, `UIListLayout` Padding 8 (OFFSET), VerticalAlignment Top, `UIPadding` 2 di 4 sisi
  (garis baris tidak teriris).
- Template `Templates.SongRow` (TextButton, Visible=false, AutoButtonColor=false, Text ""): tinggi 64,
  latar Row, UICorner 8, UIStroke BorderSoft 1.
  - `Thumb` 82×50 di x 10 (tengah vertikal), UICorner 5, latar Art, Crop.
  - `Title` x 108 y 6, (1,-200)×30, 24 Bold. `Artist` x 108 y 35, (1,-200)×24, 20 Medium TextDim.
  - `AddButton` ImageButton transparan (0,84,1,0) di kanan = area sentuh; anak `Box` 40×40 di (1,-16) latar Panel,
    UICorner 7, UIStroke TextDim 1,5; ikon ＋ 22×22 putih.
- Status baris (tween 0,15 s): normal Row + garis BorderSoft; hover RowHover; terpilih RowSelected + garis Cyan tr 0,25.
- Klik ＋: Box mengecil 34 lalu kembali 40 (EasingStyle Back), lalu aksi + toast.

### 3.9 Footer (tinggi 58, ringkas 50)
- `Line` 1 px BorderSoft di atas.
- `VolumeControl` di x 18: `MuteButton` ImageButton 66×60 AnchorPoint (0,1) di dasar footer (area sentuh), ikon speaker
  32×32 di tengah tinggi footer; `Slider` TextButton transparan x 70 lebar 238 tinggi penuh footer, anak `Track` tinggi 9
  (Track, UICorner 5) berisi `Fill` Cyan; `Percent` 20 SemiBold di x 326.
- Info kanan (mis. "3 songs in queue") 20 Medium TextDim, rata kanan, 40 dari tepi kanan.

### 3.10 Toast
Frame Surface 440×46, AnchorPoint (0.5,1) di atas footer (1, -(tinggiFooter+12)), UICorner 10, UIStroke Cyan 1,5
(gagal: Error), teks 20 SemiBold tengah. Muncul pudar 0,15 s, hilang sesudah 2,2 s (pudar 0,2 s), token supaya tidak
bertabrakan. Pesan pendek bahasa Inggris ("Added to queue", "Couldn't add song").

### 3.11 Ikon
Satu set garis putih tebal sama (10 px di 128), ujung bulat, diwarnai lewat ImageColor3. JANGAN emoji.

## 4. Asset ID siap pakai (milik grup RUANG GELAP 212642464, Bee: aman dipakai di game komunitas yang sama)
| Kunci | ID |
|---|---|
| Artwork (cincin orbital cyan) | rbxassetid://91088959651671 |
| Equalizer | rbxassetid://111868348011449 |
| Search | rbxassetid://75250776073566 |
| Plus | rbxassetid://124113738241250 |
| Close | rbxassetid://70751024447406 |
| Speaker | rbxassetid://130976231851690 |
| HeartOn | rbxassetid://93246930657273 |
| HeartOff | rbxassetid://87698499706498 |
| Thumb1 garis cahaya | rbxassetid://101078367419719 |
| Thumb2 puncak | rbxassetid://139560609787866 |
| Thumb3 gelombang | rbxassetid://85034950501551 |
| Thumb4 awan | rbxassetid://134473631517485 |

File asli: `C:\Users\WIN 11\Claude\MusicPanelAset`. Ikon/gambar baru: buat dengan gaya yang sama (PIL di workspace,
kanvas 4× lalu downscale, tebal garis 40 px di 512), simpan ke folder itu (device_commit_files), lalu upload:
`open_cloud_invoke` POST `/assets/v1/assets`, body `{"request":{"assetType":"Image","displayName":...,
"creationContext":{"creator":{"groupId":"<grup game>"}}}}`, files `[{name:"fileContent", path:<path lokal>}]`,
scopes asset:read+write, lalu poll `/assets/v1/operations/<id>` sampai done. Folder harus sudah di-approve di Studio
Assistant Settings → MCP Permissions (`C:\Users\WIN 11\Claude` sudah). `upload_image` TIDAK bisa (hanya URL http).
Cek grup pemilik game dulu: `game.CreatorType` / `game.CreatorId` di Edit.

## 5. Ukuran & responsif: Pola B dengan TINGGI ADAPTIF
Lebar desain tetap, skala dari LEBAR layar, tinggi desain menyesuaikan tinggi layar. Jadi di layar pendek teks
TIDAK ikut mengecil — yang berkurang jumlah baris terlihat (daftar di-scroll).

```lua
local function ruangLayar()
	local a = gui.AbsoluteSize -- BUKAN Camera.ViewportSize (inset CoreUI)
	if a.X > 0 and a.Y > 0 then return a end
	local cam = workspace.CurrentCamera
	return cam and cam.ViewportSize or Vector2.new(1920, 1080)
end
local function layout()
	local vp = ruangLayar()
	local dw, maxH, minH = 1040, 520, 380        -- Attribute DesainLebar/DesainTinggiMaks/DesainTinggiMin
	local mw, mh, smax = 0.97, 0.92, 1           -- Attribute MarginLebar/MarginTinggi/SkalaMaks
	local sW = math.min(vp.X * mw / dw, smax)
	local dh = math.clamp(math.floor(vp.Y * mh / sW), minH, maxH)
	local s = math.min(sW, vp.Y * mh / dh)
	panel.Size = UDim2.fromOffset(dw, dh)
	skala.Scale = math.max(s, 0.2) * animScale
	-- mode ringkas: kalau body < kebutuhan kolom kiri + 130 -> header 52, footer 50, pencarian 38,
	-- label kecil disembunyikan, artwork mengecil (min 92)
end
gui:GetPropertyChangedSignal("AbsoluteSize"):Connect(layout)
panel.AttributeChanged:Connect(layout)
```

Angka simpan sebagai Attribute di panel. Di RUANG GELAP panel juga diberi `PanelUtama = true` (modal + eksklusif lewat
`BDevPanelUtamaClient`) dan `SkalaSendiri = true` (driver itu tidak menyentuh ukurannya).

Hasil ukur patokan (ruang ScreenGui):
| Layar | Skala | Baris terlihat | Teks min | Tombol ＋ |
|---|---|---|---|---|
| 1920×1080 (1920×1022) | 1,0 | 3,8 | 20 px | 84×64 |
| 1366×768 | 1,0 | 3,8 | 20 px | 84×64 |
| 960×540 (960×482) | 0,90 | 3,5 | 17,9 px | 75×57 |
| 844×390 berponi (750×311) | 0,70 | 2,7 | 14 px | 59×45 |
| 740×360 (740×302) | 0,69 | 2,6 | 13,8 px | 58×44 |

Area sentuh ≥ 44 px di HP: tombol ikon 64 desain, tab 64, ＋ 84×64 (visual boleh lebih kecil).
Panel tidak boleh memotong teks/garis; aksen sudut memang sedikit menonjol (disengaja).

## 6. Pola theme module (WAJIB)
Satu ModuleScript `<Nama>Theme` berisi `Colors`, `Font`, `Images`, `Layout`, `Text`, (opsional `ServerMessages` untuk
menerjemahkan pesan server Indonesia → Inggris). Elemen Explorer ditandai Attribute; script menerapkan sekali saat start:

```lua
local function applyTheme(root)
	local function one(o)
		local w = o:GetAttribute("Warna")       if w and C[w] and o:IsA("GuiObject") then o.BackgroundColor3 = C[w] end
		local wt = o:GetAttribute("WarnaTeks")  if wt and C[wt] and (o:IsA("TextLabel") or o:IsA("TextButton") or o:IsA("TextBox")) then o.TextColor3 = C[wt] end
		local wg = o:GetAttribute("WarnaGambar") if wg and C[wg] and (o:IsA("ImageLabel") or o:IsA("ImageButton")) then o.ImageColor3 = C[wg] end
		local ws = o:GetAttribute("WarnaGaris") if ws and C[ws] and o:IsA("UIStroke") then o.Color = C[ws] end
		local g = o:GetAttribute("Gambar")     if g and (o:IsA("ImageLabel") or o:IsA("ImageButton")) then o.Image = imageOf(g) end
	end
	one(root)
	for _, d in ipairs(root:GetDescendants()) do one(d) end
end
```

Saat membangun di Explorer, isi juga nilai warnanya langsung (supaya rapi di Edit mode) DAN pasang Attribute-nya.
Nama instance jelas: `MainPanel`, `Header`, `Body`, `<Kolom>`, `Tabs`, `SearchBox`, `<Nama>List`, `Footer`, `Toast`,
`Templates.<Nama>Row`.

## 7. Interaksi & animasi
- Buka: `layout()`, skala animasi 0,94 → 1 (0,18 s Back Out), Visible=true. Tutup: 1 → 0,94 (0,14 s Quad In) lalu
  Visible=false. Animasi lewat NumberValue yang dikalikan ke skala dasar (jangan menimpa hasil layout).
- Buka/tutup lewat Attribute ScreenGui (mis. `Terbuka`) supaya topbar & script lain tidak race. Kalau panel ditutup
  pihak lain (Visible=false dari luar), sinkronkan status + deselect ikon topbar-nya.
- Update per frame (progress) hanya terhubung saat panel terbuka; diputus saat tutup.
- Daftar: `build` hanya saat isi berubah (signature id+judul+thumb), dibuat bertahap 25 baris/frame dengan token pembatal;
  ganti tab / cari hanya mengubah Visible; klik pilih hanya mewarnai ulang 2 baris.
- Slider: drag hanya ikut input yang memulai (Touch: `input == dragInput`), supaya jempol di analog tidak menggeser.
- Debounce aksi server per item (0,4 s), hasil → toast.
- Judul mengecil sendiri:

```lua
local function boundsX(text, size)
	local p = Instance.new("GetTextBoundsParams")
	p.Text, p.Font, p.Size, p.Width = text, label.FontFace, size, math.huge
	local ok, b = pcall(TextService.GetTextBoundsAsync, TextService, p)
	return ok and b.X or nil
end
-- lebar = label.Size.X.Offset (satuan desain). Mulai 34; kalau lebih lebar:
-- size = clamp(floor(34 * lebar / w), 18, 34), lalu turunkan 1-1 sampai muat. Hitung ulang hanya saat teks berganti.
```

## 8. Checklist sebelum bilang selesai
1. Struktur di Explorer, template Visible=false, nama jelas, theme module + Attribute terpasang.
2. Font Montserrat lewat FontFace; tidak ada teks < 20 desain; semua teks punya UITextSizeConstraint.
3. Cyan hanya aksen (§1). Tidak ada dekorasi/neon tambahan di luar komponen §3.
4. Ukur di 1920×1080, 1366×768, 960×540, 844×390, 740×360 (pakai ruang ScreenGui): skala, baris terlihat,
   teks terkecil (px), area sentuh, 0 elemen keluar panel. Laporkan tabelnya.
5. Screenshot PC + simulasi HP, bandingkan dengan patokan (siluet, rasio kolom, header, tab, tinggi baris, footer).
6. Uji klik sungguhan (`user_mouse_input` instance_path): buka/tutup, tab, cari, aksi utama, toast.
7. Frame terberat saat buka & klik diukur (RenderStepped maxDt); console bersih.
8. Laporan memuat baris `Cek HP:` (TouchGui, ModalEnabled, zona analog/lompat, langkah tes HP sungguhan).