---
name: "roblox-ui-toggle-button"
description: "Aturan wajib Bee: setiap Toggle Button di UI Roblox (tombol di layar/HUD yang membuka-menutup panel, dan tombol ON/OFF) tanpa background dan tanpa outline tombol. Pakai saat membuat/mengedit tombol itu."
---

# Toggle Button WAJIB tanpa background & outline (keputusan Bee 2026-11-02)

Berlaku untuk **semua gaya UI** (Gaya 1, Gaya 2, Style C, Gaya D) dan semua proyek Bee.
Ini **pengecualian** dari aturan tombol biasa: misalnya Style C "tombol warna polos bergaris
hitam" (§3F di skill `roblox-ui-responsive`) dan tombol ber-stud Gaya D (`roblox-ui-gaya-d`)
TIDAK berlaku untuk toggle.
Aturan lain tetap berlaku bersama skill ini: Pola B, font SourceSansPro Heavy (standar sejak
2026-11-04, lihat `roblox-ui-gaya-d` §0), teks Inggris, UI dibuat manual di Explorer, cek HP (§4B),
performa (§4C).

## 1. Apa yang termasuk toggle (definisi Bee)

**Utama — tombol di layar GUI/HUD yang membuka & menutup panel**, misalnya tombol menu
MACHINES, UPGRADES, INDEX, SETTINGS, BAG, SHOP, PETS, dll. (ikon + label di HUD).
(Koreksi Bee 2026-11-02: versi pertama skill ini salah mengecualikan tombol menu HUD.)

Juga termasuk: tombol dua keadaan seperti ON/OFF di Settings, switch, checkbox, centang,
mute/unmute, show/hide, auto/manual.

BUKAN toggle (tetap ikut aturan tombol gayanya): tombol aksi di dalam panel (BUY, UPGRADE,
CLAIM), tombol tutup X, tab di dalam panel, tombol aksi tahan seperti PEEL. Bila ragu apakah
sebuah tombol HUD termasuk, tanyakan Bee.

Beri setiap toggle Attribute **`Toggle = true`** supaya bisa dipindai (§4).

## 2. Wajib

- `BackgroundTransparency = 1` **selalu**: saat diam, ON, OFF, hover, ditekan, dan aktif.
  `AutoButtonColor = false`.
- **Tanpa outline tombol:** tidak ada `UIStroke` dengan `ApplyStrokeMode = Border` di tombol
  atau di anak-anaknya (kecuali Badge, lihat bawah).
- **Tanpa latar tersembunyi:** tidak ada Frame latar, `Sheen`, `Gloss`, `Carve`, `StudBg`,
  track/knob berlatar, `UIGradient` latar, atau ImageLabel berbentuk kotak/pil di belakang
  toggle.
- **Yang tampil hanya isi:** ikon (ImageLabel / ViewportFrame tanpa latar) dan/atau label teks.
- **Badge notifikasi boleh** (Frame kecil bernama `Badge`, mis. bulatan merah "!"): itu
  penanda, bukan latar tombol. Pemindai melewatinya.
- **Keadaan ditunjukkan lewat isi**, bukan kotak (untuk toggle ON/OFF):
  - teks berganti (`ON` / `OFF`) DAN warnanya berganti, mis. ON hijau (80, 220, 100),
    OFF abu (170, 170, 170);
  - bila memakai ikon: ikon/`ImageColor3` ikut berganti.
  - Jangan hanya warna (aksesibilitas): teks atau bentuk ikon harus ikut berubah.
- **Stroke TEKS boleh dan dianjurkan** (`UIStroke` `ApplyStrokeMode = Contextual` pada label,
  warna gelap mis. 30, 16, 6, tebal ±2,5) supaya label terbaca di atas dunia 3D atau kayu.
  Itu garis huruf, bukan outline tombol.
- **Area sentuh tetap besar** walau kotaknya tidak terlihat: hit box tombol ≥ 44×44 px di
  layar terkecil (hitung dengan skala Pola B). Hit box boleh lebih besar dari isinya.
- **Feedback hover/tekan/aktif** lewat warna teks/ikon atau `UIScale` kecil, bukan latar.
- **Script** hanya mengubah `Text`, `TextColor3`, `ImageColor3` (dan ikon) saat nilainya
  berubah (§4C). Script tidak pernah memanggil fungsi pengecat tombol (mis. `UIKit.Paint`)
  pada toggle, tidak menyalakan `BackgroundTransparency`, dan tidak menambah UIStroke Border.

## 3. Contoh struktur (dibuat manual di Explorer)

Tombol menu HUD:

```
UpgradesButton     TextButton  BackgroundTransparency 1, AutoButtonColor false, Toggle = true
                   ukuran sel grid (mis. 112x112) = hit box
  Icon             ImageLabel  BackgroundTransparency 1 (ikon di atas)
  Label            TextLabel   BackgroundTransparency 1, teks putih, di bawah ikon,
                   FontFace SourceSansPro Heavy, TextScaled + UITextSizeConstraint
    TextEdge       UIStroke    ApplyStrokeMode Contextual, warna gelap (garis huruf)
  Badge (opsional) Frame       penanda "!" (boleh berlatar)
```

Tombol ON/OFF:

```
EffectsToggle      TextButton  BackgroundTransparency 1, AutoButtonColor false, Toggle = true,
                   Size cukup untuk hit box >= 44 px di layar terkecil
  Label            TextLabel   BackgroundTransparency 1, Text "ON"/"OFF", TextColor3 hijau/abu
    TextEdge       UIStroke    ApplyStrokeMode Contextual
  Icon (opsional)  ImageLabel  BackgroundTransparency 1, ImageColor3 mengikuti keadaan
```

## 4. Verifikasi (wajib sebelum bilang selesai)

Jalankan pemindai ini (Edit mode pada StarterGui, atau Play client pada PlayerGui):

```lua
local root = game.StarterGui -- Play client: game.Players.LocalPlayer.PlayerGui
local bad, n = {}, 0
for _, gui in ipairs(root:GetDescendants()) do
	if gui:GetAttribute("Toggle") == true and gui:IsA("GuiButton") then
		n += 1
		if gui.BackgroundTransparency < 1 then
			table.insert(bad, gui:GetFullName() .. " : background")
		end
		if gui.AutoButtonColor then
			table.insert(bad, gui:GetFullName() .. " : AutoButtonColor")
		end
		for _, d in ipairs(gui:GetDescendants()) do
			local inBadge = d.Name == "Badge" or d:FindFirstAncestor("Badge") ~= nil
			if not inBadge then
				if d:IsA("UIStroke") and d.ApplyStrokeMode == Enum.ApplyStrokeMode.Border then
					table.insert(bad, d:GetFullName() .. " : outline")
				elseif d:IsA("GuiObject") and not d:IsA("TextLabel") and not d:IsA("ImageLabel")
					and not d:IsA("ViewportFrame") and d.BackgroundTransparency < 1 then
					table.insert(bad, d:GetFullName() .. " : hidden background")
				end
			end
		end
	end
end
return ("toggles %d | %s"):format(n, #bad == 0 and "BERSIH" or table.concat(bad, "\n"))
```

Lalu:

- klik nyata (user_mouse_input) satu toggle: panel terbuka / keadaan berganti;
- screenshot HUD di PC dan di mode sentuh, dan keadaan ON & OFF untuk toggle ON/OFF;
- ukur label terkecil di 640×360 (≥ 12 px) dan hit box (≥ 44 px) dengan skala terkecil;
- cek HP (§4B): toggle tidak menutup analog/Jump, tetap bisa ditekan;
- laporkan hasil pemindai ("BERSIH" atau daftar pelanggaran).

## 5. Toggle lama

Terapkan saat UI-nya disentuh, atau bila Bee meminta. Jangan mengubah semua toggle lama
secara massal tanpa ditanya. Buat backup di ServerStorage sebelum mengubah
(`Sebelum_ToggleTanpaLatar_<tanggal>`).

## Status

- ✅ PEEL A PLANET (2026-11-02): 4 tombol menu HUD (MACHINES, UPGRADES, INDEX, SETTINGS) dan
  2 toggle ON/OFF di Settings. Pemindai BERSIH (6 toggle). Backup
  `ServerStorage.Sebelum_ToggleTanpaLatar_2026_11_02`. UIController 0.9.3.