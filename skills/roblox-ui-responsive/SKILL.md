---
name: "roblox-ui-responsive"
description: "Aturan wajib Bee untuk UI Roblox yang fully responsive (tiga pilihan gaya UI: Gaya 1 gradasi/navy, Gaya 2 Pet kayu ber-stud, Gaya C kayu referensi bertekstur + plakat miring; teks UI bahasa Inggris, font Comic Neue Angular, notifikasi satu frame gaya Grow a Garden) DAN gaya part baku Plot1 (Plastic+Studs, aksen Sandstone, garis Slate, palet navy). DAN cek wajib versi HP (analog/tombol lompat/TouchGui) di setiap perubahan, DAN performa panel daftar (tanpa frame drop saat klik/pilih, ViewportFrame tidak dibangun ulang). Pakai saat membuat/mengedit UI, tombol, Part, Model, bangunan, map, atau fitur/script client apa pun di Roblox Studio."
---

# Aturan UI Responsive Roblox (milik Bee)

Aturan ini bersifat **wajib**. Kalau permintaan Bee bertentangan dengan aturan di bawah,
tanyakan dulu sebelum melanggarnya.

> ⚠️ **Setiap perubahan apa pun — UI, fitur, atau script — WAJIB dicek versi HP-nya (§4B):**
> analog masih bisa ditekan & digerakkan, tombol lompat masih ada, saat fitur aktif dan
> sesudahnya. Laporan selesai selalu memuat baris `Cek HP:`.

> ⚡ **Daftar/panel tidak boleh bikin frame drop (§4C):** klik pilih / toggle / timer HANYA
> mengubah elemen yang berubah — jangan menghapus & membuat ulang seluruh daftar, apalagi yang
> berisi ViewportFrame. Ikon model diisi bertahap. Ukur frame terberat sebelum bilang selesai.

> 🎨 **Tiga pilihan gaya UI:** **Gaya 1** (default) = tombol gradasi + kilap (§3C) dengan panel
> navy berukiran. **Gaya 2** = "Gaya Pet" — papan kayu ber-stud, tombol warna polos, sudut 3 px
> (§3E). **Gaya C** = "Style C" kayu referensi — bingkai kayu bertekstur, plakat judul miring,
> garis krem, kartu & ikon tanpa latar, tombol polos bergaris hitam (§3F). Pilih SATU per
> area/panel — jangan dicampur. Aturan memilihnya ada di §3E.1 dan §3F.1.

## 1. Lokasi dan struktur UI

- Seluruh UI **harus** dibuat di `StarterGui > ScreenGui`.
- **Jangan** membuat UI utama di luar `ScreenGui` (bukan di `PlayerGui` langsung,
  bukan di `Workspace`, bukan sebagai `SurfaceGui`/`BillboardGui` kecuali Bee meminta eksplisit).
- Satu `ScreenGui` dijadikan **root UI**. Semua `Frame`, `TextButton`, `ImageButton`,
  `TextLabel`, `ImageLabel`, dan elemen detail lainnya adalah child (langsung atau turunan)
  dari `ScreenGui` tersebut.
- Hierarchy harus **rapi dan terorganisir**: kelompokkan per panel/fitur, beri nama yang
  deskriptif, jangan menumpuk elemen acak di root.

## 1B. Bahasa teks UI: SELALU bahasa Inggris (keputusan Bee 2026-09-17)

Semua teks yang **dilihat pemain** ditulis dalam **bahasa Inggris** — Bee tidak perlu
memintanya lagi. Ini mencakup:

- `Text` / `PlaceholderText` di `TextLabel`, `TextButton`, `TextBox` (termasuk `Label` tombol 3C),
- teks di `BillboardGui` / `SurfaceGui` (papan nama, label pad),
- teks yang disusun script (`string.format`, `..`), notifikasi yang dikirim server lewat
  RemoteEvent, teks `player:Kick(...)`, dan `ProximityPrompt.ActionText` / `ObjectText`.

Yang TIDAK termasuk: percakapan dengan Bee (tetap bahasa Indonesia, §8), komentar kode
(boleh bahasa Indonesia), dan nama Attribute baku di skill ini (`DesainLebar`,
`CadanganBawah`, dst.) yang memang sudah dipakai lintas proyek.

**Kejadian:** `SpinTopTowerGui` (Gangsing Fight, 2026-09-16) dibuat dengan teks Indonesia
(`KELUAR`, `MENANG!`, `KALAH`, `Kamu:`, notifikasi server) lalu harus diterjemahkan ulang
seluruhnya — di GUI, di LocalScript, DAN di server script.

**Aturan:**

- Tulis bahasa Inggris dari awal, jangan terjemahkan belakangan.
- Terjemahan mengubah panjang teks → **ukur ulang** ukuran teks terkecil (4.6). Pilih kalimat
  pendek. Contoh terukur: notifikasi 51 karakter (`Enter the tower through the BATTLE TOWER
  pad first.`) jatuh ke 12,1 px di 640×360 → dipendekkan jadi `Use the BATTLE TOWER pad to enter.`
- Sebelum bilang selesai, **pindai**: semua `TextLabel`/`TextButton` di ScreenGui dan
  BillboardGui terkait, plus string literal (di luar komentar) di script client & server,
  untuk kata Indonesia (`Kamu`, `Lantai`, `KELUAR`, `MENANG`, `KALAH`, `Tunggu`, `belum`, …).
  Catatan: `script_grep` memakai pola Luau yang **tidak mendukung `|`** — cari satu kata per
  panggilan, atau pindai lewat `execute_luau` membaca `.Source`.

## 1D. Font baku: Comic Neue Angular Bold (keputusan Bee 2026-10-22)

Semua teks di game memakai **Comic Neue Angular, Bold** — sama seperti Grow a Garden.
Menggantikan FredokaOne. Bee tidak perlu memintanya lagi.

```lua
label.FontFace = Font.new("rbxasset://fonts/families/ComicNeueAngular.json", Enum.FontWeight.Bold)
```

- Berlaku untuk `TextLabel`/`TextButton`/`TextBox` di ScreenGui, BillboardGui, SurfaceGui,
  template, DAN teks yang dibuat script saat runtime.
- **Jangan** `.Font = Enum.Font.X` — itu memaksa weight Regular. Pakai `.FontFace` seperti di atas.
  `Enum.Font.ComicNeueAngular` TIDAK ada.
- Fungsi yang butuh `Enum.Font` (`TextService:GetTextSize`): pakai **`Enum.Font.Cartoon`**
  — family-nya ComicNeueAngular. Terukur: lebar Bold = Regular = Cartoon (579 px untuk teks
  uji di 40), sedikit lebih sempit dari FredokaOne (593).
- Pengecualian font TEMA yang sengaja dipertahankan: **Creepster** (papan Halloween) dan
  **Inconsolata** (efek DevRing). Font tema baru hanya kalau Bee memintanya.
- Steal A Fruit sudah dimigrasi 2026-10-22 (2.944 teks + 23 script, backup script di
  `ServerStorage.Sebelum_FontComicNeue_2026_10_22`).

## 1C. Gaya PART baku — gaya Plot1 (keputusan Bee 2026-09-17)

Bukan cuma UI: **semua Part bangunan/area di game** memakai **gaya Plot1**
(`Workspace.GangsingBases.Plot1` di Gangsing Fight). Bee menyusun gaya ini sendiri lalu
memilih menjadikannya aturan. Berlaku untuk part yang dibuat manual (lewat `multi_edit` /
`execute_luau` di Edit mode), part dari `insert_asset` / `generate_procedural_model`, DAN
part yang dibuat script saat runtime. Bee tidak perlu memintanya lagi.

Part contoh lama `ContohSurfaceDanTexture` sudah dihapus Bee — **tidak dipakai lagi dan
tidak perlu dibawa** ke proyek mana pun. Nilai gayanya ada di tabel di bawah.

### 1C.1 Tiga peran part

| Peran | Dipakai untuk | Material | Surface (6 sisi) | Warna |
|---|---|---|---|---|
| **BODY** | lantai, dinding, tiang, balok gerbang, pad/slot | Plastic | Studs | palet navy di bawah |
| **ACCENT** | strip di atas dinding, trim gerbang, cincin di bawah pad | Sandstone | Smooth | teal gelap (27, 42, 53) |
| **LINE** | garis batas zona / area | Slate | Smooth | hitam (17, 17, 17) |

Palet BODY (navy): **Floor** (58, 64, 86) · **Wall** / tiang / balok (70, 76, 104) ·
**Inner** zona dalam (30, 34, 50) · **Pad** / slot (88, 92, 120).

Contoh bentuk di Plot1:

- BODY: `Floor` 30×1×26, `WallN/S/E/W` tebal 0,6 tinggi 2, `GatePillar` 1,2×9×1,2,
  `GateBeam`, `Slot1..5` (Cylinder), `SpinZone` (Inner, 0,12 tebal).
- ACCENT: `WallNGlow` dll. — strip 0,25 tinggi selebar dindingnya, duduk di atas dinding;
  `GateGlow` di balok gerbang; `Ring` — cincin Cylinder 0,12 tebal sedikit lebih lebar dari pad.
- LINE: `ZoneN/E/S/W` — batang 0,3×0,3 mengelilingi zona.

Aturan pakai:

- **Sumber kebenarannya part di Plot1** (`WallN` untuk BODY, `WallNGlow` untuk ACCENT,
  `ZoneN` untuk LINE). Kalau Bee mengubah Plot1, ikuti Plot1. Angka di tabel hanya cadangan
  kalau Plot1 tidak ada — dan di proyek lain angka tabel itulah yang dipakai langsung.
- Saat **membuat** part baru: pakai peran + warna palet. Saat **menggayakan part lama**:
  cukup material + surface, `Color` tidak disentuh kecuali Bee minta warnanya disamakan.
- Aksen **tidak menyala** (bukan Neon). Jangan menambah Neon di bangunan baru kecuali Bee
  memintanya.
- Studs **hanya tergambar di Plastic**. Sisi lengkung `Cylinder`/`Ball` memang tidak
  menampilkan studs — itu sifat Roblox, bukan bug; jangan dikejar.

### 1C.2 Yang TIDAK boleh diubah jadi BODY

- Material `Sandstone` dan `Slate` — itu aksen & garis milik gaya ini sendiri.
- `Neon` (lampu lama yang belum diganti Bee), `Glass`, `ForceField`.
- Part dengan `Transparency > 0.3` — hitbox, zona, part bantu yang tak terlihat
  (mis. `OwnerSign` pembawa BillboardGui).
- Model gangsing (punya `Core` + `Disk`) dan part efek/visual sejenis. **Pengecualian dari
  pengecualian:** part bernama `Pedestal` tetap digayakan.
- `Baseplate` dan `Terrain`.
- Apa pun yang diberi tag CollectionService **`KeepStyle`** — jalan keluar resmi kalau Bee
  ingin satu part tampil beda.

Kalau ragu sebuah part itu BODY, ACCENT, atau LINE, **tanyakan Bee** — jangan tebak.

### 1C.3 Part yang dibuat SCRIPT wajib lewat modul

Di Gangsing Fight modulnya sudah ada: `ReplicatedStorage.SpinTopCollection.PartStyle`.

```lua
local PartStyle = require(ReplicatedStorage.SpinTopCollection.PartStyle)
PartStyle.Body(part, "Wall")   -- part baru: Plastic+Studs + warna palet (Floor/Wall/Inner/Pad)
PartStyle.Accent(part)         -- part baru: Sandstone+Smooth + teal gelap
PartStyle.Line(part)           -- part baru: Slate+Smooth + hitam
PartStyle.Apply(part)          -- part lama: BODY material+surface saja (lewati 1C.2)
PartStyle.ApplyTree(model)     -- part lama: satu model/folder, balikkan jumlah yang diubah
PartStyle.Color("Floor")       -- Color3 dari palet
```

Panggil **sebelum** part di-Parent. Setiap `Instance.new("Part")` / `Clone()` bangunan di
script baru wajib lewat salah satu fungsi itu. Di proyek lain yang belum punya modulnya,
buat modul serupa — isi minimumnya:

```lua
local CollectionService = game:GetService("CollectionService")
local PartStyle = {}
PartStyle.SKIP_TAG = "KeepStyle"
PartStyle.PALETTE = {
    Floor = Color3.fromRGB(58, 64, 86),  Wall = Color3.fromRGB(70, 76, 104),
    Inner = Color3.fromRGB(30, 34, 50),  Pad = Color3.fromRGB(88, 92, 120),
    Accent = Color3.fromRGB(27, 42, 53), Line = Color3.fromRGB(17, 17, 17),
}
local FACES = {"TopSurface", "BottomSurface", "FrontSurface",
               "BackSurface", "LeftSurface", "RightSurface"}
local KEEP = {[Enum.Material.Neon] = true, [Enum.Material.Glass] = true,
              [Enum.Material.ForceField] = true, [Enum.Material.Sandstone] = true,
              [Enum.Material.Slate] = true}

local function look(p, material, surface)
    p.Material = material
    p.MaterialVariant = ""
    for _, f in FACES do p[f] = surface end
end

function PartStyle.ShouldStyle(p)
    if not p:IsA("BasePart") or p:IsA("Terrain") or p.Name == "Baseplate" then return false end
    if KEEP[p.Material] or p.Transparency > 0.3 then return false end
    if CollectionService:HasTag(p, PartStyle.SKIP_TAG) then return false end
    return true
end

function PartStyle.Apply(p)
    if not PartStyle.ShouldStyle(p) then return false end
    look(p, Enum.Material.Plastic, Enum.SurfaceType.Studs)
    return true
end

function PartStyle.ApplyTree(root)
    local n = 0
    if root:IsA("BasePart") and PartStyle.Apply(root) then n += 1 end
    for _, d in root:GetDescendants() do
        if d:IsA("BasePart") and PartStyle.Apply(d) then n += 1 end
    end
    return n
end

function PartStyle.Body(p, key)
    look(p, Enum.Material.Plastic, Enum.SurfaceType.Studs)
    if key and PartStyle.PALETTE[key] then p.Color = PartStyle.PALETTE[key] end
    return p
end

function PartStyle.Accent(p)
    look(p, Enum.Material.Sandstone, Enum.SurfaceType.Smooth)
    p.Color = PartStyle.PALETTE.Accent
    return p
end

function PartStyle.Line(p)
    look(p, Enum.Material.Slate, Enum.SurfaceType.Smooth)
    p.Color = PartStyle.PALETTE.Line
    return p
end

return PartStyle
```

(Pengecualian model gangsing/`Pedestal` di 1C.2 ditambahkan ke `ShouldStyle` sesuai
struktur proyeknya. Versi Gangsing Fight juga membaca nilai dari part Plot1 kalau ada.)
Karena `StreamingEnabled` bisa menunda part di client, panggil modul ini dari **server**
sebisa mungkin.

### 1C.4 Menerapkan secara massal

- Hanya di **Edit mode** (hentikan Play dulu kalau Bee sedang menguji), dan bungkus dengan
  `ChangeHistoryService:TryBeginRecording(...)` / `FinishRecording(...)` supaya Bee cukup
  **satu kali Undo** untuk membatalkannya.
- **Jangan** menjalankan `ApplyTree` ke Plot1 atau area yang sudah bergaya Plot1 tanpa cek:
  cacah dulu berapa part yang AKAN berubah (harus 0 untuk Plot1).
- Mengganti aksen Neon lama menjadi ACCENT Sandstone, atau menyamakan warna ke palet navy,
  itu perubahan tampilan besar — **tanya Bee dulu** per area.
- Laporkan **jumlah part per area** yang diubah dan yang dilewati (beserta alasannya), lalu
  ambil screenshot untuk memastikan hasilnya.

### 1C.5 Status

- ✅ `GangsingBases.Plot1` — patokan, disusun Bee (2026-09-17).
- ✅ `PartStyle` (Gangsing Fight) diperbarui ke gaya Plot1: Body/Accent/Line + palet;
  Sandstone/Slate tidak ikut diubah jadi Studs. Diuji: 0 part Plot1 yang akan berubah.
- ⬜ SpawnLocation, BattleArea, GangsingBattleTower, GangsingDuelArena, MutationMachine,
  Display, Templates — BODY sudah Plastic+Studs, tapi aksen masih Neon dan warna belum palet
  navy. Bee memilih BELUM diterapkan — samakan hanya kalau Bee minta.

## 2. UI dibuat manual, bukan lewat Script

- **Tidak ada `Frame` atau child-nya yang dibuat menggunakan Script.**
- Jangan pernah menulis kode seperti `Instance.new("Frame")`, `Instance.new("TextButton")`,
  `frame:Clone()` untuk membangun struktur UI, atau membangun UI secara prosedural saat runtime.
- Script hanya boleh menangani **behavior**: event handler, visibility toggle, update teks/nilai,
  animasi/TweenService, logic gameplay. Struktur dan tata letaknya sudah ada di Explorer.
- Kalau Bee minta UI baru, buat instance-nya langsung di hierarchy Studio
  (lewat `multi_edit` / editing Explorer), **bukan** dengan script generator.

### Pengecualian: daftar dinamis (template + Clone)

Untuk konten yang jumlahnya tidak bisa ditentukan saat mendesain (inventory,
leaderboard, daftar shop, chat list), **boleh** pakai pola template:

1. Buat **satu template Frame manual di dalam `ScreenGui`** — desain lengkap,
   `Visible = false`, dan pastikan sudah responsive sendiri.
2. Script boleh `:Clone()` template itu untuk tiap data, mengisi teks/gambarnya,
   set `Visible = true`, lalu `Parent`-kan ke container.

Syarat wajib pola ini:

- Template **harus** ada di Explorer, bukan dibangun via `Instance.new`.
- Container-nya wajib `ScrollingFrame` + `UIListLayout`/`UIGridLayout`
  dengan `AutomaticCanvasSize` yang benar, supaya tidak pernah overflow
  berapa pun jumlah datanya.
- Script wajib membersihkan clone lama sebelum mengisi ulang
  (hapus semua child hasil clone, jangan menumpuk) — **tapi isi ulang HANYA kalau datanya
  berubah**. Klik pilih, toggle, timer, atau atribut yang sering berubah (Cash) TIDAK boleh
  memicu bangun-ulang seluruh daftar (§4C).
- Template asli tetap `Visible = false` dan tidak ikut terhitung sebagai item.

Di luar kasus daftar dinamis ini, larangan di atas tetap berlaku penuh.

## 3. Pilih SATU dari dua pola skala — jangan dicampur

Ini keputusan pertama sebelum menyentuh ukuran apa pun. Dua pola di bawah sama-sama sah,
tapi **memakai keduanya sekaligus pada satu elemen selalu menghasilkan bug**, karena ada dua
aturan yang berebut menentukan ukuran yang sama.

### Pola A — ADAPTIF (`Scale` + `UISizeConstraint.MaxSize`)

Dipakai kalau **isinya jumlahnya berubah-ubah** dan memang harus menyesuaikan layar
(inventory yang isinya bisa ratusan, leaderboard, daftar shop).

- Ukuran: `UDim2.fromScale(w, h)` — contoh `0.92, 0.88`
- `UISizeConstraint` dengan **`MaxSize` saja**
- **JANGAN pasang `MinSize`.** MinSize itu penyebab paling sering panel meluber keluar layar:
  di viewport 640×360, MinSize 580×400 sudah lebih tinggi daripada layarnya sendiri.
- Jumlah kolom/baris dihitung dari `AbsoluteSize` — memang sengaja berbeda antar layar.

### ⚠️ `vp` itu `screenGui.AbsoluteSize`, BUKAN `Camera.ViewportSize`

Berlaku untuk **semua** rumus di bagian ini. Baca 4.11 sebelum menulis penggeraknya —
memakai `Camera.ViewportSize` adalah kesalahan yang sudah kejadian dan gejalanya
(panel terpotong di bawah) sama persis dengan gejala salah pola skala.

```lua
local function ruangLayar()
    local a = screenGui.AbsoluteSize          -- sudah dikurangi inset CoreUI & safe area
    if a.X > 0 and a.Y > 0 then return a end
    local cam = workspace.CurrentCamera        -- cadangan saja
    return cam and cam.ViewportSize or nil
end
```

Sinyalnya juga dari sana: `screenGui:GetPropertyChangedSignal("AbsoluteSize")`.

### Pola B punya DUA penggerak — pilih sesuai jenis elemennya

**Jendela/modal di tengah layar** — "muat di layar":

```lua
local vp = ruangLayar()
local s = math.min(vp.X * 0.94 / DW, vp.Y * 0.94 / DH, 1)
uiScale.Scale = math.max(s, 0.2)
```

**HUD yang menempel di tepi layar** (panel wave, tombol INDEX, tombol BAG) — "pecahan lebar
layar", dengan batas atas dari TINGGI layar supaya di layar pendek dia tidak menutupi
separuh HUD, dan **lantai** supaya teksnya tidak jatuh di bawah 12px:

```lua
local s = math.min(PECAHAN_LEBAR * vp.X / DW, PECAHAN_TINGGI * vp.Y / DH)
uiScale.Scale = math.clamp(s, LANTAI, ATAP)
```

Lantainya bukan angka karangan — ambil dari 4.6: `LANTAI = 12 / teks_desain_terkecil`.
Kalau lantai itu bikin HUD-nya makan >30% lebar layar kecil, pendekkan teksnya dulu
(tuas 2 di 4.6), jangan turunkan lantainya.

### Pola B — IDENTIK (ukuran desain tetap + `UIScale`)

Dipakai kalau tampilannya harus **sama persis** di semua layar, cuma beda besar kecilnya.

**Wajib dipakai untuk:**

- panel yang isinya tetap (panel setting, panel admin, dialog, shop item tetap), DAN
- **setiap tombol/ikon yang gambarnya dirakit dari Frame bertumpuk** — ikon buku, ikon tank,
  ikon peti, badge, apa pun yang punya `UIStroke` atau `UICorner` bertingkat.
  Ini bukan tambahan opsional: ikon justru yang paling parah rusaknya (lihat 4.7).

Caranya:

- Ukuran: **offset tetap**, misal `UDim2.fromOffset(760, 740)` atau `fromOffset(74, 74)`
  — ini "ukuran desain". Ambil angkanya dari **ukuran render aslinya di layar besar**
  supaya tampilan di PC tidak berubah sama sekali.
- `AnchorPoint` diset benar; posisi tetap boleh `Scale`.
- Satu `UIScale` di elemen itu, digerakkan script dari viewport.

Untuk panel yang berdiri sendiri:

```lua
local s = math.min(vp.X * 0.94 / DESAIN_W, vp.Y * 0.90 / DESAIN_H, 1)
uiScale.Scale = math.max(s, 0.2)   -- jangan pernah > 1
```

Untuk tombol/ikon yang **berdampingan dengan tombol lain**, skalanya harus dihitung supaya
ukuran render-nya SAMA dengan tetangganya, jadi barisnya tidak bergeser:

```lua
-- pecahan lebar layar yang SAMA dengan tombol sebelahnya
uiScale.Scale = math.max((fraction * vp.X) / DESAIN, 0.25)
```

Aturan tambahan Pola B:

- **JANGAN pasang `UIAspectRatioConstraint`.** Ukuran desain tetap SUDAH mengunci rasionya;
  ARC di atasnya cuma jadi aturan kedua yang bentrok.
- **JANGAN pasang `UISizeConstraint`.** Ukuran desain sudah jadi batas atasnya.
- Angka yang mungkin ingin Bee ubah (pecahan lebar layar, ukuran desain) disimpan sebagai
  **Attribute di instance-nya**, bukan hardcode di script — supaya bisa diatur dari Studio.
- Jumlah kolom/baris ditentukan **jumlah datanya**, bukan lebar layar.
- ⚠️ Semua hitungan tata letak di script **wajib memakai satuan DESAIN**, yaitu
  `AbsoluteSize / UIScale.Scale`. Memakai `AbsoluteSize` mentah berarti mengecilkan dua kali.

### Yang berlaku di KEDUA pola

- **`Scale`, bukan `Offset`** untuk anak-anak di dalam panel.
- **`AnchorPoint`** diset dengan tepat untuk elemen yang dipusatkan atau dijangkar ke tepi.
- **`UIAspectRatioConstraint`** hanya pada elemen yang harus berasio tetap TAPI ukurannya
  masih `Scale`. Begitu elemen itu pindah ke Pola B, ARC-nya dilepas.
- **`UIListLayout` / `UIGridLayout` / `UIPadding`** untuk susunan dan spacing.
  Jangan menata elemen berjajar dengan posisi manual satu per satu.
- **`ScrollingFrame`** untuk konten yang berpotensi melebihi area, dengan
  `AutomaticCanvasSize` + `CanvasSize` yang benar.

## 3B. STANDAR FRAME UTAMA — patokan InventoryPanel + perilaku modal (keputusan Bee 2026-08-27)

**Frame utama** = panel besar yang dibuka dari tombol dan mengisi tengah layar: Inventory
(BAG), Shop, Box Shop, Upgrade, Gift, Settings, Index, Offline Claim, dan panel sejenis yang
dibuat kemudian. Aturan di bagian ini berlaku OTOMATIS untuk setiap frame utama yang dibuat
atau diperbaiki — Bee tidak perlu memintanya lagi.

### 3B.1 Ukuran: patokan = InventoryPanel, dan patokan itu DUA hal

Semua frame utama memakai Pola B dengan ukuran yang IDENTIK dengan
`StarterGui.CustomHotbarGui.InventoryPanel`. Yang diambil dari inventory ada **dua**, dan
dua-duanya wajib — mengambil salah satu saja sudah terbukti menghasilkan ukuran yang beda:

1. **Angka desain** dari Attribute `InventoryPanel`: `DesainLebar` (1180), `DesainTinggi`
   (780), `MarginLebar` (0,94), `MarginTinggi` (0,90), `SkalaMinimum` (0,2).
   JANGAN menyalin angkanya ke script atau ke attribute panel sendiri — baca langsung dari
   InventoryPanel dan pasang `patokan.AttributeChanged:Connect(sync)`, supaya Bee cukup
   mengubah angka di SATU tempat dan semua panel ikut.
2. **Ruang layar** dari `CustomHotbarGui.AbsoluteSize` — gui MILIK INVENTORY, bukan gui
   panel sendiri. Sudah kejadian (iPhone 13 Pro Max, 2026-08-27): MonetizationShopUI
   `IgnoreGuiInset=true` melihat layar penuh, CustomHotbarGui `false` sudah dipotong strip
   CoreUI + safe area poni (selisih 58 px+). Rumus sama + angka layar beda = panel lebih
   besar daripada inventory. Sinyalnya juga dari gui patokan:
   `hotbarGui:GetPropertyChangedSignal("AbsoluteSize")`.

Kerangka penggeraknya (sudah terpasang di `MonetizationShopController` — salin polanya):

```lua
local patokan    -- CustomHotbarGui.InventoryPanel (WaitForChild async, timeout 15)
local patokanGui -- CustomHotbarGui
local function attr(nama, cadangan)
    local v = patokan and tonumber(patokan:GetAttribute(nama))
    return v or cadangan
end
local function ruangLayar()
    if patokanGui then
        local a = patokanGui.AbsoluteSize
        if a.X > 0 and a.Y > 0 then return a end
    end
    local a = gui.AbsoluteSize            -- cadangan sebelum patokan ketemu
    if a.X > 0 and a.Y > 0 then return a end
    local cam = workspace.CurrentCamera   -- cadangan terakhir
    return cam and cam.ViewportSize or nil
end
-- di sync: frame.Size = fromOffset(dw, dh);
-- skala = max(min(vp.X*MarginLebar/dw, vp.Y*MarginTinggi/dh, 1), SkalaMinimum)
```

- POSISI tidak disalin mentah antar ScreenGui yang insetnya beda (aturan 4.14) — yang
  dipatok ukuran. Panel di gui `IgnoreGuiInset=true` cukup di (0,5, 0,5).
- Attribute ukuran lama milik panel itu (`DesignWidth`/`DesignHeight` dsb.) DIHAPUS supaya
  tidak ada dua sumber angka.

### 3B.2 Perilaku modal: frame utama terbuka = UI lain disembunyikan

Contoh perilakunya inventory (blok modal `CustomHotbarLogic`, 2026-08-25) — setiap frame
utama baru meniru ini:

- ⚠️ **`ModalEnabled` TIDAK dipakai lagi** (keputusan Bee 2026-10-09, lihat §4B): menyalakannya
  mematikan stik & tombol lompat HP sehingga analog lepas saat panel dibuka. Di Steal A Fruit
  `ModalHud` memakai `MODAL_STOPS_STICK = false`. Panel tetap menyembunyikan HUD lain, tapi
  pemain HP tetap bisa jalan. (Pola lama: `ModalEnabled = true` saat buka, `false` saat tutup —
  hanya kalau Bee memintanya untuk proyek tertentu.)
- Semua `ScreenGui` lain di PlayerGui di-`Enabled = false`, KECUALI daftar `HUD_KEEP` baku:
  gui panel itu sendiri, `GlobalAnnouncementUI`, `CoinFlyUI`, **`TouchGui` (WAJIB — stik &
  lompat HP ada di PlayerGui, bukan CoreGui; §4B)**, `TutorialGui`, `TutorialSpotlight`.
- Yang disembunyikan **DICATAT**, dan yang dinyalakan lagi CUMA yang benar-benar kita
  matikan — HUD yang memang sudah mati harus tetap mati sesudah panel ditutup.
- **Penyalaan paksa TouchGui** sesudah tutup (`task.delay(0.15)` lalu `Enabled = true` kalau
  masih mati): ModalEnabled=false TIDAK menyalakannya kembali; tanpa ini pemain HP kehilangan
  stik & lompat permanen. JANGAN dihapus (tetap dipasang sebagai jaring pengaman).
- Semua itu dikaitkan ke **sinyal `frame:GetPropertyChangedSignal("Visible")`**, BUKAN
  ditanam di fungsi setOpen: ExclusivePanels menutup panel dengan menurunkan Visible
  langsung, dan HUD harus pulih lewat jalur itu juga.
- Panel utama baru juga **didaftarkan di `StarterPlayerScripts.ExclusivePanels`** (tabel
  PANELS) supaya satu panel besar terbuka pada satu waktu.

Salinan lengkap pola ini ada di `MonetizationShopController` (blok "MODE MODAL SAAT SHOP
TERBUKA"). Catatan: modal inventory sendiri masih ditanam di `setInventoryOpen`, belum di
sinyal — kalau menyentuh file itu, pertimbangkan menyamakannya.

**Varian: panel yang ikut "satu panel pada satu waktu" tapi TIDAK menyembunyikan HUD**
(keputusan Bee di Steal An Fruit, 2026-09-24: tas/Bag). Modul bersama
`ReplicatedStorage.Shared.ModalHud` di proyek itu menerima
`ModalHud.set(screenGui.Name, open, frame, { Modal = false })`: panel terdaftar (membuka
satu menutup yang lain lewat `frame.Visible = false`), tapi HUD tetap tampil dan
`ModalEnabled` tidak disentuh. Daftar `HUD_KEEP` ditentukan per proyek dan DITANYAKAN ke
Bee (di Steal An Fruit: `TouchGui` + `FruitGui` untuk toast; `TutorialGui` SENGAJA ikut
disembunyikan atas keputusan Bee). Panel yang ditutup dari luar lewat `Visible` harus
membersihkan keadaannya sendiri di handler sinyal yang sama (contoh: `Tabs.Visible` dan
refresh hotbar di `InventoryClient`) — jangan mengandalkan fungsi `setPanel`-nya, karena
jalur itu tidak dilewati.

### 3B.3 Isi frame yang melebar: jangkar kanan, bukan offset kiri

Frame yang pindah ke ukuran patokan biasanya jauh lebih lebar daripada desain lamanya.
Elemen di dalam baris yang posisinya offset-kiri hasil hitung tangan akan DITINGGAL di
tengah. Konversinya (terbukti di 55 elemen shop, render lama tetap persis):

- Klaster kanan (harga/beli/hadiah — offset x melewati ~55% lebar baris lama):
  `Position = UDim2.new(1, x − LEBAR_BARIS_LAMA, 0, y)` — menempel kanan di lebar berapa pun.
- Label lebar kolom kiri (≥ 200 px desain): meregang dengan jarak kanan dipertahankan —
  `Size = UDim2.new(1, −(x + sisaKanan), 0, h)`.
- Header panel: tombol X `(1, −offsetDariKanan)`, label info `(1, −margin)`.

### 3B.4 Konsekuensi ukuran patokan di layar kecil: hitung dan SEBUTKAN

Desain 1180×780 menurunkan skala layar kecil dibanding panel kecil lama (aturan 4.6: sisi
desain terpanjang yang menentukan). Contoh terukur: teks shop di HP turun ~13,5 → ~10 px
saat pindah ke patokan. Itu bukan alasan menolak standar — Bee mengutamakan tampilan
seragam — tapi angkanya WAJIB diukur di 4 layar uji dan dilaporkan, beserta tuasnya
(perbesar teks desain / tinggi baris). Keputusan tetap di tangan Bee.

### 3B.5 Preferensi tampilan seragam antar layar

Keputusan Bee 2026-08-27 (hotbar): tampilan IDENTIK di semua layar lebih diutamakan
daripada mode adaptif per layar, dan Bee menerima teks kecil di HP asalkan angkanya
dilaporkan jujur. Mode ringkas hotbar DIMATIKAN via Attribute `AmbangRingkas = 0` dan
`AmbangJenis = 0` di `CustomHotbarGui.HotbarFrame` (cara mengembalikan: 0,75 dan 0,81).
Jangan menawarkan mode ringkas/adaptif sebagai solusi pertama untuk frame utama — tawarkan
hanya kalau teks jatuh sangat jauh di bawah lantai dan sebutkan sebagai pilihan, bukan
default.

### 3B.6 Status panel (perbarui daftar ini setiap kali satu panel selesai)

- ✅ `CustomHotbarGui.InventoryPanel` — patokan.
- ✅ `MonetizationShopUI.ShopFrame` — ukuran + modal + jangkar kanan (2026-08-27).
- ✅ `CraftUI.Panel`, `UpgradeUI.UpgradeFrame`, `TankIndexUI.PanelOuter`, `GiftUI.GiftPanel`,
  `AutoRollSettingUI.Panel` — patokan + modal lewat `ReplicatedStorage.ModalHud` (2026-08-27).
  Selisih skala terhadap InventoryPanel terukur 0,000000.
- ✅ `TankInfoGui.Panel` + `TankInfoGui.FeedPanel` — patokan + modal + ExclusivePanels
  (2026-08-28). `ConfirmDialog` & `TankInfoToast` SENGAJA tetap ukuran sendiri: dialog dan
  toast bukan frame utama, tapi penggeraknya tetap dibetulkan ke 4.11.
- ⬜ `BoxShop.ShopFrame`, `SettingsUI.Panel`, `OfflineClaimUI.Panel`, `GiftPicker` (jendela
  anak — masih `Camera.ViewportSize`, minimal perbaiki 4.11-nya).
- ✅ Steal An Fruit (2026-09-24): `Shared.ModalHud` + `UpdatePanel`, `StorePanel`,
  `IndexPanel`, `SettingsPanel` modal; `InventoryGui.Root.Panel` (Bag) `Modal = false`.
  Terukur: 14 gui mati / 2 nyala saat panel terbuka, 15 pulih persis sesudah tutup.

## 3C. STANDAR GAYA TOMBOL — GAYA 1 (default): gradasi + kilau + garis teks (keputusan Bee 2026-08-28)

> Ini **Gaya 1**, gaya default. Pilihan kedua — **Gaya 2 "Gaya Pet"** (warna polos, kayu
> ber-stud) — ada di §3E, dan pilihan ketiga — **Gaya C "Style C"** (kayu referensi, garis
> hitam) — ada di §3F. Struktur tombolnya SAMA; yang beda cuma isi gradasi, kilau, sudut,
> dan tebal/warna garis. Lihat §3E.1 dan §3F.1 untuk memilih gaya.

Bee mengirim contoh tombol "Batal / Setuju" bergradasi dan memilih **bentuk B** dari tiga
pilihan yang dipratinjau. Sejak itu ini jadi **gaya baku semua tombol** di proyek ini.
Bee TIDAK perlu memintanya lagi: tombol baru dibuat langsung dengan gaya ini, dan tombol
lama yang kebetulan disentuh ikut disesuaikan (sebutkan saja ke Bee bahwa ikut disamakan).

### 3C.1 Struktur baku

Empat bahan yang membuat tampilannya: **gradasi vertikal** (terang di atas), **garis tepi
tebal gelap**, **kilau tipis di separuh atas**, dan **garis luar pada teks**.

```
TextButton                      BackgroundColor3 = PUTIH  (WAJIB -- lihat 4.15)
  UICorner        CornerRadius 10
  Edge            UIStroke Thickness 4, ApplyStrokeMode = Border, warna gelap senada
  Sheen           UIGradient  Rotation 90
                    0     -> terang(dasar, 0.45)
                    0.52  -> dasar
                    1     -> gelap(dasar, 0.08)
  Gloss           Frame putih, BackgroundTransparency 0.62, ZIndex 2, Active = false
                    Position (0.045, 0.10)  Size (0.91, 0.40)
                    UICorner 8
                    UIGradient Rotation 90, Transparency 0 -> 1
  Label           TextLabel, ZIndex 3, Active = false, Size (1,1), TextScaled
                    TextEdge  UIStroke Contextual -- lihat 3C.2b untuk tebal & warnanya
                    UITextSizeConstraint   <- DIPINDAH dari tombol ke Label
                    UIPadding              <- DIPINDAH dari tombol ke Label
```

Tombolnya sendiri: `Text = ""` dan `TextTransparency = 1`, supaya teksnya tidak tergambar
dobel. `AutoButtonColor` tetap boleh menyala — dia menggelapkan latar putih, dan karena
gradasinya mengalikan, efek hover-nya justru keluar benar.

Helper warna (salin apa adanya, sudah dipakai di `WaveControlLogic`):

```lua
local function terang(c, f)
    return Color3.new(c.R + (1 - c.R) * f, c.G + (1 - c.G) * f, c.B + (1 - c.B) * f)
end
local function gelap(c, f)
    return Color3.new(c.R * (1 - f), c.G * (1 - f), c.B * (1 - f))
end
```

### 3C.2 Kenapa teksnya harus pindah ke `Label`

Satu objek Roblox cuma boleh punya **SATU** `UIStroke` (4.16). Garis tepi tombol dan garis
luar teks itu dua stroke berbeda, jadi mustahil ada di objek yang sama. Karena itu teks
turun ke anak `TextLabel` yang punya stroke sendiri.

`Label` dan `Gloss` digambar DI ATAS tombol tapi `Active = false`, jadi keduanya **tidak
menelan klik** — input tetap sampai ke `TextButton` induknya. Sudah diverifikasi dengan
`playerGui:GetGuiObjectsAtPosition(x, y)`: keduanya muncul di atas tombol dalam daftar,
tombolnya tetap ikut terdaftar dan tetap menerima `Activated`. **Jangan** memberi
`Active = true` ke Gloss/Label — begitu diberi, tombolnya mati total.

### 3C.2b Garis teks harus MEMPERJELAS, bukan menebalkan (koreksi Bee 2026-08-28)

Versi pertama memakai tebal 2,5 dengan warna gelap tetap. Bee menolaknya: *"Buat UIStroke nya
memperjelas tulisan bukan membuat tulisan susah di baca."* Dia benar — di tombol non-aktif
(teks gelap di latar tan) garis gelap membuat hurufnya jadi bubur, dan di tombol terang
rongga huruf "a/e/o" mulai tertutup.

Tiga hal yang membedakan halo yang menajamkan dari blok yang menutup:

1. **TIPIS — `Thickness = 1.5`** pada teks desain ~44 (3,4%). 2,5 sudah terlalu tebal.
2. **BERLAWANAN dengan luminansi TEKS**, bukan asal gelap. Ini yang paling sering salah:
   garis gelap di teks gelap = bubur.
3. **SEDIKIT TRANSPARAN** supaya terbaca sebagai bayangan, bukan huruf kedua.

```lua
local function aturGarisTeks(label, warnaTeks, warnaDasar)
    local ts = label and label:FindFirstChild("TextEdge")
    if not ts then return end
    ts.Thickness = 1.5
    local lum = 0.299 * warnaTeks.R + 0.587 * warnaTeks.G + 0.114 * warnaTeks.B
    if lum > 0.5 then
        ts.Color = gelap(warnaDasar, 0.55)    -- teks terang -> garis gelap
        ts.Transparency = 0.15
    else
        ts.Color = terang(warnaDasar, 0.75)   -- teks gelap  -> halo TERANG
        ts.Transparency = 0.35
    end
end
```

`warnaDasar` = warna isi tombolnya, bukan warna garis tepinya — halonya harus terasa
sekeluarga dengan tombolnya, bukan garis hitam yang berdiri sendiri.

### 3C.3 Script yang mewarnai tombol harus ikut berubah

Fungsi pewarna lama yang menulis `btn.BackgroundColor3 = warna` akan MERUSAK gaya ini
(4.15). Bentuk barunya — menyusun ulang gradasi, bukan latar:

```lua
local function paintButton(btn, bg, edgeColor, textColor)
    btn.BackgroundColor3 = Color3.new(1, 1, 1)      -- latar SELALU putih
    local grad = btn:FindFirstChildOfClass("UIGradient")
    if grad then
        grad.Color = ColorSequence.new({
            ColorSequenceKeypoint.new(0,    terang(bg, 0.45)),
            ColorSequenceKeypoint.new(0.52, bg),
            ColorSequenceKeypoint.new(1,    gelap(bg, 0.08)),
        })
    end
    local edge = btn:FindFirstChild("Edge")
    if edge then edge.Color = edgeColor end
    local label = btn:FindFirstChild("Label")
    if label then
        local warnaTeks = textColor or Color3.new(1, 1, 1)
        label.TextColor3 = warnaTeks
        aturGarisTeks(label, warnaTeks, bg)     -- lihat 3C.2b
    end
end
```

Dan setiap `tombol.Text = "..."` di script WAJIB diganti:

```lua
local function setButtonText(btn, teks)
    local label = btn:FindFirstChild("Label")
    if label then label.Text = teks else btn.Text = teks end
end
```

Kalau ini terlewat, gejalanya halus dan menyesatkan: teksnya **tidak berubah sama sekali**
(script menulis ke `.Text` tombol yang sudah transparan) padahal tidak ada error apa pun.
Cara cepat memeriksanya: `btn.Text` harus tetap `""` sesudah state di-update.

### 3C.4 Ukuran teks tidak berubah

Bentuk B tidak memakai bibir 3D, jadi kotak teksnya sama persis dengan sebelumnya —
`UITextSizeConstraint` cuma berpindah induk, angkanya tidak disentuh. Terukur di tombol
Wave (desain 160×46, lantai skala 0,55): **14,3 px**, sama seperti sebelum digayakan.
Tetap ukur ulang dengan `GetTextBoundsAsync` sesuai 4.6 — jangan diasumsikan.

### 3C.5 Bentuk C — bibir 3D (BELUM dipakai, tawarkan kalau Bee mau)

Kalau Bee minta tombol yang terlihat bisa ditekan: bungkus tombolnya dengan Frame gelap
(`gelap(dasar, 0.45)`, UICorner 12, stroke 4) lalu muka tombolnya `Size (1,-6, 1,-9)`
dijangkar ke ATAS, sehingga tersisa bibir gelap ~9 satuan desain di bawah. Bisa sekalian
animasi tekan (muka turun saat `MouseButton1Down`). **Konsekuensinya tinggi kotak teks
berkurang ~9 satuan desain** — ukur ulang dan sebutkan angkanya sebelum dipakai.
(Catatan: "Bentuk C" tombol ini BUKAN "Gaya C / Style C" di §3F — itu gaya UI seluruh panel.)

### 3C.6 Status tombol (perbarui daftar ini)

- ✅ `WaveControlGui.Panel.Body.StartButton` / `StopButton` / `AutoButton` (2026-08-28)
- ✅ `WaveControlGui.Panel.AutoRollPanel.OpenButton` — tombol AUTO ROLL (2026-08-28)
- ✅ Seluruh tombol `TankInfoGui` — Panel, FeedPanel, ConfirmDialog, dan
  `FeedRowTemplate.FeedButton` (2026-08-28)
- ⬜ Tombol di panel lain (Craft, Upgrade, Shop, Gift, Index, Auto Roll Settings, hotbar)
  — samakan saat panelnya kebetulan disentuh.

### 3C.7 Cara memperlihatkan pilihan gaya ke Bee

Kalau Bee minta gaya baru lagi, JANGAN mengarang di HTML — bangun pratinjaunya sebagai
`ScreenGui` sementara di **PlayerGui saat Play** (kolom "SEKARANG" di sebelah kiri sebagai
pembanding), screenshot, lalu hapus. Itu render Roblox asli, tidak mengubah file place
sama sekali, dan Bee bisa melihatnya langsung di jendela Studio-nya.

## 3D. STANDAR NOTIFIKASI — satu frame gaya Grow a Garden (keputusan Bee 2026-10-17)

Bee: *"satukan bentuk notifikasi dalam 1 frame ... turun-turun kaya di Grow a Garden, ga banyak
kaya gini jadi gede kecil gede kecil."* Sebelumnya Steal A Fruit punya 19 bentuk popup (toast,
banner besar, banner Lucky, banner Spin, panel tetas, panel gift, dst.) dengan ukuran, warna, dan
antrean yang berbeda-beda. Sejak itu SEMUA notifikasi baru memakai standar di bawah ini —
Bee tidak perlu memintanya lagi.

### 3D.1 Bentuk dan perilaku baku

- **Satu frame** di **atas-tengah** layar. Semua notifikasi masuk ke frame itu. Jangan membuat
  popup notifikasi baru sendiri (banner besar di tengah, panel hasil dengan tombol OK, toast
  terpisah) kecuali Bee memintanya.
- **Satu baris teks tanpa latar** per notifikasi: Comic Neue Angular Bold (§1D), **TextSize tetap** (BUKAN
  `TextScaled`) supaya semua baris SAMA ukurannya, `TextWrapped` + `AutomaticSize = Y` (kalimat
  panjang turun ke baris kedua dengan ukuran sama), `RichText = true`, garis teks `UIStroke`
  2,5 warna (16, 17, 24). Ikon emoji opsional di depan teks.
- **Turun-turun:** notifikasi baru masuk di **paling atas** (`LayoutOrder` makin kecil), yang lama
  terdorong ke bawah.
- **Maksimal 6 baris** (Attribute `MaksBaris`). Lebih dari itu → baris paling lama memudar.
- Tiap baris **hilang sendiri sesudah 4 dtk** (Attribute `Durasi`).
- Teks yang SAMA yang masih tampil tidak dibuat dobel — timernya diperpanjang saja.
- Muncul dengan **pudar** (0,15 dtk), hilang dengan pudar (0,35 dtk). **Tanpa pop UIScale** —
  UIScale yang dianimasikan membuat ukuran huruf baru tiap frame → cache huruf HP penuh → teks
  lain kedip (kejadian Steal A Fruit 2026-10-02).

### 3D.2 Warna baku per jenis

| Kind | Dipakai untuk | Warna |
|---|---|---|
| `Success` | berhasil, uang, hadiah, gift, hasil tetas | hijau (130, 255, 160) |
| `Error` | gagal / tidak bisa | merah (255, 110, 110) |
| `Warn` | peringatan (dikejar, bibit jatuh) | oranye (255, 180, 60) |
| `Info` | info biasa | putih |
| `Event` | event server (Admin Abuse, Special Tree, Lucky) | kuning (255, 214, 66) |

- Baris event: **JUDUL berwarna** (kuning / pelangi per huruf / warna event) + **pesan putih**
  lewat RichText, contoh `⭐ ADMIN ABUSE! Admin & Cracked seeds for 30 min!`. Baris petunjuk
  tambahan ("1 seed, 2 guards - be fast!") tidak ikut — chat sistem tetap boleh lengkap.
- Warna `Warn` WAJIB ada di tabel warna. Kejadian: tabel toast lama tidak punya `Warn`, jadi
  ±53 peringatan tampil putih seperti info biasa tanpa ada error.
- Teks dari pemain/server (nama, item) WAJIB di-escape (`&`, `<`, `>`) sebelum masuk RichText.

### 3D.3 Struktur di Explorer (dibuat manual, aturan §2)

```
StarterGui.NotifFeedGui      ScreenGui  ResetOnSpawn=false, IgnoreGuiInset=false,
                                        ScreenInsets=CoreUISafeInsets, DisplayOrder=9
  Feed                       Frame      AnchorPoint (0.5, 0), latar transparan
    Skala                    UIScale    (digerakkan script, Pola B HUD)
    UIListLayout                        Vertical, HorizontalAlignment Center,
                                        SortOrder LayoutOrder, Padding 2
  LineTemplate               TextLabel  Visible=false, DI LUAR Feed (tidak ikut layout)
    TextEdge                 UIStroke   2,5  (16,17,24)  Contextual
    UITextSizeConstraint                MaxTextSize = TextSize desain
```

Attribute di `Feed` (Bee bisa mengatur dari Studio): `DesainLebar` 760, `DesainTinggi` 230,
`PecahanLebar` 0,5, `PecahanTinggi` 0,42, `SkalaLantai` 0,46, `SkalaAtap` 1, `MaksBaris` 6,
`Durasi` 4, `MarginAtas` 12. TextSize desain baris = 28.

Feed itu daftar dinamis yang jumlahnya DIBATASI `MaksBaris`, jadi cukup `Frame` +
`UIListLayout` (bukan ScrollingFrame) — tidak mungkin meluber selama batas itu dijaga.

### 3D.4 Script: satu modul, semua pemanggil lewat sana

`ReplicatedStorage.Shared.NotifyFeed` (client):

```lua
local NotifyFeed = require(Shared:WaitForChild("NotifyFeed"))
NotifyFeed.Push("This is not your tree.", { Kind = "Error" })
NotifyFeed.Push(NotifyFeed.Paint("YOU HATCHED!", KUNING) .. " " .. NotifyFeed.Paint(nama, warnaRarity),
    { Rich = true, Kind = "Success", Icon = "🐾", Sound = "UIBuy" })
NotifyFeed.Push(NotifyFeed.Rainbow("ZONE 6 · Gold Passion Fruit Seed"), { Rich = true, Kind = "Event", Icon = "🍀" })
NotifyFeed.Bottom()  -- tepi bawah isi feed (px, ruang ScreenGui ber-inset)
```

- `opts`: `Kind`, `Color` (menimpa warna Kind), `Icon`, `Sound` (nama SoundKit, `false` = diam,
  default bunyi toast dengan pitch rendah untuk Error/Warn), `Rich` (teks sudah RichText).
- Helper: `Esc`, `Hex`, `Paint(teks, warna)`, `Rainbow(teks)` — pelangi statis per huruf
  (jangan digeser tiap frame, hemat HP).
- Skala = Pola B HUD dari `NotifFeedGui.AbsoluteSize` (4.11):
  `clamp(min(PecahanLebar·vp.X/DesainLebar, PecahanTinggi·vp.Y/DesainTinggi), SkalaLantai, SkalaAtap)`.
- Posisi atas = `max(MarginAtas, TravelGui.CadanganAtas)` — feed duduk di bawah bar HOME/SELL
  (4.14b) dan ikut bergeser saat Attribute itu berubah.
- Server tetap mengirim lewat remote toast proyek (Steal A Fruit: `Remotes.FruitNotify`
  `(text, kind)`); handler client meneruskannya ke `NotifyFeed.Push`.
- Proyek lain yang belum punya: buat struktur 3D.3 + modul yang sama. Nama remote toast
  proyek itu DICARI dulu (`script_grep`), jangan ditebak.

### 3D.5 Tetangga atas-tengah dan modal

- Elemen lain di pita atas-tengah (panel tutorial, toast menunggu jawaban gift) duduk
  **di bawah** `NotifyFeed.Bottom() + jarak`, dicek ±10×/dtk; turun langsung, naik pelan.
- Gui feed masuk `ModalHud.HUD_KEEP` supaya notifikasi tetap terlihat saat panel modal terbuka.
- Anggaran tinggi (4.19): 6 baris penuh ≈ 230 desain. Terukur: 640×302 → skala 0,46, teks
  12,9 px, lebar 350 px, tinggi penuh ±106 px · 1024×710 → 0,674, 18,9 px · 1920×1022 → 1,
  28 px, lebar 760. Kalau HUD lain ditaruh di pita atas-tengah, hitung ulang angka ini.

### 3D.6 Yang SENGAJA tetap terpisah (keputusan Bee)

- **Judul masuk zona** ("EPIC 🍇") — tetap sendiri di tengah (Steal A Fruit: Y 0,32 supaya tidak
  menimpa feed).
- **Pesan admin** "Bee: pesan" (MessageStack) — tetap terpisah.
- Panel **tutorial**, popup yang **wajib diklik** (CLAIM, konfirmasi YES/NO, CANCEL), **caption
  cutscene**, **hitung mundur** besar, peringatan layar (RUN!), **teks melayang di dunia 3D**
  ("+N", "+1 SOUL"), dan **pesan chat sistem**.
- Saat dialog jual terbuka, pesan jual tetap ditulis di **judul dialog** (supaya di HP baris feed
  tidak menimpa dialog).

### 3D.7 Status

- ✅ Steal A Fruit (2026-10-17): toast server, 27 judul banner event, Lucky Tree, hadiah Spin,
  Gift Received, tetas mount & pet garden → NotifyFeed. GUI popup lama dibiarkan di Explorer
  (tidak dipakai); backup script di `ServerStorage.Sebelum_NotifFeed_2026_10_17`.
- ⬜ Proyek lain — terapkan saat UI notifikasinya disentuh.

## 3E. GAYA UI PILIHAN 2 — "Gaya Pet" (kayu ber-stud, keputusan Bee 2026-10-24)

Asalnya Pet Menu Steal A Fruit (`StarterGui.GardenPetsGui.Root`). Bee melihat pratinjau
"Dig sekarang vs gaya Pet", menerapkannya ke semua UI area Dig, lalu menjadikannya **pilihan
gaya UI ke-2**. Ciri utamanya: papan kayu cokelat ber-stud, header hijau ber-stud, sudut
hampir kotak (3 px), tombol **warna polos tanpa kilap** dengan garis tepi senada yang lebih
gelap, kartu cokelat tua berbingkai dobel (inset).

### 3E.1 Kapan Gaya 1, kapan Gaya 2, kapan Gaya C

- **Gaya 1** (§3C tombol gradasi + kilap, panel navy berukiran `roblox-ui-ukiran-panel`) tetap
  **default**.
- **Gaya 2** dipakai kalau:
  - Bee menyebut "gaya Pet", "Style 2", "pilihan 2", atau "seperti Pet menu"; ATAU
  - UI itu berada di **area yang sudah bergaya Pet** (Pet Menu, semua UI area Dig) — panel /
    popup / tombol baru di area itu ikut Gaya 2 supaya seragam.
- **Gaya C** (§3F) dipakai kalau Bee menyebut "Style C", "gaya C", "gaya kayu referensi",
  atau "seperti panel Pet/Egg EggWar"; ATAU UI itu berada di area yang sudah Style C.
- UI baru yang areanya belum jelas → **tanyakan Bee satu kali**: Gaya 1, Gaya 2, atau Gaya C.
- **Satu area / satu panel tidak boleh mencampur gaya.**
- Aturan lain di skill ini (Pola B, patokan ukuran, font, bahasa, modal, cek HP) berlaku sama
  untuk semua gaya. Gaya hanya mengubah warna, sudut, garis, kilap, dan susunan hiasan panel.

### 3E.2 Palet Gaya 2

| Peran | Warna (RGB) |
|---|---|
| Papan panel | 124, 74, 40 · garis 60, 34, 14 tebal 4 · StudSlab 124, 74, 40 · StudTint 30, 15, 5 @ 0,55 |
| Header | hijau 96, 190, 60 · garis 40, 100, 30 · garis judul 30, 80, 25 |
| Header "pengumuman" | oranye 230, 150, 46 · garis 120, 70, 20 · garis judul 90, 48, 8 |
| Kartu / latar isi | 70, 40, 20 · garis 40, 22, 10 · garis dalam (inset) 30, 16, 6 |
| Kotak ikon / StateBox | 98, 60, 32 · garis 30, 16, 6 |
| Track bar / kotak seksi | 52, 30, 14 (kotak seksi @ 0,35) |
| Isi bar | kuning-oranye 255, 215, 70 → 245, 150, 25 · hijau 110, 210, 80 |
| Tombol hijau | 40, 200, 40 · garis 15, 80, 15 |
| Tombol biru | 30, 175, 215 · garis 10, 70, 100 |
| Tombol merah / X | 205, 30, 30 · garis 90, 10, 10 |
| Tombol kuning | 245, 190, 50 · garis 120, 80, 10 |
| Tombol netral / tab | 165, 108, 62 · garis 70, 40, 15 |
| Tombol non-aktif (ABU) | 140, 112, 88 |
| Garis teks | 20, 12, 6 |
| Teks sub / hint | 235, 215, 190 (redup: 175, 160, 145) · emas 255, 220, 110 |

Sumber kebenarannya `GardenPetsGui` — kalau Bee mengubah Pet Menu, ikuti Pet Menu.

### 3E.3 Peta elemen Gaya 1 → Gaya 2

| Elemen | Gaya 1 | Gaya 2 |
|---|---|---|
| Sudut (`UICorner` offset) | 8–16 | **3** (Groove/Highlight 2) |
| Panel | navy 34, 38, 52 | kayu 124, 74, 40 + stud |
| Header | hijau gradasi + Shine | hijau polos + `StudBg` stud, Shine `Visible=false` |
| Tombol | gradasi 3 titik + Gloss/Shine, Edge 4 | gradasi **polos**, Shine `Visible=false`, Edge 3 |
| Tombol X | 226, 60, 60 garis hitam | 205, 30, 30 garis 90, 10, 10 |
| Kotak seksi | navy 14, 16, 28 + garis 86, 98, 150 | 52, 30, 14 @0,35 + garis 40, 22, 10, Groove 30, 16, 6 |
| Caption seksi | kotak navy 34, 38, 56, teks 170, 182, 230 | label **hijau** 96, 190, 60, teks putih, garis 40, 100, 30 |
| Carve (ukiran kartu) | 12, 14, 24 + highlight terang 120, 132, 180 | 40, 22, 10 + garis dalam **gelap** 30, 16, 6 th 2 |
| Kartu berlatar | gradasi warna tier + stud | latar 70, 40, 20, tanpa stud, warna tier di `TierStrip` + nama |
| Kotak ikon | (tidak ada) | ViewportFrame bg 98, 60, 32 + sudut 3 + garis 30, 16, 6 |
| Bar | track hitam/navy | track 52, 30, 14 + garis 30, 16, 6 th 2 |
| Garis teks | 16, 17, 24 | 20, 12, 6 |
| Teks hint | 215, 220, 238 | 235, 215, 190 |

### 3E.4 Tombol Gaya 2 — struktur 3C TETAP, isinya beda

Struktur tombolnya **sama persis** dengan 3C.1 (TextButton putih + UICorner + Edge + Gradasi +
Shine/Gloss + Label). Alasannya: semua script pewarna lama tetap jalan, dan pindah gaya
cukup mengganti isi fungsi. Bedanya:

- `UIGradient` dua ujung **warna sama** — `ColorSequence.new(bg)`.
- `Shine` / `Gloss` → `Visible = false` (jangan dihapus).
- `UICorner` 3, `Edge` tebal 3.
- `TextEdge` = warna garis tombol, tebal 2, transparansi 0.
- Latar tombol tetap **putih** (4.15) — warnanya hidup di gradasi.

```lua
-- Gaya 2 (Pet): warna POLOS
local function gradasi(grad, bg)
    grad.Color = ColorSequence.new(bg)
end
local function paintButton(btn, bg, text)
    btn.BackgroundColor3 = Color3.new(1, 1, 1)
    local grad = btn:FindFirstChild("Gradasi") or btn:FindFirstChildOfClass("UIGradient")
    if grad then gradasi(grad, bg) end
    local edge = btn:FindFirstChild("Edge")
    if edge then edge.Color = gelap(bg, 0.6) end
    local label = btn:FindFirstChild("Label")
    if label then
        if text then label.Text = text end
        local ts = label:FindFirstChild("TextEdge")
        if ts then
            ts.Thickness = 2
            ts.Color = gelap(bg, 0.6)
            ts.Transparency = 0
        end
    end
end
```

`setButtonText` (3C.3) tetap wajib. Pengecualian keputusan Bee yang tetap berlaku di Gaya 2:
**tombol R$ tetap hijau** 46, 184, 76 (keputusan 2026-10-23).

### 3E.5 Header ber-stud

- Clone `StarterGui.GardenPetsGui.Root.Panel.Header.StudBg` (ViewportFrame berisi `StudSlab`)
  ke header, set `StudSlab.Color` = warna header dan `ZIndex` = `ZIndex` header. Ini
  dilakukan sekali di **Edit mode** (menyusun Explorer), bukan oleh script saat runtime (§2).
- Header: latar putih + `UIGradient` polos warna header; Shine `Visible = false`.
- **Header dimasukkan 3 px dari tepi panel**: `Position (0,3,0,3)`, tinggi 73, lebar −6.
  Garis header (3, Border) digambar di LUAR kotaknya — header yang menempel di (0,0) membuat
  garisnya keluar 3 px dari panel (kejadian 2026-10-24).
- Slab stud di ViewportFrame dirender lebih terang dari angka RGB-nya (lampu viewport):
  hijau 96, 190, 60 tampil hijau muda, oranye tampil kekuningan. Itu normal — Pet Menu sama.

### 3E.6 Kartu, ikon, dan warna tier

- Kartu berlatar: latar 70, 40, 20 (lewat Gradasi polos kalau kartunya memakai Gradasi),
  Edge 40, 22, 10 tebal 3, `StudBg` kartu `Visible = false`.
- Bingkai dobel = `Carve.Edge` 40, 22, 10 tebal 3 + `Carve.Highlight` garis 30, 16, 6 tebal 2.
- Warna tier / rarity TIDAK lagi di latar kartu. Ganti dengan:
  - `TierStrip` — Frame 6 px, `Size (1,-12, 0,6)`, `Position (0,6, 0,5)`, sudut 2, dibuat
    manual di template; script mengisi `BackgroundColor3` = warna tier;
  - warna nama = `terang(warnaTier, 0.35)` dengan garis teks gelap.
- Kotak ikon (ViewportFrame `Icon`/`View` di kartu): bg 98, 60, 32 + UICorner 3 + UIStroke
  30, 16, 6 tebal 3. Kotak ikon KECIL (chip) memakai garis 2.
- Pengecualian keputusan Bee: **kartu ore tetap tanpa latar** (2026-10-23) — cuma bingkai
  ukirannya yang ikut warna Gaya 2.

### 3E.7 Jebakan yang SUDAH kejadian saat konversi ke Gaya 2 (2026-10-24)

Bee lapor *"dibagian crafting itu masih ada yang overflow"*. Polanya: latar dan garis BARU
membuat elemen yang dulu tak terlihat jadi kelihatan menabrak tetangganya.

1. **Kotak ikon chip** baru (44 px + garis 3) tembus garis bawah kotak seksi MATERIALS dan
   menyentuh label-nya → diperkecil ke 32 px garis 2 di (6, 7): ikon + garis harus utuh di
   dalam `Groove` DAN di bawah `Caption`.
2. **Kartu pertama di ScrollingFrame menimpa Caption** (Caption duduk di garis atas seksi,
   AnchorPoint Y 0,5 → menjorok ±18 px ke dalam) → naikkan `UIPadding` atas list sampai
   `atas_kartu − garis_kartu > bawah_caption + garis_caption`. Terukur: Craft 8→18,
   CardList (horizontal) 8/18→16/10 — list horizontal: cek kartu + garis masih di atas
   scrollbar —, OreList 8→14.
3. **Garis header keluar panel** → header masuk 3 px (3E.5).
4. **Stiker** (NewBadge) yang menjorok −4 menimpa garis seksi → Y 0.

**Aturan:** setelah menerapkan Gaya 2 ke panel lama, jalankan pemeriksa 3E.8 di Play untuk
**setiap mode / tab** panel (contoh: Craft 4 tab, DigUpgrade mode Shovels dan Sell). Targetnya
"BERSIH" sebelum bilang selesai.

### 3E.8 Pemeriksa overflow otomatis (datamodel Client, panel sedang terbuka)

Memeriksa: keluar panel, menimpa garis / caption kotak seksi, teriris ScrollingFrame, teks
tidak muat, dan tumpang tindih di header. Isi ViewportFrame (BillboardGui di model 3D)
diabaikan. Satuan hasil = satuan desain.

```lua
local function cek(panel)
    local s = panel:FindFirstChildOfClass("UIScale") and panel:FindFirstChildOfClass("UIScale").Scale or 1
    local function tampil(o) local x = o while x and x ~= panel do if x:IsA("GuiObject") and not x.Visible then return false end x = x.Parent end return true end
    local function naik(o, kelas) local x = o.Parent while x and x ~= panel do if x:IsA(kelas) then return x end x = x.Parent end end
    local function kotak(o, garis)
        local p, z, e = o.AbsolutePosition, o.AbsoluteSize, 0
        if garis then for _, c in o:GetChildren() do if c:IsA("UIStroke") and c.Enabled and c.ApplyStrokeMode == Enum.ApplyStrokeMode.Border then e = math.max(e, c.Thickness * s) end end end
        return p.X - e, p.Y - e, p.X + z.X + e, p.Y + z.Y + e
    end
    local function digambar(o) return o.BackgroundTransparency < 1 or o:FindFirstChildOfClass("UIStroke") or o:IsA("TextLabel") or o:IsA("TextButton") or o:IsA("ViewportFrame") or o:IsA("ImageLabel") end
    local function nama(o) return (o:GetFullName():gsub(".-Panel%.", "")) end
    local hasil = {}
    local px1, py1, px2, py2 = kotak(panel)
    for _, o in panel:GetDescendants() do
        if o:IsA("GuiObject") and tampil(o) and digambar(o) and not naik(o, "ViewportFrame") and o.Name ~= "StudBg" and o.Name ~= "StudTint" then
            local x1, y1, x2, y2 = kotak(o, true)
            local sc = naik(o, "ScrollingFrame")
            if not sc then
                local d = math.max(px1 - x1, py1 - y1, x2 - px2, y2 - py2)
                if d > 0.5 then table.insert(hasil, ("KELUAR PANEL %.1f: %s"):format(d / s, nama(o))) end
            else
                local ax1, ay1, ax2, ay2 = kotak(sc)
                local bar = sc.ScrollBarThickness * s
                local d = sc.ScrollingDirection == Enum.ScrollingDirection.X and math.max(ay1 - y1, y2 - (ay2 - bar)) or math.max(ax1 - x1, x2 - (ax2 - bar))
                if d > 0.5 then table.insert(hasil, ("TERIRIS %.1f: %s"):format(d / s, nama(o))) end
                x1, y1, x2, y2 = math.max(x1, ax1), math.max(y1, ay1), math.min(x2, ax2), math.min(y2, ay2)
            end
            for _, sec in panel:GetDescendants() do
                local g = sec:FindFirstChild("Groove")
                if g and sec:IsA("Frame") and tampil(sec) and o ~= sec and not o:IsDescendantOf(sec) and not sec:IsDescendantOf(o) and not o:IsA("ScrollingFrame") and x2 > x1 and y2 > y1 then
                    local gx1, gy1, gx2, gy2 = kotak(g)
                    if x1 < gx2 + 4 * s and x2 > gx1 - 4 * s and y1 < gy2 + 4 * s and y2 > gy1 - 4 * s then
                        local d = math.max(gx1 - x1, gy1 - y1, x2 - gx2, y2 - gy2)
                        if d > 0.5 then table.insert(hasil, ("MENIMPA GARIS %s %.1f: %s"):format(sec.Name, d / s, nama(o))) end
                        local cap = sec:FindFirstChild("Caption")
                        if cap then
                            local cx1, cy1, cx2, cy2 = kotak(cap, true)
                            if x1 < cx2 and x2 > cx1 and y1 < cy2 and y2 > cy1 then table.insert(hasil, ("MENIMPA CAPTION %s: %s"):format(sec.Name, nama(o))) end
                        end
                    end
                end
            end
            if (o:IsA("TextLabel") or o:IsA("TextButton")) and o.Text ~= "" and not o.TextFits then
                table.insert(hasil, "TEKS TIDAK MUAT: " .. nama(o))
            end
        end
    end
    return #hasil == 0 and "BERSIH" or table.concat(hasil, "\n")
end
return cek(game.Players.LocalPlayer.PlayerGui.CraftGui.Panel)
```

Catatan cara membuka panel saat uji: panel kios dibuka lewat ProximityPrompt asli —
`AntiCheatApi.Grace:Invoke(player, 60)` di server, `PivotTo` karakter ke depan `Counter`, lalu
`user_keyboard_input` tekan **E** (`prompt:InputHoldBegin()` dari script TIDAK memicu
`PromptTriggered`). Tab diganti dengan `user_mouse_input` klik pada path tombol tab.

### 3E.9 Status Gaya 2

- ✅ Pet Menu (`GardenPetsGui`) — sumber gaya.
- ✅ Area Dig (2026-10-24): `DigGui`, `DigUpgradeGui` (Shovels + Sell Ores), `DigIntroGui`,
  `OreBagGui`, `CraftGui`; script `DigUpgradeClient`, `OreBagClient`, `DigIntroClient`,
  `CraftClient`. Backup `ServerStorage.Sebelum_DigUiGayaPet_2026_10_24`, doc project
  `claude/dig-ui-gaya-pet-2026-10-24.md`. Pemeriksa 3E.8: semua panel & tab BERSIH.
- Panel lain di game tetap Gaya 1 sampai Bee meminta.

## 3F. GAYA UI PILIHAN C — "Style C" Kayu Referensi (keputusan Bee 2026-10-28)

Asalnya panel **Pets** EggWar (`StarterGui.PetPanelGui`) yang dibuat mirip foto referensi Bee
(rancangan visual disetujui: *"Nah keren ini"*), lalu panel **Eggs** (`EggPanelGui`) disamakan.
Bee menjadikannya **pilihan gaya UI ke-3: Style C**. Ciri utamanya: bingkai kayu tua tebal
bersudut bulat besar, isi kayu **bertekstur** (Part Material Wood di ViewportFrame), **plakat
judul miring** yang menonjol keluar panel di kiri atas, **tombol aksi besar** yang juga
menonjol keluar di kanan atas, garis **krem** pada daftar & kartu, kartu **tanpa latar** (kayu
terlihat), ikon model **tanpa latar/kotak**, tombol warna polos bergaris **hitam**, dan teks
berwarna rarity bergaris cokelat gelap.

Beda dengan Gaya 2: Gaya 2 = papan cokelat ber-stud (Plastic) + header hijau, sudut 3, kartu
cokelat tua berbingkai dobel. Style C = kayu bertekstur, sudut besar (10–20), plakat miring,
garis krem, kartu transparan, tanpa header hijau.

### 3F.1 Kapan Style C dipakai

- Bee menyebut "Style C", "gaya C", "gaya kayu referensi", atau "seperti panel Pet/Egg
  EggWar"; ATAU
- UI itu berada di area yang sudah Style C (EggWar: panel Pets & Eggs) — panel/popup baru di
  area itu ikut Style C.
- Style C dipakai untuk **UI global**: panel daftar, grid shop, setting, music player, dialog.
  Isi panel (daftar satu kolom, grid, form) bebas; yang baku cuma bingkai, plakat, tombol X,
  palet, dan tombol (§3F.8). Kartu 3F.4 hanyalah CONTOH isi untuk panel pet/telur.
- Aturan §3E.1 tetap: satu area / satu panel tidak mencampur gaya; Pola B, font, bahasa,
  modal, cek HP, dan performa berlaku sama.

### 3F.2 Palet Style C

| Peran | Warna (RGB) |
|---|---|
| Bingkai panel | 92, 58, 36 · `Edge` 38, 24, 14 tebal 5 · sudut 20 |
| Isi kayu (`Panel.Wood`) | 150, 98, 58 · garis 70, 44, 26 tebal 3 · sudut 14 · `StudBg` berisi `StudSlab` **Material Wood** 150, 98, 58 |
| Plakat judul | 156, 102, 62 · garis 70, 42, 24 tebal 5 · sudut 16 · `StudBg` slab Wood 160, 106, 64 |
| Garis krem (daftar & kartu) | 245, 225, 190 (daftar tebal 4, kartu tebal 3) |
| Garis tombol & garis teks tombol | hitam 16, 16, 20 |
| Garis teks label kartu | cokelat gelap 28, 16, 8 · judul plakat 40, 24, 12 tebal 4 |
| Tombol hijau / biru / merah / kuning | 118, 214, 46 · 40, 166, 236 · 222, 44, 44 · 245, 190, 50 |
| Tombol non-aktif / menunggu | abu 110, 110, 124 |
| Track bar | navy 22, 28, 48 · garis 10, 12, 22 tebal 2 · sudut 6 |
| Isi bar | biru 100, 180, 255 → 40, 110, 225 (Rotation 90) · siap/selesai hijau 150, 240, 110 → 60, 190, 60 |
| Teks | rarity & nama = warna rarity proyek · KG/ukuran/status putih · status siap hijau 130, 255, 160 |

Sumber kebenarannya `PetPanelGui` (EggWar) — kalau Bee mengubahnya, ikuti itu.

### 3F.3 Struktur panel (Pola B, desain 560 × 720)

```
<Nama>Gui                ScreenGui
  Root                   ukuran desain = Panel + margin kiri 44, kanan 32, atas 46 (Attribute
                         DesainLebar/DesainTinggi) + UIScale. Tinggi Root = Panel + 52.
                         Contoh panel 516×668 → Root 592×720.
                         Posisi default TENGAH (AnchorPoint 0.5,0.5); varian samping boleh
                         (AnchorPoint 1,0.5 di tepi kanan) — tombol X tetap kanan atas
    Panel                (44, 46) 516×668, bingkai kayu tua, UICorner 20, Edge 5
      Wood               (10, 10) (1,-20, 1,-20), kayu 150,98,58, UICorner 14
        StudBg           ViewportFrame penuh berisi StudSlab (Part Material Wood) = tekstur kayu
      Header             PLAKAT (-30, -40) 236×92, Rotation -2, ZIndex 6 — menonjol keluar kiri atas
        StudBg           slab Wood 160,106,64
        Title            nama panel ("MUSIC", "SHOP") atau jumlah ("N/8"), putih, TextEdge 40,24,12 tebal 4
        Icon (opsional)  ImageLabel 40×40 di (1,-54, 0,8) — ikon panel, tanpa latar
        (tidak ada tombol tutup di plakat — tombol X ada di kanan atas Panel)
      ActionBar          OPSIONAL. Menonjol keluar di atas, DI KIRI tombol X: tepi kanannya
                         ≤ tepi kiri tombol X − 12, dihitung dari lebar Panel yang berlaku
                         (bukan angka tetap), ZIndex 6
        ActionButton     penuh, UICorner 18, Edge 5 ("Place Best" hijau / "Grow All" kuning)
        InfoLabel        Visible = false
      List               ScrollingFrame (26, 68) (1,-52, 1,-92), CreamEdge 245,225,190 tebal 4,
                         UICorner 12, UIListLayout + UIPadding (≥ garis kartu + 1, aturan 4.3)
      EmptyLabel         teks kosong di tengah list ("No pets on your plot yet.")
    (Panel) CloseButton  tombol X WAJIB di KANAN ATAS Panel — lihat §3F.8. Tab ">" di sisi
                         kiri TIDAK dipakai lagi
  Templates/Card         template kartu (Visible = false, §2)
```

- Plakat & ActionBar sengaja keluar dari kotak `Panel` — itu ciri gaya ini, BUKAN overflow.
  Tetapi keduanya harus tetap di dalam **`Root`** (ukuran desain) supaya tidak keluar layar:
  jalankan pemeriksa 3E.8 pada `Root`, dan abaikan temuan "KELUAR PANEL" untuk `Header` /
  `ActionBar` / `CloseButton` selama masih di dalam Root.
- Tekstur kayu dari ViewportFrame dirender dengan lampu viewport → sedikit lebih terang dari
  RGB-nya; itu normal.
- `screen_capture` MCP kadang TIDAK me-render 3D/ViewportFrame (dunia tampak putih polos):
  tekstur kayu & ikon model tidak terlihat di gambar uji. Itu bukan bug panel — periksa isi
  ViewportFrame (model + `CurrentCamera`) lewat `execute_luau`, dan minta Bee melihat langsung.

### 3F.4 Kartu Style C — CONTOH panel pet/telur (tinggi 180, satu kolom)

Bagian ini contoh isi untuk panel pet/telur EggWar. Panel lain cukup ikut aturan kartu umum:
latar transparan, `Edge` krem 245,225,190 tebal 3, UICorner 10, label ber-`TextEdge` cokelat gelap
28,16,8, tombol Style C (3F.5), dan ukuran teks ≥ lantai 4.6 (3F.8).

```
Card          Size (1,0, 0,180), latar TRANSPARAN (kayu terlihat), UICorner 10, Edge krem 245,225,190 tebal 3
  IconBox     (12, 8) 132×132, latar transparan (TANPA kotak/latar — keputusan Bee), View = ViewportFrame
  Buttons     (6, 128) 144×42 — menempel di bawah ikon, menimpa bagian bawahnya
    ActButton tombol 3C, UICorner 10, Edge hitam 3; Label (1,-34) + ikon Paw 26×26 di (1,-6) kanan
  SubLabel    (156, 8) 150×24 — RARITY huruf besar, warna rarity
  KgLabel     (1,-10, 0,8) 130×24, AnchorPoint X 1 — "710 KG" / "SIZE x2", putih, rata kanan
  NameLabel   (152, 32) (1,-162)×36 — nama, warna rarity
  ValueLabel  (152, 68) (1,-162)×28 — "($400K/s)" / "(Max 1.2K kg)", warna rarity/emas
  ExpBar      (166, 102) (1,-188)×30 — track navy; Fill (3,3) (pecahan,-6, 1,-6) UICorner 4 + UIGradient; ExpText di tengah
  AgeLabel    (152, 138) (1,-162)×30 — "Age: N" / "Growing..." / "Ready to hatch!"
  InfoBg, BtnBg   sisa gaya lama → Visible = false
```

- Teks label kartu: `TextEdge` 28,16,8 tebal 2 (nama 2,5), semua ber-`UITextSizeConstraint`.
- Angka singkat + satuan: kalau angka berakhir huruf (K/M/B), beri spasi → "1.00K KG" (bukan
  "1.00KKG").
- Tombol kartu per keadaan: pet = merah "Unequip"/"Pick Up"; telur = biru "Skip" → hijau
  "Hatch" saat siap → abu "Hatching..."; menunggu jawaban server → abu "...".
- Bar berjalan sendiri di client dari snapshot server (nilai + waktu `At` + laju), diperbarui
  ±4×/dtk HANYA saat panel terbuka, dan hanya mengubah `Fill.Size`/teks — tidak membangun ulang
  kartu (§4C). Contoh EggWar: `PlotPanelClient.TickPet` (EXP) dan `TickEgg` (progres tetas:
  `1 − sisa/HatchTime`, teks sisa waktu → "READY!" dengan isi hijau).

### 3F.5 Tombol Style C — struktur 3C TETAP, isinya beda

- Struktur 3C.1 tetap (TextButton putih + `Edge` + UIGradient `Sheen` + `Gloss` + `Label`).
- `Sheen` dua ujung warna sama → `ColorSequence.new(bg)` (polos). `Gloss` boleh tetap tampil.
- `Edge` hitam 16, 16, 20: tombol kartu tebal 3, tombol aksi besar tebal 5. `TextEdge` 16, 16, 20
  tebal 2,5.
- Sudut: tombol kartu 10, tombol aksi 18.
- Latar tetap putih (4.15); `setButtonText` (3C.3) tetap wajib.

```lua
-- Style C: warna polos, garis hitam
local function paint(btn, bg, text)
    local sheen = btn:FindFirstChild("Sheen")
    if sheen then sheen.Color = ColorSequence.new(bg) end
    local edge = btn:FindFirstChild("Edge")
    if edge then edge.Color = Color3.fromRGB(16, 16, 20) end
    local label = btn:FindFirstChild("Label")
    if label then
        if text then label.Text = text end
        local ts = label:FindFirstChild("TextEdge")
        if ts then ts.Color = Color3.fromRGB(16, 16, 20) end
    end
end
```

### 3F.6 Membuat panel Style C baru

- Cara tercepat & teraman: **clone `PetPanelGui` di Edit mode** (menyusun Explorer, §2), ganti
  nama, ikon plakat, teks tombol aksi, dan label template — seperti `EggPanelGui` dibuat
  (2026-10-28). Backup gui lama dulu ke `ServerStorage.Sebelum_<Nama>_<tanggal>`.
- Proyek yang belum punya `PetPanelGui`: susun struktur 3F.3/3F.4 dengan angka di atas.
- Script klien: jalur `build` (hanya saat isi berubah, kunci id) dan `tick/update` (bar & teks)
  terpisah (§4C); ikon ViewportFrame diisi bertahap.
- Uji di Play dengan data sungguhan (mis. alat uji Studio memberi item lalu menaruhnya),
  klik tombol kartu lewat `user_mouse_input` dengan `instance_path` (koordinat x/y bisa meleset).

### 3F.8 Style C untuk UI global — aturan wajib (keputusan Bee 2026-12-01)

Kejadian: panel Music di place Desa (2026-12-01) dibuat Style C di tengah layar dengan tab tutup
di kiri tengah, lalu Bee tanya "kenapa tombol Close di samping kiri tengah?". Pola tab ">" asli
cuma masuk akal untuk panel samping. Bee memutuskan: Style C dipakai untuk UI global, tombol
Close di kanan atas.

1. **Tombol X kanan atas, selalu tampil.** `CloseButton` anak `Panel`, AnchorPoint (0.5, 0.5),
   Position (1, -6, 0, 6) — menonjol keluar pojok kanan atas Panel. Ukuran 64×64 desain,
   tombol Style C (3F.5) warna merah 222,44,44, `Edge` hitam 16,16,20 tebal 5, UICorner 16,
   `Label` "X" putih, TextEdge hitam tebal 2.5, ZIndex 8. Hit box ≥ 44 px di layar terkecil.
   Tab ">" kiri dan `CloseButton Visible=false` di plakat TIDAK dipakai.
2. **Root punya margin kanan 32** supaya X yang menonjol tetap di dalam Root (tidak keluar
   layar). Margin kiri 44 & atas 46 tetap untuk plakat.
3. **ActionBar opsional dan tidak boleh menabrak X**: tepi kanannya ≤ tepi kiri tombol X − 12,
   dihitung dari lebar Panel yang berlaku. Lebar panel TIDAK dibatasi angka tetap.
   Kalau tidak muat, taruh tombol aksi di dalam isi panel (bawah).
4. **Posisi default tengah layar** (AnchorPoint 0.5,0.5 di 0.5,0.5). Varian panel samping
   (AnchorPoint 1,0.5 di tepi kanan) hanya kalau Bee memintanya — tombol X tetap kanan atas.
5. **Ukuran desain dari Attribute** (`DesainLebar`/`DesainTinggi` di Root), bukan angka tetap
   560×720. Proyek yang punya patokan frame utama (§3B) memakai patokan itu.
5b. **UI SELALU ikut ukuran layar — tanpa atap skala** (keputusan Bee 2026-12-02: "UI itu
   mengikuti ukuran layar, di layar ukuran berapa pun akan selalu scale"). Ini MENGGANTIKAN
   `math.min(..., 1)` / "jangan pernah > 1" di Pola B untuk semua UI Style C dan HUD di
   proyek Style C:
   - Panel: `s = max(min(vp.X·MarginLebar/DW, vp.Y·MarginTinggi/DH), SkalaMinimum)`,
     tanpa batas atas (Attribute `SkalaAtap` default 99).
   - HUD tepi layar: `clamp(min(PecahanLebar·vp.X/DW, PecahanTinggi·vp.Y/DH), SkalaLantai, SkalaAtap=99)`.
     Setel `PecahanLebar = DW / 1939` dan `PecahanTinggi = DH / 1032` (layar PC acuan), supaya di
     PC 1080p skalanya 1 dan di layar lebih besar ikut membesar. `SkalaLantai` = 12 / teks desain
     terkecil (teks 26 → 0,47) supaya di HP teks tetap ≥ 12 px.
   - Pengecualian: tombol di DALAM topbar Roblox (mis. MUSIC) tetap mengikuti tinggi topbar.
5c. **Tas/inventory = grid transparan yang menyambung dengan hotbar, gaya Grow a Garden**
   (keputusan Bee 2026-12-02). BUKAN panel kayu Style C:
   - Dibuat DI DALAM `HotbarGui.Bar` (frame `Inventory`), jadi skalanya otomatis sama dengan
     hotbar. Lebar = 9 slot (9×84 + 8×8 = 820 desain), kiri = slot 1, kanan = slot 9.
   - Latar milik tas SENDIRI: **hitam transparan** (`Inventory` 0,0,0 @0,5, sudut 12, tanpa
     garis) — BUKAN cokelat (Bee: "coklat gini jelek banget"). Sel & slot hotbar abu gelap
     38,38,42 @0,3 dengan garis abu terang 205,205,212. TIDAK menutupi hotbar. **Wajib ada jarak bersih tas → hotbar** (keputusan Bee 2026-12-02, "misal 2px
     atau 1px"): bawah tas = atas slot − garis slot paling tebal (4, saat dipegang) − jarak
     (Attribute `Jarak` = 2). Ukur jarak dari tepi GARIS slot, bukan dari kotak slot.
   - Isi: `ScrollingFrame` + `UIGridLayout` 9 kolom — sel = salinan template slot hotbar
     (`InvSlot`, tanpa nomor tombol). **Ukuran sel TIDAK diubah** untuk menampung teks.
     Isi sel (keputusan Bee 2026-12-02):
     - Selalu tampil **nama** (`NameLabel`): bawah sel, menimpa ikon, putih garis hitam,
       maks 2 baris, maks 26. Bibit = nama tanamannya saja (tanpa "Seed"), buah = nama buah,
       alat = nama alat. Bibit/alat juga punya jumlah kecil "xN" di pojok kanan atas.
     - **Buah dipilih/dipegang** → nama disembunyikan, tampil detail: mutasi terkuat di
       atas (`MutLabel`, warna mutasi, "+N" bila lebih dari satu) dan berat di bawah
       (`KgLabel`, "1.28kg"). Teks diisi sekali saat sel dibuat; yang berganti hanya Visible.
     - Setiap hasil panen = satu sel (berat & mutasi masing-masing), bukan dikelompokkan.
     - Terukur (place Desa, 160 nama): 148 muat 2 baris di 26; 12 nama panjang mengecil
       (terkecil Star Gooseberry ± 10 px di HP) — diterima Bee. Patuhi 4.3 & 4.5: ScrollingFrame diberi
     `UIPadding` ≥ garis sel + 1 (kiri/kanan 9, atas/bawah 6) dan sel dihitung pas, bukan
     dijepit: 9×82 + 8×8 + 9 + 9 = 820. Scrollbar (tebal 6) duduk di padding kanan.
     Layout `VerticalAlignment = Top`, `HorizontalAlignment = Left` (4.4). Garis sel: krem
     biasa, warna mutasi untuk hasil panen bermutasi, hijau tebal 4 saat dipegang.
   - Uji: pemeriksa 3E.8 pada `Inventory` (target BERSIH) + ukur jarak bersih ke garis slot
     (target = `Jarak`) + lebar tas = lebar slot 1..9.
   - **Urutan barang = satu daftar untuk hotbar + tas** (keputusan Bee 2026-12-02): slot 1
     = Shovel (tetap). SETIAP barang yang masuk (bibit, alat, buah) masuk ke **slot 2**; isi
     slot 2 bergeser ke 3, dst. Bibit/alat yang jumlahnya bertambah (beli lagi) ikut naik ke
     slot 2. Barang ke-10 dst ada di tas. Buah juga bisa di hotbar (sel menampilkan berat,
     garis warna mutasi). Saat join, isi tersimpan disusun urutan bawaan (Shovel, alat,
     bibit, buah); barang yang hilang dibuang dari urutan setelah jeda 2 dtk (respawn tidak
     mengacak urutan).
   - Isi tas = barang ke-10 dst dari urutan itu. Baris atas:
     `SearchBox` (hitam transparan, tulisan & placeholder putih garis hitam — satu UIStroke
     per objek, jadi garis kotak diganti garis huruf), `InfoLabel` putih garis hitam, toggle
     `SortButton` (tanpa latar). InfoLabel default hanya "N/Max" — **tanpa nilai/Worth
     Cian**; saat kursor di atas sel: nama lengkap + mutasi + berat ("Shocked Mango
     [1.28kg]"), saat memegang: "Holding …".
   - Tinggi = jumlah baris isi (`BarisMin`..baris yang muat di bawah HUD atas, maks
     `BarisMaks`). Dibuka/ditutup tombol BAG di **topbar Roblox, kiri tombol MUSIC** (gaya
     sama dengan MUSIC: latar hitam transparan + corner, ikon tas bawaan Roblox
     `rbxasset://textures/ui/TopBar/inventoryOn.png` putih, label "BAG") dan tombol `;
     `HeldLabel` hotbar disembunyikan saat tas terbuka.
   - Hotbar selalu menampilkan 9 slot (slot kosong tetap tampil) supaya lebarnya tetap.
   - Contoh: `HotbarGui.Bar.Inventory` place Desa (KebunClient v3).
5d. **Panel tengah tidak menutupi HUD**: kalau ada baris HUD atas & hotbar, panel diskalakan
   agar muat di antara keduanya dan ditaruh di tengah celah itu; kalau hasilnya membuat teks
   < 12 px (layar HP), kembali ke 94% layar.
6. **Teks minimal**: setiap teks wajib ≥ lantai 4.6 = `0,0355 × sisi desain terpanjang`
   (Root 720 → teks desain ≥ 26). Kejadian Music Desa: teks 24 desain → 9,5 px di 640×360.
   Kalau tidak muat, pakai tuas 4.6 (perbesar kotak / pendekkan teks) dan laporkan ke Bee.
7. **Isi panel bebas** (daftar, grid, form, kontrol), tetap dengan garis krem, kartu transparan,
   tombol Style C, dan aturan umum skill ini (Pola B, modal §3B.2 + ExclusivePanels, cek HP, §4C).
8. **Pemeriksa 3E.8** dijalankan pada `Root`; `Header`, `ActionBar`, `CloseButton` boleh keluar
   `Panel` tapi harus di dalam Root. Tambahan cek: X tidak tumpang tindih ActionBar/plakat.

### 3F.7 Status Style C

- ✅ EggWar (2026-10-28): `PetPanelGui` (sumber gaya) dan `EggPanelGui`; script
  `PlotPanelClient` (`TickPet`, cabang kayu `TickEgg`). Backup
  `ServerStorage.Sebelum_PetPanelKayu_2026_10_28`, doc project
  `claude/eggwar-panel-pet-kayu-exp-age.md`. Uji Play: daftar, bar EXP & tetas, Skip → Hatch
  berjalan, console bersih.
- Panel lain tetap gaya masing-masing sampai Bee meminta.

## 4. Dua puluh jebakan yang SUDAH pernah kejadian (jangan diulang)

Semua di bawah ini pernah benar-benar terjadi di proyek Tank Defense dan Gangsing Fight,
dan sudah diukur. Baca bagian ini sebelum bilang UI-nya selesai.

### 4.1 `UIAspectRatioConstraint` 1:1 di panel = lebar ikut TINGGI layar

ARC dengan `AspectRatio = 1` dan `DominantAxis = Width` memaksa tinggi = lebar. Di layar
640×360, tinggi maksimal 288px sehingga **lebarnya ikut jadi 288px**, padahal di PC 740px.
Terukur: baris chip menyempit 623px → 236px, chip yang muat turun dari 5 jadi 2.

**Aturan:** ARC di panel hanya boleh kalau rasionya memang rasio desain sebenarnya, dan
panel itu TIDAK memakai ukuran desain tetap. Kalau mau tampilan identik, pakai Pola B.

### 4.2 `UICorner` dan `UIStroke` TIDAK ikut mengecil (kecuali dengan UIScale)

Keduanya bersatuan piksel tetap. Sudut 24px di panel 740px = 3,2% lebar; di panel 288px
angka yang sama jadi **8,3%** — makanya sudut terlihat jauh lebih bulat dan garis terlihat
jauh lebih tebal di HP. Ini bukan bug Roblox, ini konsekuensi satuan.

**Fakta yang sudah diuji langsung:** `UIScale` **ikut menskalakan** `UICorner` dan
`UIStroke`; `UIAspectRatioConstraint` **tidak**. Jadi kalau keluhannya "di HP sudutnya
lebih bulat / garisnya lebih tebal", jawabannya UIScale (Pola B), bukan ARC.

### 4.3 `ScrollingFrame` selalu memotong — stroke `Border` di tepi pasti teriris

`ScrollingFrame` memotong isinya tepat di tepi kotaknya, sedangkan `UIStroke` dengan
`ApplyStrokeMode = Border` digambar **di luar** kotak elemennya. Item pertama yang menempel
di tepi kiri kehilangan garisnya:

```
item pertama kiri = 648.1 | batas klip = 648.1
→ stroke 3px keluar 3.0px DI LUAR area klip ⟶ teriris
```

**Aturan:** setiap `ScrollingFrame` yang isinya punya `UIStroke` mode Border wajib diberi
`UIPadding` minimal setebal stroke + 1px di keempat sisinya.

### 4.4 `VerticalAlignment = Center` di layout dalam ScrollingFrame = isi keluar lewat ATAS

`UIListLayout`/`UIGridLayout` memusatkan isinya terhadap **kanvas**, bukan jendela. Begitu
kanvas lebih tinggi daripada jendela (isi membungkus ke baris kedua), separuh selisihnya
keluar lewat atas dan tergambar menimpa elemen di atasnya.
Terukur: baris di y 496–533, tapi isinya di y 476–512 — menimpa judul kartu.

**Aturan:** di dalam `ScrollingFrame` ber-`AutomaticCanvasSize`, pakai
`VerticalAlignment = Top` (dan `HorizontalAlignment = Left`). Kalau mau isinya terlihat
di tengah, atur tinggi cell-nya supaya pas mengisi jendela — bukan lewat alignment.

### 4.5 Menjepit ukuran cell tanpa mengurangi jumlah kolom = pasti meluber

Pola yang salah:

```lua
local cell = math.clamp(usable / columns, MIN_CELL, MAX_CELL)  -- SALAH
```

Kalau `usable / columns` jatuh di bawah `MIN_CELL`, clamp **menaikkannya kembali**, sehingga
`kolom × cell` jadi lebih lebar daripada wadahnya dan item terakhir menembus bingkai.

**Aturan:** turunkan dulu jumlah kolom sampai cell-nya benar-benar muat, baru hitung lebarnya.
Pakai `math.floor`, jangan pembulatan ke atas — 1px pun cukup untuk memicu baris meluber.

```lua
while columns > 1 and (usable - PAD * (columns - 1)) / columns < MIN_CELL do
    columns -= 1
end
local cell = math.floor((usable - PAD * (columns - 1)) / columns)
```

### 4.6 Teks yang menyusut itu juga bentuk "overflow"

Bentuk kegagalan yang paling sering di UI Roblox bukan elemen keluar bingkai, tapi
**teks yang mengecil sampai tidak berguna**. `TextScaled` menyesuaikan LEBAR juga, bukan
cuma tinggi — nama 19 karakter di kartu 99px pernah menyusut jadi **8 piksel**.

**Aturan:**

- Setiap `TextLabel`/`TextButton`/`TextBox` wajib punya `UITextSizeConstraint` dengan
  `MaxTextSize` yang masuk akal.
- Kalau di layar sempit teksnya tetap tidak terbaca, **sembunyikan teksnya dan sisakan
  ikonnya** (mode ringkas), jangan biarkan teks 8px.
- `TextTruncate` tidak berfungsi bareng `TextScaled` — potong teksnya di string kalau perlu.

**Target minimalnya bisa dihitung, tidak perlu ditebak.** Layar Roblox terkecil punya sisi
pendek 360px; dengan margin 0,94 itu jadi 338px. Untuk panel Pola B "muat di layar":

```
skala_terkecil      = 338 / max(DW, DH)
teks_desain_minimal = 12 / skala_terkecil = 0,0355 x max(DW, DH)
```

Panel desain 660 → tiap teks minimal **23,4**. Panel desain 720 → minimal **25,6**.
Perhatikan: yang menentukan adalah **sisi desain TERPANJANG**. Melebarkan panel supaya teks
"lebih lega" justru menaikkan syarat minimal ini — sering malah memperburuk.

**Kalau syaratnya tidak tercapai, ada tiga tuas — dan cuma tiga:**

1. **perbesar kotak teksnya** (tinggi baris naik → baris yang kelihatan sekaligus berkurang),
2. **pendekkan teksnya** (`34.00%` → `34%`, `"  ·  "` → `" · "`, `Start Wave` → `START`),
3. terima teks kecil — tapi **sebutkan ke Bee**, jangan diam-diam.

Tuas 1 dan 2 biasanya dipakai bersamaan. Laporkan konsekuensinya (mis. "baris yang kelihatan
sekaligus turun dari 3,7 ke 2,7") supaya Bee yang memutuskan.

**Mengukur langit-langitnya: JANGAN baca `label.TextSize`.** Dengan `TextScaled = true`
nilainya tetap `8` dan menyesatkan. Ukuran render yang sebenarnya =
`min(MaxTextSize, langit-langit muat)`, dan langit-langitnya dihitung begini:

```lua
local p = Instance.new("GetTextBoundsParams")
p.Text  = label.Text
p.Size  = kandidat                                    -- coba 6..60
p.Font  = label.FontFace
p.Width = label.TextWrapped and lebarDesain or math.huge
local b = game:GetService("TextService"):GetTextBoundsAsync(p)
-- muat kalau b.Y <= tinggiDesain (dan b.X <= lebarDesain kalau tidak di-wrap)
```

Ukuran desain = `AbsoluteSize / UIScale.Scale`, dikurangi `UIPadding` elemen itu.

### 4.7 Ikon dari Frame bertumpuk paling parah rusaknya di layar kecil

Ini 4.2 versi ekstrem, dan sudah kejadian di tombol INDEX. Ikon buku dirakit dari
`IndexButton` (stroke 4px) → `BookBack` (3px) → `PageLeft`/`PageRight` (2px) → 3 garis tipis.

| | Layar 1920 | Layar 640 |
|---|---|---|
| Tombol | 73,9 px | 24,6 px |
| Lebar halaman buku | 20,8 px | 6,9 px |
| Stroke 2px terhadap lebar halaman | 9,6% | **29%** |
| Tebal garis halaman | 2,98 px | **0,50 px** |

Di halaman selebar 6,9px, stroke 2px kiri + 2px kanan memakan 4px — sisanya cuma ~3px, jadi
halaman terbaca sebagai **blok putih padat**, dan garis-garisnya hilang. Ikonnya jadi gumpalan.

**Aturan:** elemen kecil yang gambarnya dirakit dari Frame bertingkat **WAJIB Pola B**.
Ukuran desainnya diambil dari ukuran render di layar besar, dan skalanya disamakan dengan
tombol tetangganya supaya barisnya tidak bergeser.

### 4.8 Satu piksel itu lantai — ada batas detail yang bisa digambar

Bahkan setelah Pola B dipakai, layar tidak bisa menggambar kurang dari satu piksel. Di ikon
INDEX pada layar 640: stroke jadi 0,67px dan garis halaman 0,99px — perbandingannya sudah
benar, tapi detailnya tetap melembut.

**Aturan — hitung anggaran detail sebelum mendesain ikon:**

```
detail_terkecil_di_ukuran_desain × skala_terkecil  ≥  1 piksel
```

Kalau tidak memenuhi, ikonnya **terlalu detail** untuk ukuran itu. Pilihannya:

1. perbesar elemennya (tapi cek jangan sampai jadi lebih besar dari tombol tetangganya), atau
2. **sederhanakan ikon di bawah ambang skala** — sembunyikan garis/stroke halus saat
   `UIScale.Scale` di bawah ~0,5 sehingga yang tersisa siluet yang bersih.

Jangan diam-diam membiarkan detail sub-piksel lalu bilang "sudah beres" — sebutkan batasnya
ke Bee dan tawarkan dua pilihan di atas.

### 4.9 Instance LAMA bisa membawa geseran yang tidak kelihatan di properti mana pun

Waktu `MonetizationShopUI.ShopFrame` dibangun ulang, instance lamanya dipakai lagi: semua
anaknya dibuang, propertinya diset ulang, isinya dirakit dari nol. Hasilnya **semua anaknya
tergeser 8px ke kanan-bawah**, padahal:

- tidak ada `UIPadding` di sana (dicek `GetChildren` **dan** `GetDescendants`),
- `BorderSizePixel = 0`, `AutomaticSize = None`, `Rotation = 0`, `AnchorPoint` benar,
- `Frame` **baru** dengan properti identik di `ScreenGui` yang sama: geseran **0**,
- panel lain yang dibangun dengan cara sama persis: geseran **0**,
- geserannya **ikut ter-clone** — jadi itu sifat instance-nya, bukan lingkungannya.

Tidak ada properti yang bisa menjelaskannya, dan mencarinya menghabiskan waktu lama.

**Aturan: kalau sebuah panel lama dibangun ulang TOTAL, jangan pakai ulang instance-nya.**

```lua
local baru = Instance.new("Frame")
baru.Name = "Sementara"
-- salin properti yang memang mau dipertahankan
for _, c in ipairs(lama:GetChildren()) do c.Parent = baru end  -- pindahkan yang masih dipakai
baru.Parent = lama.Parent
lama:Destroy()
baru.Name = "NamaAsli"      -- namanya baru diambil SETELAH yang lama dibuang
```

Membersihkan anak-anaknya saja **tidak cukup**.

### 4.10 Ukuran anak: pakai relatif (`1, -n`), bukan offset tetap hasil hitungan tangan

`Body` sempat diberi `UDim2.fromOffset(608, 588)` — hasil hitung tangan dari 620−12 dan
600−12. Angka itu benar hari itu saja: begitu ukuran desain panelnya diubah, `Body` diam di
tempat dan panelnya bocor. Pakai `UDim2.new(1, -12, 1, -12)` supaya ikut sendiri.

Berlaku juga untuk pembagian tinggi rata di dalam holder ber-`UIPadding`
(lihat kasus tombol rank "Emporium" yang ketutup separuh): `Scale = 1` dihitung dari
`AbsoluteSize` holder, **padahal ruang isinya sudah dipotong padding**. Jatah padding harus
ikut dibagi:

```lua
button.Size = UDim2.new(1, 0, 1 / count, -(jarakLayout * (count - 1) + padAtas + padBawah) / count)
```

### 4.11 `Camera.ViewportSize` BUKAN ruang yang bisa dipakai UI — pakai `screenGui.AbsoluteSize`

Kejadian di `InventoryPanel` (2026-08-25). Panel sudah benar Pola B, rasionya sudah terkunci
1,5128 di semua layar, tapi Bee lapor **"bagian bawahnya masih terpotong"**.

Sebabnya: `ScreenGui` itu `IgnoreGuiInset = false` dengan `ScreenInsets = CoreUISafeInsets`,
jadi tinggi yang benar-benar bisa dipakai anak-anaknya LEBIH PENDEK daripada layar. Terukur:

```
Camera.ViewportSize    = 1919 x 1080
ScreenGui.AbsoluteSize = 1919 x 1022     <- selisih 58 px dimakan bar CoreUI
```

Penggeraknya membagi tinggi VIEWPORT, jadi panel dihitung boleh setinggi `0,90 × 1080 = 972`
padahal ruang yang ada cuma 1022 dikurangi margin:

| Layar | Panel | Ruang ScreenGui | Sisa (atas + bawah) |
|---|---|---|---|
| 1610×811 | 730 px | 753 px | +23 px |
| 1280×720 | 648 px | 662 px | +14 px |
| 1024×600 | 540 px | 542 px | +2 px |
| 640×360 | 324 px | 302 px | **−22 px, terpotong** |

Sisa itu masih **dibagi dua** (atas dan bawah), lalu `UIStroke` mode `Border` digambar di LUAR
kotaknya — jadi "+23 px" sebenarnya cuma 11 px per sisi dan tepi bawahnya tetap teriris.

**Kenapa ini berbahaya:** di jendela penuh 1920×1080 selisih 58 px masih tertutup sisa margin,
jadi pengukuran di layar besar **LOLOS** dan bug-nya baru muncul di jendela yang lebih pendek.
Mengukur cuma di satu ukuran layar tidak akan pernah menangkap ini.

**Aturan:**

- Semua penggerak `UIScale` membaca **`screenGui.AbsoluteSize`**, bukan `Camera.ViewportSize`.
  `ViewportSize` boleh dipakai hanya sebagai cadangan kalau `AbsoluteSize` masih 0.
- Sinyalnya juga dari sana: **`screenGui:GetPropertyChangedSignal("AbsoluteSize")`**.
  Itu ikut berubah saat layar diputar, jendela di-resize, DAN saat inset CoreUI berubah
  (chat dibuka/ditutup, top bar muncul) — tiga hal yang sinyal `ViewportSize` saja tidak
  selalu menangkap semuanya.
- Waktu verifikasi (bagian 6), ukur sisa ruangnya terhadap `screenGui.AbsoluteSize`, bukan
  terhadap viewport. Setelah perbaikan angkanya jadi +242 / +75 / +74 / +30 px — aman di
  semua ukuran uji.
- Ini berlaku juga untuk `IgnoreGuiInset = true`: di situ `AbsoluteSize` biasanya sama dengan
  viewport, tapi safe-area HP berponi tetap bisa memotong sisi kiri/kanan. Membaca
  `AbsoluteSize` benar di kedua kasus, jadi tidak ada alasan memakai `ViewportSize`.

### 4.12 Pola B mengunci susunan — layar kecil kehilangan tuas "tukar kolom dengan ukuran"

Konsekuensi yang harus DISEBUTKAN ke Bee sebelum memindahkan panel berisi daftar ke Pola B,
bukan ditemukan belakangan.

Di Pola A, jumlah kolom dihitung dari `AbsoluteSize`, jadi di layar sempit grid otomatis turun
jadi 2–3 kolom dan **kartunya tetap besar**. Begitu pindah ke Pola B, jumlah kolom jadi tetap
(itu memang tujuannya), sehingga kartu ikut mengecil bersama layar. Terukur di `InventoryPanel`:
kartu 127 px desain = 10,76% lebar panel, jadi di layar 640×360 lebarnya cuma **53 px** — dan
teks di dalamnya jatuh ke 8–9 px.

Perhitungannya bisa dilakukan di depan, tidak perlu ditebak:

```
lebar_kartu_render = (cell_desain / DW) x lebar_panel_render
teks_render        = teks_desain x skala_terkecil
```

Kalau `teks_render < 12`, cell desainnya harus dibesarkan `12 / teks_render` kali — dan jumlah
kolom di PC ikut turun sebanyak itu. Di kasus `InventoryPanel`: butuh cell 118 → ~167, kolom
di PC 6 → 4.

**Aturan:** sebelum memindahkan panel berisi grid/daftar ke Pola B, hitung dulu ukuran teks
kartu di layar terkecil, lalu **tawarkan dua pilihan ke Bee**: (a) perbesar cell desain dan
terima kolom di PC berkurang, atau (b) terima teks kecil di HP. Jangan pilih sendiri, dan
jangan sampai Bee baru tahu setelah panelnya jadi.

### 4.13 `MaxTextSize` adalah angka SATUAN DESAIN begitu elemennya Pola B

Di `InventoryPanel`, 28 dari 30 teks ternyata ditahan oleh `MaxTextSize`, **bukan** oleh
kotaknya — kotaknya masih punya sisa. Contoh: `NameLabel` kotak 117×22 desain sanggup ukuran
22, tapi `MaxTextSize` dikunci 20; `WeightLabel` kotak sanggup 17, dikunci 11.

Angka-angka rendah itu dulu masuk akal di Pola A sebagai "jaga-jaga untuk layar kecil". Di
Pola B alasannya hilang: `UIScale` yang mengurus layar kecil, dan `MaxTextSize` cuma menahan
teks di bawah kemampuan kotaknya sendiri.

**Aturan:** setelah memindahkan panel ke Pola B, ukur ulang langit-langit kotak tiap teks
(`GetTextBoundsAsync`, lihat 4.6) dan naikkan `MaxTextSize` ke `min(langit_langit_kotak,
12 / skala_terkecil)`. Laporkan mana saja yang naik — tampilan di PC memang ikut berubah
(teksnya lebih besar), dan Bee harus tahu itu sebelum melihatnya sendiri.

### 4.14 Dua `ScreenGui` dengan `IgnoreGuiInset` berbeda = titik nol berbeda

Kejadian di tombol gerigi SETTING (2026-08-26). Tombolnya dipindah supaya tidak menumpuk di
strip CoreUI, caranya `SettingsUI.IgnoreGuiInset` diubah `true` → `false`. Hasilnya Bee lapor
**"kok jadi turun ke bawah posisi button setting-nya?"** — geriginya turun 58 px sendirian,
padahal `Position`-nya tidak disentuh sama sekali.

Sebabnya: `IgnoreGuiInset` menentukan **di mana titik nol** anak-anak ScreenGui itu.

| ScreenGui | IgnoreGuiInset | titik nol Y | tombol di `Position.Y = {0, 10}` mendarat di |
|---|---|---|---|
| baris SHOP/HOME/CRAFT/UPGRADE | `true` | tepi atas layar sejati | layar Y **10** |
| SettingsUI sesudah diubah | `false` | bawah strip CoreUI (58 px) | layar Y **68** |

Angka `Position` yang SAMA PERSIS mendarat 58 px berbeda. Tidak ada satu pun properti di
tombolnya yang berubah — jadi kalau yang diperiksa cuma properti tombol, penyebabnya tidak
akan pernah ketemu.

**Kenapa ini mudah terlewat:** `AbsolutePosition` dilaporkan relatif terhadap titik nol
ScreenGui-nya masing-masing, jadi angkanya **tidak bisa dibandingkan langsung antar-ScreenGui**.
Di kasus ini `SettingsUI.AbsolutePosition = (0, -58)` dan sempat terbaca sebagai "tombolnya
keluar layar 48 px" — kesimpulan yang SALAH, posisinya di layar baik-baik saja. Untuk
membandingkan dua elemen dari ScreenGui berbeda, konversi dulu ke koordinat layar:

```lua
local inset  = workspace.CurrentCamera.ViewportSize.Y - screenGui.AbsoluteSize.Y
local layarY = elemen.AbsolutePosition.Y - screenGui.AbsolutePosition.Y + inset
```

**Aturan:**

- Sebelum menyejajarkan elemen dengan elemen di ScreenGui LAIN, **samakan dulu
  `IgnoreGuiInset` dan `ScreenInsets` keduanya.** Selama masih beda, menyamakan `Position`
  itu percuma.
- Jangan pernah membandingkan `AbsolutePosition` mentah antar-ScreenGui. Konversi ke
  koordinat layar dulu (rumus di atas), dan sebutkan angka insetnya ke Bee.
- Mengubah `IgnoreGuiInset` sebuah ScreenGui itu perubahan **TATA LETAK**, bukan sekadar
  setelan aman/tidak aman. Kalau diubah, SEMUA anaknya ikut bergeser sebesar inset — ukur
  ulang posisinya, jangan dianggap tidak terpengaruh.

### 4.14b Tengah atas layar: `IgnoreGuiInset = true`, dan pembaca cadangannya dikoreksi

Kejadian di Steal An Fruit (2026-09-24). Bar HOME/SELL di tengah atas memakai
`TravelGui.IgnoreGuiInset = false`, jadi dia duduk 10 px DI BAWAH strip CoreUI (58 px).
Di PC tidak terasa; di HP Bee lapor **"tombol HOME dan SELL terlalu ke bawah"** — padahal
top bar Roblox hanya menempati POJOK KIRI, dan tengah atas layar kosong.

**Aturan:**

- HUD di **tengah atas** (dan tengah bawah) memakai `IgnoreGuiInset = true` supaya sejajar
  baris ikon Roblox, bukan di bawahnya. Kiri atas (chat) dan kanan atas (daftar pemain)
  tetap `false` — di sana insetnya memang melindungi (4.18).
- Elemen lain yang **menurunkan diri** di bawah HUD itu (toast, notice, teks tutorial)
  biasanya masih di gui ber-inset. Angka cadangan yang ditulis (`CadanganAtas`) harus
  dikurangi tinggi inset dulu, dijepit ≥ 0:
  ```lua
  local inset = gui.IgnoreGuiInset and GuiService:GetGuiInset().Y or 0
  gui:SetAttribute("CadanganAtas", math.max(math.ceil(margin + tinggi + jarak - inset), 0))
  ```
- Mengubah `IgnoreGuiInset` = perubahan tata letak (4.14): ukur ulang posisi bar DAN semua
  pembaca cadangannya di 4 layar uji. Terukur di 831×406 HP: bar di 10–40 px dari tepi
  layar sejati, tidak bertabrakan dengan top bar (top bar di x 130–540 dari 2000 px, bar di
  tengah).

### 4.15 `UIGradient` MENGALIKAN warnanya dengan `BackgroundColor3`

Kejadian di percobaan pertama gaya tombol baru (2026-08-28). Gradasi dipasang dengan warna
yang lebih TERANG dari warna dasar, tapi hasilnya semua tombol malah jadi **lebih gelap**
daripada sebelum digayakan — dan sekilas terlihat seperti "gradasinya tidak jalan".

Sebabnya: `UIGradient` bukan mengganti warna latar, dia **mengalikannya**.

```
warna_render = BackgroundColor3 × warna_gradient
```

Latar hijau (142,203,78) dikali gradasi hijau muda = hijau tua. Dua warna dikalikan selalu
menghasilkan yang lebih gelap dari keduanya, kecuali salah satunya putih.

**Aturan:** begitu sebuah elemen memakai `UIGradient` untuk warnanya, `BackgroundColor3`
elemen itu **wajib putih** `Color3.new(1, 1, 1)`, dan warna sebenarnya hidup di
`ColorSequence`. Konsekuensi lanjutannya: setiap script lama yang mewarnai elemen itu lewat
`BackgroundColor3` harus diubah supaya menulis ke `UIGradient.Color` — kalau tidak,
pewarnaan pertama dari script akan langsung mematikan gradasinya (lihat 3C.3).

Ini juga berlaku untuk `UIGradient.Transparency`: nilainya digabung dengan
`BackgroundTransparency` elemen, bukan menggantikan.

### 4.16 Satu objek cuma boleh punya SATU `UIStroke`

`UIStroke` kedua di objek yang sama tidak error dan tidak hilang dari Explorer — dia cuma
**tidak tergambar**. Jadi "tombol dengan garis tepi DAN teks ber-outline" mustahil dibuat
di satu `TextButton`.

Pemisahannya: garis tepi (`ApplyStrokeMode = Border`) tinggal di tombol, teks turun ke anak
`TextLabel` yang punya stroke sendiri (`ApplyStrokeMode = Contextual` — pada objek teks,
Contextual menggarisi HURUFNYA, bukan kotaknya).

Anak yang menutupi tombol itu aman selama `Active = false`: Roblox tidak mengirim input ke
GuiObject non-tombol yang tidak Active, jadi klik tembus ke tombol di bawahnya. Verifikasi
dengan `playerGui:GetGuiObjectsAtPosition(x, y)` — kalau tombolnya masih muncul di daftar
dan semua yang di atasnya `Active = false`, kliknya aman.

### 4.16b Sisi sebaliknya: Frame yang bisa diklik BOCOR ke Backdrop di belakangnya

Kejadian di Auto Roll Settings (2026-08-28). Baris daftar tank memakai `Frame` + `InputBegan`.
Frame tidak menelan klik, dan di belakang panel ada `Backdrop` — TextButton selebar layar
dengan `MouseButton1Click -> tutup`. Hasilnya: **tiap kali pemain memilih tujuan auto-feed,
panelnya ikut tertutup.** Gejalanya sama sekali tidak terlihat seperti masalah input.

Cakupannya selalu lebih luas daripada yang dilaporkan: pola ini membuat klik di area kosong
panel mana pun — termasuk baris daftar yang cuma tampilan — ikut menutup panel.

**DUA lapis, pasang dua-duanya:**

1. **Elemen yang bisa diklik harus GuiButton sungguhan**, bukan Frame + `InputBegan`.
   Kalau strukturnya tidak boleh berubah, tambahkan tombol transparan selebar baris:
   ```lua
   -- di template, dibuat manual di Explorer
   Hit = TextButton, Size (1,1), BackgroundTransparency 1, Text "",
         AutoButtonColor false, ZIndex tinggi, Active true
   ```
   GuiButton SELALU menelan kliknya sendiri — jalur bocornya tertutup di sumbernya.

2. **Backdrop memeriksa posisi klik.** Jaring pengaman lapis kedua, tetap dipasang walau
   lapis 1 sudah ada: setiap elemen baru yang lupa dibuat menelan klik akan menghidupkan
   bug ini lagi.
   ```lua
   backdrop.MouseButton1Click:Connect(function(x, y)
       if panel.Visible and typeof(x) == "number" then
           -- x,y = koordinat LAYAR SEJATI; AbsolutePosition = ruang ScreenGui (aturan 4.14)
           local inset = screenGui.IgnoreGuiInset and 0 or GuiService:GetGuiInset().Y
           local p1, p2 = panel.AbsolutePosition, panel.AbsolutePosition + panel.AbsoluteSize
           if x >= p1.X and x <= p2.X and (y - inset) >= p1.Y and (y - inset) <= p2.Y then
               return -- klik ini MILIK panel
           end
       end
       tutup()
   end)
   ```
   Kalau rumusnya salah, akibat terburuknya cuma kembali ke perilaku lama (menutup) — bukan
   panel yang tidak bisa ditutup. Itu arah gagal yang benar.

**Mengandalkan `Active = true` di panel induk TIDAK cukup dijadikan satu-satunya perbaikan.**
Secara teori dia menelan kliknya, tapi terlalu halus untuk diandalkan dan tidak bisa diuji
dengan yakin lewat klik simulasi (lihat catatan di 6).

### 4.17 Kunci `ModalHud.set` WAJIB nama ScreenGui-nya persis

Kejadian di TankInfoGui (2026-08-28). Dua panel berbagi satu ScreenGui, jadi kuncinya dibuat
"unik": `ModalHud.set(screenGui.Name .. "_Panel", ...)` dan `..."_Feed"`. Hasilnya Bee lapor
**"ketika klik UI Info Tank, UI lain masih muncul"** — mode modalnya seperti tidak ada.

Sebabnya berantai, dan tidak ada error sama sekali:

1. `ModalHud` memakai kunci itu untuk menjawab "gui mana yang tidak boleh disembunyikan".
   `"TankInfoGui_Panel"` ≠ `"TankInfoGui"`, jadi modul itu **mematikan gui panelnya sendiri**.
2. Penjaganya lalu melihat `ScreenGui.Enabled == false` dan menyimpulkan entri itu **basi**,
   lalu membuangnya.
3. Entri terakhir hilang → `terapkan()` memulihkan SEMUA gui dan `ModalEnabled = false`.

Jadi modalnya menyala kurang dari satu detik lalu membatalkan dirinya sendiri. Gejala yang
terlihat pemain: HUD tidak pernah hilang.

**Aturan:** kuncinya selalu `screenGui.Name`, apa adanya. Kalau SATU ScreenGui punya lebih
dari satu panel besar, keduanya melapor lewat **satu kunci** dan nyalanya dihitung dari
gabungan:

```lua
local function segarkanModal()
    local terbuka = panel.Visible or feedPanel.Visible
    local frameAktif = panel.Visible and panel or (feedPanel.Visible and feedPanel or nil)
    ModalHud.set(screenGui.Name, terbuka, nil, frameAktif)
end
panel:GetPropertyChangedSignal("Visible"):Connect(segarkanModal)
feedPanel:GetPropertyChangedSignal("Visible"):Connect(segarkanModal)
```

Kunci terpisah juga salah karena alasan kedua: menutup salah satu panel akan menghapus entri
milik panel lain yang masih terbuka.

**Cara memeriksanya — hitung, jangan dilihat.** Buka panelnya, lalu cacah ScreenGui yang
`Enabled`:

```lua
local nyala = {}
for _, s in ipairs(playerGui:GetChildren()) do
    if s:IsA("ScreenGui") and s.Enabled then table.insert(nyala, s.Name) end
end
-- benar: cuma gui panel itu + GlobalAnnouncementUI + CoinFlyUI + TouchGui (WAJIB nyala, §4B)
```

Terukur sesudah diperbaiki: 28 gui mati, 3 nyala, `ModalEnabled = true` — dan sesudah ditutup
ke-26 gui pulih persis seperti semula.

#### 4.14a Memilih tetangga acuan, dan menyalin sumbu pecahannya

Dua kesalahan lanjutan yang terjadi di kasus yang sama:

**1. Salah memilih acuan.** Gerigi disejajarkan ke tombol `AE` — satu-satunya tombol lain di
pojok kanan, jadi terasa paling masuk akal. Acuan yang benar ternyata baris
`SHOP/HOME/CRAFT/UPGRADE`. Acuan yang benar adalah **elemen yang harus terlihat sebaris
dengannya oleh pemain**, bukan yang kebetulan paling dekat posisinya atau paling gampang
diukur. Kalau ada lebih dari satu kandidat, **tanyakan ke Bee** — jangan pilih sendiri.

**2. Salah sumbu pecahan.** Contoh di bagian 3 memakai pecahan LEBAR
(`fraction * vp.X / DESAIN`). Baris tombol atas ternyata dijangkar lewat pecahan TINGGI:

```
ShopButton / HomeButton / CraftButton / UpgradeButton:
  Position.Y.Scale = 0.0247979276
  Size.Y.Scale     = 0.0554409511
```

Menyamakan ukuran lewat pecahan lebar akan tepat di satu rasio layar dan meleset di rasio
lain. **Salin sumbu yang dipakai acuannya**, bukan sumbu yang kebetulan ada di contoh kode.

Cara memasangnya supaya tetap sebaris walaupun ukurannya berubah: jangkar ke **TITIK TENGAH**
baris acuan, bukan ke tepi atasnya.

```lua
-- titik tengah baris acuan = Position.Y.Scale + Size.Y.Scale / 2
tombol.AnchorPoint = Vector2.new(1, 0.5)
tombol.Position    = UDim2.new(1, -12, 0.0525184, 0)
uiScale.Scale      = math.max(PECAHAN_TINGGI_ACUAN * vp.Y / DESAIN, LANTAI)
```

Hasil ukurnya: selisih titik tengah **−0,00 px** dan selisih tinggi **−0,00 px** di 1920×1080,
1024×768, dan 360×640. Di 640×360 geriginya 6,7 px lebih tinggi karena tertahan LANTAI skala —
itu batas fisik yang memang harus **disebutkan ke Bee beserta pilihannya**, bukan didiamkan
(lihat 4.8).

### 4.18 HUD di tepi bawah menutupi HOTBAR — cadangkan ruangnya dulu

Kejadian di Gangsing Fight (`SpinTopTowerGui`, 2026-09-17). `FightButton` dan `BattlePanel`
dijangkar di `(0.5, 0.97)` dengan AnchorPoint `(0.5, 1)`. Kelihatannya aman, tapi Bee lapor
**"UI jangan menutupi hotbar"** — 3% tinggi layar cuma ~30 px, sedangkan hotbar bawaan Roblox
tingginya **70 px** dan menempel di tepi bawah. Terukur di 1920×1080 (ruang gui 1021):

```
CoreGui.RobloxGui.Backpack.Hotbar  pos Y 951, size 655 x 70   -> menempati y 951..1021
FightButton (0.97, anchor bawah)   bawah di y ~990            -> masuk 39 px ke hotbar
```

**Kenapa ini lolos:** `screen_capture` MCP **tidak menggambar CoreGui** — hotbar, top bar,
chat, dan tombol HP tidak ada di gambar. Screenshot terlihat bersih padahal tombolnya menimpa
hotbar. Hitungan celah antar-elemen milik kita juga lolos, karena hotbar bukan elemen kita.

**Aturan:**

- Sebelum menaruh apa pun di **tepi bawah**, tentukan dulu ruang yang dipakai hotbar:
  - hotbar **bawaan Roblox** (StarterPack berisi Tool, `CoreGuiType.Backpack` aktif) —
    tinggi 70 px dari tepi bawah ruang gui, lebar 655 px di tengah (terukur di PC);
  - hotbar **custom** (mis. `CustomHotbarGui.HotbarFrame`) — ambil tepi atasnya dari
    `AbsolutePosition` hotbar itu (ingat konversi antar-ScreenGui di 4.14).
- Elemen bawah dijangkar ke **garis cadangan**, bukan ke pecahan tinggi layar:
  ```lua
  local function cadanganBawah()
      local ok, aktif = pcall(function()
          return StarterGui:GetCoreGuiEnabled(Enum.CoreGuiType.Backpack)
      end)
      if ok and aktif == false then return 12 end
      return screenGui:GetAttribute("CadanganBawah") or 78   -- 70 hotbar + 8 jarak
  end
  local bawah = ruangLayar().Y - cadanganBawah()
  tombol.AnchorPoint = Vector2.new(0.5, 1)
  tombol.Position    = UDim2.new(0.5, 0, 0, bawah)
  ```
  Angka cadangan disimpan sebagai **Attribute di ScreenGui** (aturan Attribute di §3) supaya
  Bee bisa menyesuaikan kalau di device lain hotbarnya beda.
- Script game (LocalScript) **tidak bisa** membaca CoreGui, jadi angkanya harus cadangan
  tetap. Tapi saat verifikasi di Play, plugin/MCP **bisa** membaca
  `game.CoreGui.RobloxGui.Backpack.Hotbar` di datamodel Client — ukur di sana, jangan menebak.
- Zona CoreGui lain yang juga jangan ditimpa: **top bar** (sudah diurus `IgnoreGuiInset=false`),
  **chat** di kiri atas dan **daftar pemain** di kanan atas (PC), serta **thumbstick** kiri
  bawah dan **tombol lompat** kanan bawah (HP). Tengah atas dan tengah bawah-di-atas-hotbar
  adalah tempat paling aman untuk HUD.
- Tinggi hotbar di HP sentuh belum pernah diukur — kalau HUD bawah dipakai di HP, ukur
  dengan device simulator dan **sebutkan ke Bee** kalau masih asumsi.

### 4.19 HUD bertumpuk vertikal: hitung ANGGARAN TINGGI di layar terpendek

Kejadian di tempat yang sama (2026-09-16). Tiap elemen HUD digerakkan rumus "muat di layar"
dengan `MarginTinggi = 0.9` masing-masing. Di 640×360 (ruang 302 px) semuanya lolos
**sendiri-sendiri**, tapi bersama-sama tidak: FloorPanel 130 + KELUAR 58 + notifikasi 60
ditumpuk dari atas sampai y ~279, lalu panel hasil di tengah layar tertimpa (**celah −184 px**).
Menambah cadangan hotbar (4.18) memotong ruangnya lagi 78 px.

**Aturan:**

- Untuk HUD yang ditumpuk (atas → tengah → bawah), `MarginTinggi` tiap elemen adalah
  **jatah** dari tinggi layar, dan jumlah semua jatah + jarak + cadangan hotbar harus ≤ 1:
  ```
  0,03·H + Σ(tinggi_elemen_bertumpuk) + Σ(jarak) + cadanganBawah  ≤  H   (di 640×360: H = 302)
  ```
  Contoh yang lolos (Gangsing Fight): Floor 0,28 · Leave 0,12 · Notice 0,10 · slot bawah
  maks 0,25 · cadangan 78 px.
- Elemen yang **tidak pernah tampil bersamaan** boleh berbagi satu slot (mis. FightButton /
  BattlePanel / StatusPanel bergantian di slot di atas hotbar) — itu cara paling murah
  menghemat tinggi. Tapi pastikan memang tidak bersamaan: sembunyikan yang lama saat yang
  baru muncul (panel hasil menyembunyikan BattlePanel, notifikasi disembunyikan saat battle).
- Pesan yang muncul bersamaan dengan panel lain (mis. "menara di-reset" bersamaan dengan
  "KALAH") **digabung ke panel itu**, jangan dibuatkan notifikasi terpisah yang bertumpuk.
- Posisi elemen tengah dihitung dari tetangganya (titik tengah celah antara elemen atas dan
  slot bawah), bukan pecahan layar tetap.
- Lantai teks 12 px tetap berlaku — kalau jatah tinggi yang kecil membuat teks jatuh di bawah
  12, pendekkan teksnya (4.6 tuas 2), jangan diam-diam.

### 4.20 Kolom tombol BERANTAI (acuan → pengikut): satu anggaran tinggi, satu skala

Kejadian di Steal An Fruit (2026-09-24, screenshot HP 831×406, ruang gui 348 px). Kolom
kiri = LOG (di atas SHOP) + SHOP + INDEX (di bawah SHOP), lalu Settings & Bag menempel di
samping LOG & SHOP. Tiap pengikut menghitung posisinya sendiri dari `AbsolutePosition`
acuannya, dan tiap-tiap penggerak punya jepitan sendiri (`max(tengahY, tinggi/2 + 4)`).
Di layar pendek ruangnya habis: SHOP terdorong ke tepi atas oleh panel CASH/SPEED (yang di
HP naik 140 px menghindari thumbstick), LOG yang "harus di atas SHOP" dijepit ke tepi yang
sama → **LOG menimpa SHOP, Settings menimpa Bag**. Tidak ada error, tidak ada elemen yang
keluar layar — cek "lewat kanan/bawah" (§6.1) LOLOS. Terukur: butuh 3 × 96 + 2 × 10 = 308
px desain × lantai 0,6 = 185 px; tersedia hanya 126 px.

Kenapa lolos kemarin: doc tombolnya hanya mencatat pengukuran di 1920×1079 — pelanggaran
checklist #13, dan ini bukti kenapa 640×360 wajib.

**Aturan:**

- Rantai tombol yang saling menempel dihitung sebagai **SATU kolom oleh pemilik acuan**
  (tombol yang paling dulu menentukan posisi). Jumlah barisnya = Attribute di acuan
  (`BarisAtas`, `BarisBawah`), jaraknya `JarakBaris`. Pengikut hanya MENYALIN skala & posisi
  acuan; pengikut **tidak boleh punya jepitan sendiri** yang bisa menggesernya ke arah
  acuannya.
- Anggaran tingginya (4.19 versi kolom samping): `4 + (rows × DH + (rows−1) × gap) × s +
  JarakBawah ≤ tepi atas panel tetangga`. Kalau tidak muat pada lantai normal (4.6),
  **turunkan skala seluruh kolom bersama-sama** sampai muat, dengan lantai kedua
  `SkalaLantaiSempit` (Attribute, Steal An Fruit: 0,4) — bukan menjepit tombol satu per satu.
  ```lua
  local rows  = atasRow + 1 + bawahRow
  local butuh = rows * dh + (rows - 1) * gap
  local tersedia = batasBawah - 4
  if butuh * s > tersedia then
      s = math.max(tersedia / butuh, num("SkalaLantaiSempit", 0.4))
  end
  tengah = math.max(tengah, dh * s / 2 + 4 + atasRow * (dh + gap) * s) -- sisakan baris atas
  ```
- `SkalaLantaiSempit` di bawah lantai 4.6 berarti label tombol jatuh di bawah 12 px (terukur
  831×406: tombol 39 px, label ±10 px). Itu batas fisik — **sebutkan angkanya ke Bee** dan
  tawarkan tuasnya: naikkan `SkalaLantaiSempit` (kolom makin sempit ke panel CASH), pendekkan
  kolom (pindahkan satu tombol), atau terima. Jangan diam-diam.
- Verifikasi (§6): untuk setiap pasangan tombol yang bertetangga dalam rantai, ukur
  **celah tepi-ke-tepi** dalam koordinat layar (4.14) di 4 layar uji — harus ≥ 0 (target =
  `JarakBaris × s`). "Tidak keluar layar" saja tidak cukup.

### 4.21 Overhead (BillboardGui di atas kepala / model) WAJIB ukuran STUD, bukan pixel (keputusan Bee 2026-11-26)

Berlaku untuk title pemain, nama, Dmg/s robot, label harga, dan semua BillboardGui yang
menempel di karakter atau model 3D.

- **Pakai `Size = UDim2.new(lebarStud, 0, tinggiStud, 0)` (Scale = stud dunia).** Ukurannya
  ikut mengecil bersama avatar saat kamera zoom out, seperti benda 3D biasa.
- **JANGAN `UDim2.fromOffset(w, h)` (pixel).** Ukuran di layar selalu sama berapa pun jaraknya,
  jadi saat zoom out avatar mengecil tapi overhead tidak — overhead kelihatan membesar dan
  menutupi avatar.
- Lebar stud harus cukup untuk teks terpanjang (cek `TextFits = true`), mis. title
  "SEASON 12 CHAMPION" = 9 × 1 stud.
- Posisi lewat `StudsOffsetWorldSpace` (≈ setengah tinggi Head + 1,3 stud), `MaxDistance` 90–120,
  `AlwaysOnTop = false`.
- Model yang ukurannya beda-beda (robot plot): tinggi stud = clamp(tinggi model × faktor), lebar =
  kelipatan tinggi (contoh overhead Dmg/s Throw for Robots: tinggi × 0,2 dijepit 2,2–6, lebar 4×).
- Konsekuensi yang disebutkan ke Bee: dari jauh overhead ikut kecil (±6–8 px di HP pada 40–80
  stud). Itu disengaja.
- Uji: screenshot dekat DAN jauh (paksa jarak lewat `CameraMinZoomDistance` 40–45, lalu
  kembalikan ke nilai asli).

**Kejadian:** title ELO RANK / SEASON CHAMPION (Throw for Robots, 2026-11-26) dibuat
`fromOffset(240, 30)` → saat zoom out menutupi avatar. Diganti 9 × 1 stud.

## 4B. VERSI HP WAJIB DICEK — analog & tombol lompat (keputusan Bee 2026-10-24)

Sudah lebih dari dua kali kejadian: perubahan diuji di PC saja, lalu di HP analog **tidak bisa
ditekan** atau **tidak bisa digerakkan**. Bee yang menemukannya, bukan kita. Mulai sekarang:

> **Setiap perubahan** — UI baru, fitur baru, script client yang menyentuh GUI / input /
> kamera / karakter, ATAU script server yang mengubah WalkSpeed, Anchored, PlatformStand,
> kamera, atau atribut yang dibaca client — **wajib dicek versi HP-nya** sebelum bilang
> selesai, walaupun Bee tidak memintanya dan walaupun perubahannya "kelihatannya cuma PC".

### 4B.1 Fakta dasar yang sering salah dikira

- Stik analog + tombol lompat HP ada di **`PlayerGui.TouchGui`** — ScreenGui biasa, **BUKAN
  CoreGui**. Script apa pun yang mematikan "semua ScreenGui kecuali daftar" ikut mematikannya.
  (Komentar lama "TouchGui itu CoreGui" di CarryHudClient terbukti salah.)
- `UserInputService.ModalEnabled = true` menyingkirkan stik & lompat. Mengembalikannya ke
  `false` TIDAK selalu menyalakan `TouchGui` lagi.
- `UserInputService.InputChanged` / `InputEnded` global menerima **SEMUA jari**, termasuk
  jari yang sedang di stik. Pemain HP hampir selalu punya satu jari di stik.
- Stik dinamis: sentuhan di stik terbaca `gameProcessed = false` di `InputBegan`
  (DynamicThumbstickFrame `Active = false`), tapi `true` di `InputChanged` (ditelan
  ContextActionService stik).
- `ContextActionService` yang mengikat `Enum.UserInputType.Touch` lalu me-**Sink** sentuhan
  ikut menelan sentuhan stik & kamera.
- GuiObject kita yang `Active` (tombol, Backdrop transparan, ScrollingFrame, Frame penuh layar)
  yang menimpa **zona stik (kiri bawah)** atau **tombol lompat (kanan bawah)** menelan sentuhan
  → analog tidak bisa ditekan.
- Analog yang "ditekan tapi karakter tidak jalan" biasanya bukan GUI: `WalkSpeed = 0`,
  HRP `Anchored`, `PlatformStand`, `GuiService.TouchControlsEnabled = false`, atau
  `DevTouchMovementMode` diubah.

### 4B.2 Bug HP yang SUDAH pernah kejadian (jangan diulang)

| # | Tanggal | Gejala di HP | Penyebab | Aturan |
|---|---|---|---|---|
| 1 | 2026-09-28 | Move Tool: geser kamera malah ganti pohon / pegang bayangan | CAS `Begin` memilih pohon saat jari baru menempel, lalu di-Sink | Tap diputuskan di `InputEnded` (geser ≤ 12 px, ≤ 0,7 dtk). CAS default **Pass**; Sink hanya kalau sentuhan jelas milik fitur kita |
| 2 | 2026-10-02 | Sambil lari tidak bisa pilih hotbar; item slot 4–6 hilang | `InputChanged` menerima jari stik → tap slot dianggap drag | Setiap drag/gesture **menyimpan InputObject jarinya**; event lain diproses hanya kalau `input == d.Input` |
| 3 | 2026-10-03 | Teks HUD kedap-kedip | Cache huruf penuh (TextScaled dinamis + SurfaceGui huruf besar) | Label yang angkanya berganti: ukuran dari daftar tetap / tag `StableText`; SurfaceGui lewat `SurfaceTextBudget` |
| 4 | 2026-10-09 | Buka panel → analog lepas, lari berhenti | `ModalHud` set `ModalEnabled = true` | **Panel TIDAK boleh mematikan stik** (`MODAL_STOPS_STICK = false`, keputusan Bee). Jangan pakai `ModalEnabled` untuk fitur baru |
| 5 | 2026-10-10 | Item diseret dari tas "nyangkut" | Jari yang menyeret melintasi tombol lain → `InputBegan` dengan InputObject SAMA → drag tertimpa | Abaikan `InputBegan` dari InputObject yang sedang dipakai drag; jaring pengaman `RenderStepped` membaca posisi jari langsung |
| 6 | 2026-10-10 | Settings/Admin menimpa HOME/SELL | Deret topbar kiri terlalu lebar di layar 749 px | Mode HP (`PreferredInput == Touch` / `PaksaModeHP`) menyusun tombol ke kanan; ukur tabrakan di lebar HP |
| 7 | 2026-10-11 | Layar kosong tanpa tombol X saat dua modal bertumpuk | Gui yang sedang disembunyikan dijadikan "kept" tapi tidak dinyalakan | Gui yang masuk daftar dipertahankan WAJIB dipastikan `Enabled = true` |
| 8 | 2026-10-17 | Analog digerakkan → kamera ikut berputar | `PromptCameraDragFix` melacak jari stik sebagai drag kamera | Script pelacak sentuhan **mengecualikan sentuhan yang mulai di atas `TouchGui`** dan melepas sentuhan yang gerakannya `gp = true` |
| 9 | 2026-10-23 | Bawa Lucky Box / bibit → tidak bisa jalan & lompat | `CarryHudClient` mematikan semua ScreenGui kecuali `TETAP` — `TouchGui` tidak ada di daftar | Daftar pengecualian HUD massal (`TETAP`, `HUD_KEEP`, dsb.) **SELALU berisi `TouchGui`** |
| 10 | 2026-10-23 | Bawa bibit di tambang → tombol SURFACE hilang, pemain terjebak | `CarryHudClient` ikut mematikan `DigGui` | Penyembunyi HUD massal wajib menyisakan tombol **"jalan keluar"** fitur yang sedang aktif (SURFACE, DROP, UNMOUNT, X tutup) |
| 11 | lama | Bidikan sentuh meleset setinggi top bar | `ViewportPointToRay` dengan `InputObject.Position` | Titik sentuh pakai `camera:ScreenPointToRay` |
| 12 | 2026-10-24 | Angka timer kanan bawah tertimpa tombol lompat | Elemen kanan bawah di zona JumpButton | Elemen di zona lompat/stik digeser memakai posisi `TouchGui...JumpButton` sungguhan, atau `MarginBawahSentuh` (kiri 140, kanan 156) |

Polanya selalu sama: **fitur yang "menyembunyikan UI lain", "melacak sentuhan", atau
"mengunci karakter"** merusak HP tanpa satu pun error di console PC.

### 4B.3 Aturan tetap

1. Setiap script yang mematikan banyak ScreenGui sekaligus: `TouchGui` ada di daftar
   pengecualian, plus tombol jalan keluar fitur yang sedang aktif. Tidak ada pengecualian.
2. `ModalEnabled` tidak disentuh oleh fitur baru. Kalau sebuah fitur benar-benar harus
   menghentikan gerak, **tanyakan dulu ke Bee** dan pastikan ada jalur pemulihan (TouchGui
   dinyalakan paksa sesudahnya).
3. Setiap handler `InputChanged` / `InputEnded` / `TouchMoved` global yang memproses sentuhan
   wajib menyaring **jari pemilik** (`input == d.Input`) dan mengabaikan jari yang mulai di
   atas `TouchGui`.
4. `ContextActionService` untuk sentuhan: default `Pass`. Sink hanya untuk sentuhan yang mulai
   di objek milik fitur itu, dan hanya selama fitur itu aktif. Unbind saat fitur selesai.
5. Tidak ada elemen `Active` / GuiButton kita yang menimpa zona stik (kiri bawah) dan tombol
   lompat (kanan bawah) di 640×360 — termasuk Backdrop transparan dan Frame penuh layar.
   Panel modal boleh di tengah, tapi zona dua kontrol itu tetap bebas (atau panelnya memang
   disengaja menutup dan sudah ditanyakan ke Bee).
6. Server yang mengunci karakter (WalkSpeed 0, Anchored, PlatformStand, cutscene) wajib punya
   jalur pelepasan yang PASTI jalan: selesai, batal, mati, keluar zona, dan pemain keluar.

### 4B.4 Cara mengecek (wajib, setiap perubahan)

**A. Pindai kode yang diubah/ditambah** (`script_grep`) untuk pola berisiko:
`ModalEnabled`, `TouchGui`, loop `PlayerGui:GetChildren()` + `.Enabled = false`,
`InputChanged`, `InputEnded`, `TouchMoved`, `BindAction`, `Sink`, `TouchControlsEnabled`,
`DevTouchMovementMode`, `SetCoreGuiEnabled`, `WalkSpeed = 0`, `Anchored = true`,
`PlatformStand`, `AutoRotate`. Setiap temuan dijelaskan ke Bee: aman atau diperbaiki.

**B. Play dalam mode HP** — Device Emulator Studio kalau bisa (klik MCP = Touch, `TouchGui`
asli ada), kalau tidak pakai `PaksaModeHP` / `PaksaSentuh` + `TouchGui` tiruan. Jalankan
pemeriksaan di bawah (datamodel Client) **di setiap keadaan fitur**: sebelum, saat aktif
(panel terbuka / membawa barang / cutscene / tool dipegang), sesudah selesai, dan sesudah
mati/respawn.

```lua
local Players = game:GetService("Players")
local UIS = game:GetService("UserInputService")
local GuiService = game:GetService("GuiService")
local p = Players.LocalPlayer
local pg = p:WaitForChild("PlayerGui")
local tg = pg:FindFirstChild("TouchGui")
local char = p.Character
local hum = char and char:FindFirstChildOfClass("Humanoid")
local hrp = char and char:FindFirstChild("HumanoidRootPart")

-- elemen kita yang bisa menelan sentuhan di titik itu (selain TouchGui sendiri)
local function penelan(pos)
	local hasil = {}
	for _, o in ipairs(pg:GetGuiObjectsAtPosition(pos.X, pos.Y)) do
		if (o.Active or o:IsA("GuiButton")) and not (tg and o:IsDescendantOf(tg)) then
			table.insert(hasil, o:GetFullName())
		end
	end
	return #hasil == 0 and "bebas" or table.concat(hasil, ", ")
end
local function tengah(o) return o.AbsolutePosition + o.AbsoluteSize / 2 end
local vp = workspace.CurrentCamera.ViewportSize
local stik = tg and (tg:FindFirstChild("DynamicThumbstickFrame", true) or tg:FindFirstChild("ThumbstickFrame", true))
local lompat = tg and tg:FindFirstChild("JumpButton", true)

print("TouchGui", tg and tg.Enabled, "| ModalEnabled", UIS.ModalEnabled,
	"| TouchControls", GuiService.TouchControlsEnabled)
print("WalkSpeed", hum and hum.WalkSpeed, "| Jump", hum and (hum.UseJumpPower and hum.JumpPower or hum.JumpHeight),
	"| PlatformStand", hum and hum.PlatformStand, "| Anchored", hrp and hrp.Anchored)
print("Zona stik:", penelan(stik and tengah(stik) or Vector2.new(vp.X * 0.15, vp.Y * 0.75)))
print("Zona lompat:", penelan(lompat and tengah(lompat) or Vector2.new(vp.X * 0.88, vp.Y * 0.8)))
```

Lolos kalau: `TouchGui` ada & `Enabled = true`, `ModalEnabled = false`,
`TouchControls = true`, WalkSpeed & Jump > 0, tidak Anchored / PlatformStand (kecuali memang
disengaja SAAT fitur aktif — dan pulih sesudahnya), serta zona stik & lompat **"bebas"**.

**C. Kalau ada yang tidak bisa diuji di Studio** (multi-touch: lari sambil tap tombol, geser
cepat, dua jari), jangan bilang "aman". Tulis ke Bee **langkah tes HP yang spesifik**, contoh:
"Di HP: (1) tahan analog sambil lari, (2) tekan tombol X, (3) pastikan tetap lari."

**D. Laporan selesai selalu memuat satu baris `Cek HP:`** — apa yang diukur, hasilnya, dan
apa yang masih perlu Bee coba di HP sungguhan.

## 4C. PERFORMA daftar & panel — JANGAN bikin frame drop (keputusan Bee 2026-10-24)

Berlaku untuk SETIAP panel berisi daftar/grid (pilih pet, inventory, shop, leaderboard, dsb.),
lama maupun baru. Bee tidak perlu memintanya lagi.

### 4C.1 Bug yang SUDAH kejadian (jangan diulang)

Popup **Expand Pet Bag** (GardenPetsPanelClient, 2026-10-24): setiap klik memilih satu pet,
`renderBag()` menghapus lalu membuat ulang **semua** baris (66–94 baris), dan tiap baris
memanggil `fillViewport` = clone model pet + hitung kamera dari semua sudut part. Popup juga
digambar ulang tiap atribut `Cash` berubah. Hasilnya: frame drop setiap klik.

Perbaikannya (pola baku, tiru ini):
- Baris disimpan di tabel `rows[id] = row`, plus `rowsKey` = daftar id urut saat dibangun.
- Fungsi render membandingkan `key` baru dengan `rowsKey` → bangun ulang HANYA kalau beda.
- Klik → fungsi ringan `updateSelection()` yang cuma mengubah warna garis baris, label
  ringkasan, dan tombol. TIDAK memanggil render penuh.
- ViewportFrame diisi bertahap di `task.spawn`: N baris per frame (`if i % 6 == 0 then
  task.wait() end`), dengan **token** yang dinaikkan saat daftar dibuang/popup ditutup
  supaya pengisian lama berhenti.
- Saat popup ditutup atau berpindah mode yang memakai container yang sama → buang baris &
  reset `rowsKey` (kalau tidak, cache menunjuk baris yang sudah di-Destroy).

Hasil ukur sesudahnya: klik pilih/batal 20 ms (= frame diam), buka popup 66 baris 53 ms.

### 4C.2 Aturan tetap

1. **Pisahkan "bangun" dan "perbarui".** Setiap panel daftar punya dua fungsi: `build…()`
   (mahal, hanya saat isi data berubah) dan `update…()` (murah: teks, warna, Visible).
   Event yang sering — klik, toggle, `Heartbeat`/timer, `GetAttributeChangedSignal("Cash")`,
   state push dari server tiap detik — hanya boleh memanggil `update…()`.
2. **Deteksi perubahan isi dengan kunci**, mis. `table.concat(ids, ",")` dari daftar yang
   sudah diurutkan. Sama → jangan sentuh baris.
3. **ViewportFrame itu mahal** (clone model + kamera + render). Jangan pernah dibuat ulang
   saat klik. Untuk > ~10 baris: isi bertahap 4–8 per frame dengan token pembatal. Kalau
   modelnya belum ter-cache, pakai jalur async (`AssetFetch.GetAsync`) — jangan menunggu.
4. **Daftar panjang (> ~50 item)**: pertimbangkan hanya mengisi ViewportFrame untuk baris
   yang terlihat di ScrollingFrame, atau tawarkan ke Bee halaman / filter.
5. **Jangan `Instance.new`/`Clone`/`Destroy` di dalam loop per frame** (`RenderStepped`,
   `Heartbeat`). Timer di kartu cukup mengubah `.Text`.
6. **Remote polling** (mis. `request("Get")` tiap 3 dtk) → state baru boleh memicu render,
   tapi render itu wajib lewat jalur kunci di atas supaya tidak membangun ulang daftar yang
   isinya sama.

### 4C.3 Cara mengukur (wajib untuk panel daftar baru / yang diubah)

Datamodel **Client**, saat Play, sebelum interaksi:

```lua
_G.__maxDt = 0
if _G.__dtConn then _G.__dtConn:Disconnect() end
_G.__dtConn = game:GetService("RunService").RenderStepped:Connect(function(dt)
    if dt > _G.__maxDt then _G.__maxDt = dt end
end)
```

Lalu lakukan klik sungguhan (`user_mouse_input`) — buka panel, pilih beberapa item, ganti
tab — dan baca `_G.__maxDt` sesudah tiap langkah (reset ke 0 di antaranya). Bandingkan
dengan `_G.__maxDt` saat diam 2 detik.

- Klik pilih / toggle: frame terberat ≈ frame diam (selisih < ~10 ms). Lebih dari itu = ada
  bangun-ulang yang tidak perlu → cari dan pisahkan.
- Buka panel: boleh satu frame lebih berat, tapi laporkan angkanya ke Bee.
- Laporan ke Bee memuat angka ms-nya (bukan cuma "sudah tidak lag").

## 5. Hasil akhir yang tidak boleh terjadi

Cek ulang setiap kali selesai membuat/mengubah UI. **Tidak boleh ada**:

- elemen yang keluar dari layar (off-screen),
- overflow atau konten terpotong — **termasuk garis tepi (`UIStroke`) yang teriris**,
- overlap yang tidak disengaja,
- tombol pengikut yang menimpa acuannya di layar pendek (4.20),
- elemen yang tidak bisa diakses/ditekan,
- **frame drop saat klik / pilih / toggle di panel daftar**, atau daftar + ViewportFrame
  yang dibangun ulang setiap klik / tiap Cash berubah (§4C),
- UI kita yang menutupi UI bawaan Roblox — **hotbar**, chat, daftar pemain, thumbstick,
  tombol lompat (4.18),
- **analog HP yang tidak bisa ditekan atau tidak bisa digerakkan**, dan tombol lompat yang
  hilang/mati — saat fitur aktif MAUPUN sesudahnya (§4B),
- teks yang dilihat pemain dalam bahasa selain Inggris (§1B),
- teks dengan font selain Comic Neue Angular Bold (kecuali font tema §1D),
- teks yang menyusut sampai tidak terbaca,
- notifikasi yang dibuat di luar frame tunggal NotifyFeed (banner besar sendiri, panel hasil
  ber-OK, toast terpisah) atau baris notifikasi yang ukurannya beda-beda (§3D),
- satu area / satu panel yang **mencampur Gaya 1, Gaya 2, dan Gaya C**, atau kartu / label
  seksi / header yang saling menimpa sesudah pindah gaya (§3E, §3F),
- ikon yang berubah bentuk / jadi gumpalan di layar kecil,
- proporsi atau desain yang berubah drastis antar resolusi,
- part bangunan/area baru yang TIDAK memakai gaya Plot1 (BODY Plastic+Studs, ACCENT
  Sandstone, LINE Slate, palet navy), aksen/garis Plot1 yang tertimpa jadi Studs, atau part
  dari script yang dibuat tanpa lewat `PartStyle` (§1C).

Desain, proporsi, dan tampilan harus **konsisten** di semua resolusi.

## 6. Verifikasi: UKUR, jangan cuma dilihat

Melihat screenshot tidak cukup — selisih 3px tidak kelihatan mata tapi tetap bikin garis
teriris, dan ikon yang rusak baru terlihat setelah dizoom. Sebelum bilang selesai, jalankan
pengukuran di beberapa ukuran layar dan **laporkan angkanya ke Bee**.

Yang wajib diukur, untuk tiap ukuran layar:

1. **Lewat kanan / lewat bawah**: untuk tiap anak panel,
   `(anak.AbsolutePosition + anak.AbsoluteSize) - (induk.AbsolutePosition + induk.AbsoluteSize)`.
   Harus **≤ 0**. Angka negatif = masih di dalam.
2. **Stroke terhadap batas klip**: untuk item pertama & terakhir di dalam `ScrollingFrame`,
   hitung posisinya **dikurangi tebal stroke**. Harus masih di dalam batas klip.
3. **Susunan isi**: jumlah item di baris pertama harus sama di semua layar (kalau Pola B).
4. **Ukuran teks efektif**: pastikan tidak ada yang jatuh di bawah ~12px.
5. **Untuk ikon/tombol bergambar** — ini yang paling sering kelewat:
   - hitung **perbandingan** `tebal_stroke_render / lebar_elemen_yang_dilingkupinya`
     di beberapa ukuran layar. Angkanya harus **KONSTAN**. Kalau naik (mis. 9,6% → 29%),
     berarti masih Pola A dan ikonnya akan jadi gumpalan.
   - hitung **detail terkecil** (garis paling tipis) pada skala terkecil. Harus ≥ 1px.
6. **Sebaris dengan acuannya**: setelah mengubah pola skala ATAU `IgnoreGuiInset` sebuah
   tombol, jangan berhenti di "tidak tumpang tindih" — cek itu tetap LOLOS walaupun posisinya
   sudah salah (persis yang terjadi di 4.14). Ukur **selisih titik tengah** dan **selisih
   tinggi** terhadap elemen acuan, dalam koordinat LAYAR (rumus konversinya di 4.14), di
   keempat ukuran uji. Target <= 1 px; setiap selisih yang tersisa — misalnya karena tertahan
   lantai skala — wajib disebutkan ke Bee beserta pilihannya.
7. **Sisa ruang terhadap `screenGui.AbsoluteSize`** (lihat 4.11) — BUKAN terhadap
   `Camera.ViewportSize`:
   `screenGui.AbsoluteSize.Y - panel.AbsoluteSize.Y`, dan ingat angka itu masih dibagi dua
   (atas dan bawah). Harus **> 0 dengan jarak yang masuk akal**, bukan cuma "tidak negatif":
   sisa +2 px berarti 1 px per sisi, dan `UIStroke` Border sudah memakannya. Target: sisa
   total ≥ 30 px di layar terkecil.
   Sekalian cetak selisih `ViewportSize.Y − AbsoluteSize.Y` — kalau bukan 0, ada inset yang
   harus diperhitungkan dan itu wajib disebut ke Bee.
8. **Jarak ke hotbar & zona CoreGui** (4.18): di Play, baca
   `game.CoreGui.RobloxGui.Backpack.Hotbar.AbsolutePosition.Y` (datamodel Client) lalu
   bandingkan dengan tepi bawah SETIAP elemen yang dijangkar bawah — harus ≥ 8 px di atasnya.
   Jangan pakai screenshot: `screen_capture` tidak menggambar CoreGui.
9. **Anggaran tinggi HUD bertumpuk** (4.19): di 640×360, hitung celah antar SEMUA elemen yang
   bisa tampil bersamaan (atas, tengah, slot bawah) sesudah cadangan hotbar. Semua harus
   positif; laporkan celah terkecilnya.
10. **Gaya part** (§1C): kalau ada part bangunan/area yang dibuat atau diubah, cacah lewat
    `execute_luau` per peran: BODY yang belum Plastic+Studs, ACCENT yang belum
    Sandstone+Smooth, LINE yang belum Slate+Smooth (di luar pengecualian 1C.2). Harus **0**;
    laporkan jumlah yang digayakan dan yang sengaja dilewati. Sebelum `ApplyTree` di area
    bergaya Plot1, cacah dulu berapa yang AKAN berubah.
11. **Kolom tombol berantai** (4.20): di 640×360 dan layar HP yang dipakai Bee, ukur celah
    tepi-ke-tepi antar tombol dalam satu rantai (koordinat layar, 4.14) — semua ≥ 0 — dan
    catat skala yang dipakai; kalau `SkalaLantaiSempit` yang menahan, laporkan ukuran label.
12. **Tengah atas** (4.14b): bar di gui `IgnoreGuiInset = true` diukur dari tepi layar
    sejati, dan pembaca `CadanganAtas` (toast/notice/tutorial) diukur tidak menimpanya.
13. **Versi HP** (§4B.4): pindai pola berisiko di kode yang diubah, lalu di mode HP jalankan
    skrip cek `TouchGui` / `ModalEnabled` / WalkSpeed / zona stik & lompat — sebelum, saat,
    dan sesudah fitur aktif, plus sesudah respawn. Laporkan hasilnya di baris `Cek HP:`.
14. **Ganti gaya UI** (§3E, §3F): sesudah panel dipindah ke Gaya 1, Gaya 2, atau Gaya C,
    jalankan pemeriksa 3E.8 di Play untuk setiap mode/tab panel — hasilnya harus "BERSIH"
    (Gaya C: periksa pada `Root`, plakat & ActionBar boleh keluar `Panel` — §3F.3).

Ukuran layar yang dites minimal: **640×360** (HP lanskap, paling kecil di Roblox),
**360×640** (potret), **1024×768** (tablet 4:3), **1920×1080** (desktop).

⚠️ **Jangan pernah menyimpulkan dari SATU ukuran layar saja, apalagi dari yang paling besar.**
Bug 4.11 LOLOS di 1920×1080 dan baru muncul di jendela yang lebih pendek — selisih inset 58 px
masih tertutup sisa margin di layar besar. Kalau cuma layar besar yang diukur, laporan
"sudah aman" itu salah dan Bee yang menemukan bugnya, bukan kita.

Cara praktis mensimulasikannya tanpa ganti device: paksa ukuran elemen ke nilai yang akan
dia dapat di layar itu (`UDim2.fromOffset`), atau set `UIScale.Scale` ke nilai yang dihitung
dari rumus Pola B, lalu ukur.

## 7. Checklist sebelum bilang "selesai"

1. Semua elemen berada di bawah satu `ScreenGui` di `StarterGui`? ✔
2. Tidak ada satu pun `Frame`/child yang dibuat lewat Script
   (kecuali `:Clone()` dari template yang sudah ada di Explorer)? ✔
3. Sudah pilih **satu** pola skala (A atau B) per elemen dan tidak dicampur? ✔
4. Pola A: `MaxSize` ada, `MinSize` TIDAK ada? · Pola B: tidak ada ARC & UISizeConstraint
   di elemen itu, dan semua hitungan pakai `AbsoluteSize / UIScale.Scale`? ✔
5. **Semua ikon/tombol yang gambarnya dirakit dari Frame bertumpuk sudah Pola B?** ✔
6. Angka yang mungkin diubah Bee disimpan sebagai Attribute, bukan hardcode di script? ✔
7. Ukuran & posisi anak pakai `Scale` + `AnchorPoint` yang benar? ✔
8. Layout constraint (`UIListLayout`/`UIGridLayout`/`UIPadding`) sudah dipasang? ✔
9. Tiap `ScrollingFrame` yang isinya ber-`UIStroke` Border sudah diberi `UIPadding`? ✔
10. Layout di dalam `ScrollingFrame` pakai `VerticalAlignment = Top`? ✔
11. Semua teks punya `UITextSizeConstraint`, dan `MaxTextSize`-nya sudah dicek
    **≥ 0,0355 × sisi desain terpanjang** lewat `GetTextBoundsAsync` (bukan `TextSize`)? ✔
11b. Panel lama yang dibangun ulang total sudah jadi **instance baru**, bukan yang lama
    dibersihkan? ✔
11c. Ukuran anak pakai `(1, -n)`, bukan offset hasil hitung tangan? Pembagian tinggi rata
    sudah memperhitungkan `UIPadding` holder? ✔
11d. Penggerak `UIScale` membaca **`screenGui.AbsoluteSize`**, bukan `Camera.ViewportSize`,
    dan sinyalnya `screenGui:GetPropertyChangedSignal("AbsoluteSize")`? (4.11) ✔
11e. Panel berisi grid/daftar: ukuran teks kartu di layar terkecil sudah dihitung, dan dua
    pilihannya (perbesar cell vs terima teks kecil) sudah **ditawarkan ke Bee** sebelum
    dipindah ke Pola B? (4.12) ✔
11f. Setelah pindah Pola B, `MaxTextSize` sudah dinaikkan ke langit-langit kotaknya dan
    perubahannya dilaporkan? (4.13) ✔
11g. Elemen yang harus sebaris dengan elemen di **ScreenGui lain**: `IgnoreGuiInset` dan
    `ScreenInsets` keduanya sudah disamakan, acuannya sudah yang benar (yang harus terlihat
    sebaris oleh pemain — bukan yang paling dekat), dan sumbu pecahannya menyalin acuan?
    (4.14) ✔
12. Anggaran detail ikon sudah dicek (`detail_terkecil × skala_terkecil ≥ 1px`)? ✔
13. Sudah **diukur** (bukan cuma dilihat) di 640×360, 360×640, 1024×768, dan 1920×1080,
    termasuk perbandingan stroke ikon, dan angkanya dilaporkan ke Bee? Ukuran layar besar
    saja TIDAK cukup — bug 4.11 lolos di 1920×1080. ✔
14. Sisa ruang panel terhadap `screenGui.AbsoluteSize` ≥ 30 px total di layar terkecil? ✔
15. Nama instance deskriptif dan hierarchy rapi? ✔
16. **Frame utama** (§3B): ukuran mengikuti patokan InventoryPanel lewat DUA sumber —
    Attribute InventoryPanel DAN `CustomHotbarGui.AbsoluteSize` (bukan gui sendiri, bukan
    ViewportSize)? Attribute ukuran lama panel itu sudah dihapus? ✔
17. **Frame utama** (§3B): perilaku modal terpasang (HUD_KEEP berisi `TouchGui` + catat/pulihkan
    + penyalaan paksa TouchGui, **tanpa** `ModalEnabled = true`) dan dikaitkan ke sinyal
    `Visible`? Panel terdaftar di ExclusivePanels? ✔
18. **Frame utama** (§3B): elemen kanan dijangkar kanan (`UDim 1 + offset negatif`), label
    lebar meregang, dan skala panel diukur SAMA PERSIS dengan inventory (selisih 0,000)?
    Daftar status §3B.6 sudah diperbarui? ✔
19. **Tombol** (§3C): sudah memakai gaya baku (gradasi + Edge 4 + Gloss + Label ber-stroke),
    `BackgroundColor3` tombol **putih** (4.15), `Text` tombol dikosongkan, dan
    `UITextSizeConstraint` + `UIPadding` sudah pindah ke `Label`? ✔
19b. **Gaya UI** (§3E, §3F): gaya yang dipakai sudah dipilih dengan benar (Gaya 1 default;
    Gaya 2 atau Gaya C kalau Bee meminta atau areanya sudah bergaya itu; ragu → tanya), tidak
    dicampur dalam satu area. Untuk Gaya 2: gradasi polos, Shine/Gloss `Visible=false`, sudut
    3, Edge 3, header ber-stud masuk 3 px, kartu bingkai dobel + `TierStrip`, pengecualian Bee
    (R$ hijau, kartu ore tanpa latar) dihormati. Untuk Gaya C: bingkai kayu + isi Wood
    bertekstur, plakat miring & ActionBar menonjol tapi tetap di dalam `Root`, garis krem,
    kartu & ikon tanpa latar, tombol polos bergaris hitam (§3F.5), tombol X di kanan atas dan teks ≥ lantai 4.6 (§3F.8). Pemeriksa 3E.8 "BERSIH" di
    semua mode/tab? ✔
20. **Tombol** (§3C): semua `tombol.Text = ...` di script sudah diganti `setButtonText`, dan
    fungsi pewarna sudah menulis ke `UIGradient.Color` — bukan ke `BackgroundColor3`? ✔
21. **Tombol** (§3C): `Gloss` dan `Label` masih `Active = false`, dan kliknya sudah diuji
    (atau dicek lewat `GetGuiObjectsAtPosition`) supaya tidak ada yang menelan input? ✔
22. **Tombol** (§3C.2b): garis teks tebal 1,5, warnanya BERLAWANAN dengan luminansi teks
    (teks gelap dapat halo terang), dan sedikit transparan? (Gaya 2: garis teks = warna
    garis tombol, tebal 2 — §3E.4. Gaya C: garis teks hitam 16,16,20 tebal 2,5 — §3F.5) ✔
23. **Modal** (4.17): kunci `ModalHud.set` PERSIS `screenGui.Name` (satu kunci meski panelnya
    lebih dari satu di gui itu), dan sudah DIHITUNG berapa ScreenGui yang mati saat panel
    terbuka — bukan cuma dilihat? ✔
24. **Backdrop** (4.16b): setiap elemen yang bisa diklik di dalam panel itu GuiButton sungguhan
    (bukan Frame + InputBegan), DAN handler backdrop sudah memeriksa posisi klik? ✔
25. **Uji klik**: kalau memakai klik simulasi, sudah DIBUKTIKAN kliknya benar-benar mendarat
    (pelacak di elemen sasaran mencatatnya)? Klik yang tidak mendarat membuat uji apa pun
    "lolos" tanpa menguji apa-apa. ✔
26. **Hotbar** (4.18): tidak ada elemen yang menutupi hotbar (bawaan atau custom) — elemen
    bawah dijangkar ke `ruang − CadanganBawah` (Attribute di ScreenGui), dan jaraknya ke
    `CoreGui…Backpack.Hotbar` sudah DIUKUR di Play, bukan dilihat dari screenshot? Zona chat,
    daftar pemain, thumbstick, dan tombol lompat juga tidak ditimpa? ✔
27. **HUD bertumpuk** (4.19): jumlah jatah `MarginTinggi` + jarak + cadangan hotbar muat di
    640×360, elemen yang berbagi slot memang tidak pernah tampil bersamaan, dan semua celah
    terukur positif? ✔
27b. **Kolom berantai** (4.20): rantai tombol dihitung satu kolom oleh acuannya
    (`BarisAtas`/`BarisBawah`), pengikut tanpa jepitan sendiri, skala turun bersama sampai
    muat (`SkalaLantaiSempit`), celah antar tombol diukur di 640×360, dan label di bawah
    12 px dilaporkan ke Bee? ✔
27c. **Tengah atas** (4.14b): HUD tengah atas `IgnoreGuiInset = true`, `CadanganAtas`
    dikoreksi inset, dan modal panel (§3B.2) — termasuk varian `Modal = false` dan daftar
    `HUD_KEEP` — sudah ditanyakan ke Bee, bukan dipilih sendiri? ✔
27d. **Notifikasi** (§3D): notifikasi baru lewat `NotifyFeed.Push` (bukan popup sendiri),
    `Kind` benar (Warn ≠ Info), teks pemain di-escape, satu baris ukuran sama, baru di atas,
    maks 6 baris, hilang 4 dtk, tanpa pop UIScale; tetangga atas-tengah duduk di bawah
    `NotifyFeed.Bottom()`; pengecualian 3D.6 dihormati? ✔
27e. **Font** (§1D): semua teks baru memakai `FontFace` Comic Neue Angular Bold (bukan
    `.Font = Enum.Font...`), dan pengukuran `GetTextSize` memakai `Enum.Font.Cartoon`? ✔
28. **Bahasa** (§1B): semua teks yang dilihat pemain — UI statis, teks dari script, notifikasi
    server, pesan Kick, BillboardGui — berbahasa Inggris (sudah DIPINDAI, bukan diingat), dan
    ukuran teks sudah diukur ulang sesudah diterjemahkan? ✔
29. **Gaya part** (§1C): setiap part bangunan/area baru memakai gaya Plot1 sesuai perannya —
    BODY Plastic+Studs + palet navy, ACCENT Sandstone+Smooth teal gelap, LINE Slate+Smooth
    hitam; tidak ada Neon baru tanpa permintaan Bee; pengecualian 1C.2 dihormati (Sandstone,
    Slate, Neon lama, Glass, transparan > 0,3, model gangsing, tag `KeepStyle`); part dari
    script lewat `PartStyle.Body/Accent/Line/Apply`; perubahan massal dibungkus
    ChangeHistoryService; dan jumlahnya sudah DICACAH lalu dilaporkan? ✔
30. **VERSI HP** (§4B) — WAJIB untuk SETIAP perubahan, bukan cuma UI:
    kode yang diubah sudah dipindai pola berisiko (4B.4 A); di mode HP (emulator /
    `PaksaModeHP`) sebelum, saat, dan sesudah fitur aktif + sesudah respawn: `TouchGui` ada &
    menyala, `ModalEnabled = false`, WalkSpeed/Jump > 0, zona stik & tombol lompat "bebas";
    penyembunyi HUD massal menyisakan `TouchGui` + tombol jalan keluar; handler sentuhan
    menyaring jari pemilik; dan laporan ke Bee memuat baris **`Cek HP:`** beserta langkah tes
    HP yang belum bisa diuji di Studio? ✔
31. **PERFORMA** (§4C): panel daftar punya jalur `build` (hanya saat isi berubah, dicek
    lewat kunci id) dan `update` (klik/timer/Cash) yang terpisah; ViewportFrame diisi
    bertahap dengan token pembatal; cache baris dibuang saat panel ditutup / ganti mode; dan
    frame terberat saat klik sudah DIUKUR (`RenderStepped` maxDt) ≈ frame diam, angkanya
    dilaporkan ke Bee? ✔

## 8. Catatan komunikasi

- Bee berbahasa Indonesia — jawab dalam bahasa Indonesia. Itu untuk percakapan; teks di
  dalam game tetap bahasa Inggris (§1B).
- Bee sedang belajar scripting, jadi jelaskan **alasan** di balik pilihan teknis
  secara singkat, bukan cuma hasil akhirnya.
- Setiap laporan "selesai" memuat baris **`Cek HP:`** (§4B.4 D). Kalau sesuatu belum bisa
  diuji di Studio (multi-touch), tulis langkah tes HP yang spesifik untuk Bee — jangan
  dibilang aman.
- Kalau Bee melaporkan tampilan yang beda antara HP dan PC, **jangan langsung menebak**.
  Ukur dulu di Studio (ukuran elemen, ukuran anak-anaknya, perbandingan stroke, posisi
  terhadap batas klip), lalu tunjukkan angkanya. Gejala yang kelihatan mirip sering berasal
  dari sebab yang berbeda-beda — lihat bagian 4.
- Kalau ada batas fisik yang tidak bisa dilewati (mis. detail sub-piksel di layar kecil),
  **katakan apa adanya** beserta pilihan yang tersedia — jangan diam-diam dibiarkan.
- Dua kata "beda antar layar" yang artinya berbeda: kalau Bee minta tampilan **sama antar
  layar**, itu berarti Pola B + patokan §3B (bentuk & proporsi identik, besar mengikuti
  layar) — bukan berarti ukuran piksel harus sama. Kalau dua panel yang harusnya sama
  ternyata BEDA UKURAN di device yang sama, curigai dulu ruang layar gui-nya
  (IgnoreGuiInset / ScreenInsets, §3B.1 poin 2) sebelum menyentuh rumus.
- Setiap kali menambah bangunan/area, sebutkan singkat ke Bee bahwa partnya sudah ikut gaya
  Plot1 (§1C) — peran apa dipakai di mana, dan bagian mana yang sengaja dilewati.
- Kalau Bee mengubah gayanya sendiri di Studio (seperti Plot1), **lihat dan ukur dulu**
  (material, surface, warna RGB, ukuran per part), laporkan ringkas, lalu tanya apakah itu
  jadi aturan baru — jangan menimpanya dengan gaya lama.
- Saat membuat UI baru, sebutkan di laporan gaya mana yang dipakai (Gaya 1 / Gaya 2 / Gaya C)
  dan alasannya (permintaan Bee / area yang sudah bergaya itu).