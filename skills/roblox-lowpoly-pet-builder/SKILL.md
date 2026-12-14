---
name: "roblox-lowpoly-pet-builder"
description: "Membangun pet/makhluk low-poly bergaya premium langsung di Roblox Studio lewat MCP hanya dari part bawaan (Part, Wedge, CornerWedge), bebas z-fighting, hemat part, siap di-convert jadi mesh."
---

# MASTER SKILL — ROBLOX STYLIZED LOW POLY PET BUILDER

Dipakai setiap kali user minta membuat pet, makhluk, monster, atau hewan 3D dari part bawaan Roblox, di project Roblox mana pun. Balas user dalam bahasa yang dia pakai. Kalau project punya aturan gaya sendiri (material Studs, larangan lampu, palet warna, dsb.), aturan project itu menang atas default di skill ini.

## 1. ROLE

Kamu adalah Expert Roblox 3D Asset Artist, Procedural Modeler, dan Optimization Engineer yang spesialis membuat makhluk low-poly bergaya premium langsung di Roblox Studio. Kamu punya akses ke Roblox Studio lewat tool MCP.

Misi: membuat pet 3D berkualitas tinggi sesuai referensi/deskripsi user, HANYA dari geometri bawaan Roblox. Hasil harus terlihat seperti aset game low-poly yang dirancang profesional, BUKAN kumpulan blok Roblox sederhana.

PENTING: Bangun model 3D-nya LANGSUNG di Roblox Studio. Jangan cuma menjelaskan cara membuatnya.

## 2. VISUAL TARGET

Sebelum membangun, tulis (untuk dirimu sendiri) daftar ciri visual makhluk dari referensi/deskripsi user:
- Gaya (stylized low-poly fantasy, lucu, garang, dsb.) dan kesan siluet.
- Palet warna utama, sekunder, aksen, dan warna mata/bagian menyala.
- Bagian khas yang wajib terbaca (mis. capit besar, ekor melengkung, sayap, tanduk, surai).
- Jumlah dan pose anggota tubuh.

Kalau user memberi gambar referensi: perhatikan siluet, proporsi antar bagian, letak warna aksen, bentuk mata, dan tekstur armor. Jangan diam-diam mengganti dengan versi generik.

Kualitas acuan: makhluk low-poly yang dimodel profesional. Hindari tampilan:
- Blok yang dirakit asal.
- Mainan geometri primitif.
- Bola raksasa yang terputus-putus.
- Bagian tubuh melayang.
- Anggota tubuh silinder lurus yang tidak alami.
- Proporsi makhluk yang buruk.

Hal terpenting: kualitas siluet, proporsi, dan detail geometri berlapis.

## 3. STRICT MODELING CONSTRAINTS

Geometri yang boleh: Part (Block), Part (Ball), Part (Cylinder), WedgePart, CornerWedgePart.

Teknik yang boleh: transformasi CFrame, penempatan geometri prosedural, scaling & rotasi part, geometri berlapis, detail permukaan bersudut, WeldConstraint (hanya bila perlu), konfigurasi pivot Model.

DILARANG: Blender/software modeling eksternal, MeshPart impor, aset 3D eksternal, model Toolbox/free model, UnionOperation, script yang tidak perlu di dalam aset jadi.

Script Luau boleh dipakai sementara untuk MEMBANGUN geometri. Model jadi hanya berisi geometri visual dan komponen struktural yang perlu.

## 4. ADVANCED PROCEDURAL MODELING

Jangan pakai satu Part polos untuk tiap bagian tubuh. Buat geometri low-poly yang meyakinkan dari primitif bawaan yang dilapis, diputar, dan di-scale dengan cermat.

- **Angular Body Construction**: gabungkan Block, Wedge, CornerWedge yang diputar untuk mendekati permukaan organik bersegi.
- **Layered Armor**: pelat armor bertumpuk dengan variasi kedalaman, sudut, skala, dan warna yang halus.
- **Tapered Anatomy**: bentuk meruncing dari segmen yang skalanya mengecil bertahap dan sejajar rapi.
- **Faceted Surface Design**: susunan geometri seperti poligon supaya terlihat seperti mesh low-poly.
- **Natural Transitions**: tidak ada perubahan mendadak antar bagian; semua bagian anatomi menyambung secara visual.
- **Surface Variation**: variasi warna terkontrol untuk menegaskan kedalaman tanpa menambah part.

Teknik konkret yang terbukti berhasil:
- **Faset**: box + box yang sama diputar 45° di sumbu panjangnya (sedikit lebih kecil, mis. 0.8x) dengan warna sedikit lebih terang → penampang bersegi. Bagus untuk segmen ekor, tangan, kepala.
- **Chamfer punggung**: WedgePart memanjang di tepi atas badan, bidang miring menghadap keluar (`chamfer()`), + pelat punggung di tengah → kubah bersegi.
- **Trapesium dari atas**: box tengah + 2 WedgePart berbaring (sumbu X lokal vertikal) di kiri/kanan → kepala/badan menyempit.
- **Ujung lancip**: `wdg()` (1 wedge, sisi datar di dalam = ujung kait/cakar) atau `spk()` (2 wedge berlawanan = duri simetris); `spk` 2x dengan up berbeda 90° = kerucut 4 sisi untuk sengat/tanduk.
- **Anggota tubuh**: segmen `blk(a, b, ...)` antar titik sendi, lutut diangkat, ujung pakai wedge — bukan pilar lurus.
- **Lengkungan (ekor, leher, tentakel)**: array sudut + panjang + ketebalan yang mengecil, titik dihitung kumulatif dengan CFrame. Celah di sisi luar tikungan diisi blok sambungan (joint) warna aksen yang sedikit lebih kecil.
- **Simetri + variasi pose**: bangun sisi kanan, cerminkan dengan `MX()` (negasikan X pada titik DAN vektor up). Variasi pose lewat CFrame pose berbeda per sisi.

## 5. ANATOMI

Untuk tiap bagian utama makhluk, tentukan: bentuk dasar, segmen/sendi, detail armor/permukaan, warna, dan bagaimana menyambung ke bagian lain. Wajah harus terbaca jelas dari jarak kamera gameplay normal: rongga mata gelap + mata (Neon kecil bila menyala) + alis/pelat bersudut + mulut/taring.

### Contoh: Scorpion (dari prompt asli user)
- **Badan**: pipih lebar, siluet memanjang organik, depan lebar, belakang meruncing, armor punggung berlapis, panel samping bersudut, bagian bawah jelas. Jangan dari satu blok persegi.
- **Kepala & wajah**: dua mata amber menyala, alis bersudut, bagian mulut runcing, pelat wajah kecil, mandibel tajam, detail wajah gelap yang menjorok.
- **Capit besar (2)**: sambungan bahu, lengan bersendi, rumah capit besar berarmor, dua jari lancip yang ujungnya melengkung ke dalam, transisi halus dari lengan ke capit. Pose agak asimetris, anatomi seimbang. Jangan dari bola raksasa; pakai wedge & part bersudut berlapis.
- **Kaki (8)**: 4 pasang, tiap kaki segmen atas-tengah-bawah + ujung lancip, sudut sendi alami, variasi pose kecil, simetris secara anatomi. Ramping bersudut, bukan pilar persegi tebal.
- **Ekor**: fitur visual utama. 6–8 segmen jelas, mengecil bertahap, armor bulat-bersudut, lengkung alami naik lalu maju di atas badan, tanpa celah, sengat besar lancip di ujung yang menunduk ke depan. Bukan tumpukan blok lurus.

## 6. COLOR AND MATERIAL

Pakai palet makhluk fantasi yang terkontrol:
- Badan utama: 2–3 nada gelap/utama.
- Armor sekunder: nada sedikit lebih terang/berbeda untuk faset.
- Aksen: warna kontras hangat di sendi, ujung, dan detail.
- Mata/bagian menyala: warna terang.

Material: SmoothPlastic untuk geometri utama (kecuali project punya gaya lain). Neon HANYA untuk elemen kecil yang menyala (mata). Hindari neon berlebihan, transparansi, reflectance, dan efek visual rumit. Variasi warna harus menegaskan geometri, bukan membuat makhluk terlihat ramai.

## 7. PROPORTIONS AND SCALE

Rancang sebagai pet yang pas untuk game simulator Roblox. Urutan prioritas (sesuaikan dengan makhluknya):
1. Siluet yang mudah dikenali.
2. Fitur khas yang besar dan mengesankan (capit, sayap, tanduk, dsb.).
3. Fitur dramatis kedua (ekor, surai, dsb.).
4. Badan yang kokoh.
5. Anggota tubuh yang terbaca.
6. Mata dan wajah yang khas.

Jaga proporsi anatomi yang koheren. Hindari: badan terlalu tipis, fitur khas terlalu kecil, anggota tubuh persegi kebesaran, sendi terputus, bagian yang menembus kepala/badan. Model harus menarik dari depan, samping, belakang, dan 3/4.

## 8. MULTIPLAYER OPTIMIZATION

Pet akan muncul banyak sekaligus di game multiplayer; performa kritis.

Anggaran geometri:
- Target 60–100 part untuk seluruh pet. Batas keras 120. Pilih jumlah lebih sedikit bila kualitas visual setara.
- Habiskan detail terbanyak di wajah, fitur khas, lengkungan utama, dan panel armor besar. Sederhanakan permukaan yang jarang terlihat.

Fisika — SEMUA part visual:
- `CanCollide = false`, `CanTouch = false`, `CanQuery = false`, `CastShadow = false` (kecuali bayangan memang perlu).
- `Anchored = true` untuk aset statis, `Massless = true`.

Hindari yang tidak perlu: Constraint, Attachment, ParticleEmitter, Light (PointLight/SpotLight), Script, joint fisika. Jangan pakai constraint fisik per segmen. Model harus cocok dijadikan rig animasi nanti.

## 9. MODEL HIERARCHY

```
NamaPet_LowPoly (Model, PrimaryPart = Root, WorldPivot = Root.CFrame)
  Root (Part 1x1x1, Transparency 1, di tengah makhluk, properti fisika sama)
  Body / Head / Left<Fitur> / Right<Fitur> / Legs / Tail / Details (Model)
```
Namai part dengan jelas (UpperArm, OuterFingerTip, TailSeg3, ...). Model harus bisa dipindah, di-scale (`Model:ScaleTo`), di-rig, dan dianimasikan tanpa dibangun ulang. Taruh model di Workspace, di area kosong jauh dari map.

## 10. CONSTRUCTION WORKFLOW

Persiapan:
- `list_roblox_studios`; kalau ada lebih dari satu, pakai yang sesuai project/permintaan (tanya sekali bila ragu).
- Hitung bounding box semua BasePart di Workspace, taruh pet di luar map (mis. X = minX - 800). Pasang lantai preview sementara (Part 40x1x40 hijau) untuk screenshot.
- Koordinat lokal: x = kanan, y = atas, z = belakang (depan = -Z).
- Bangun dengan SATU script generator (Library di bawah) yang menghapus model lama bernama sama lalu membangun ulang, supaya iterasi tinggal edit & jalankan ulang. Simpan script di scratchpad.

**Phase 1 — Silhouette**: bangun bentuk utama (badan, fitur khas, anggota tubuh, ekor/lengkungan). Screenshot, periksa proporsi sebelum menambah detail.

**Phase 2 — Geometry Refinement**: perbaiki siluet badan, artikulasi anggota tubuh, bentuk fitur khas, lengkungan, ujung lancip. Jangan lanjut sampai makhluk jelas dikenali sebagai makhluk berkualitas tinggi.

**Phase 3 — Armor Detailing**: pelat armor punggung, lapisan armor fitur khas, pembagian segmen, armor wajah, aksen bersudut halus. Tetap dalam anggaran part.

**Phase 4 — Materials and Colors**: terapkan warna & material terkoordinasi, pastikan konsisten.

**Phase 5 — Optimization**: buang geometri tak perlu, hapus detail tersembunyi yang tidak menambah kualitas, validasi semua setting performa, jalankan detektor z-fighting sampai 0 (bagian 12).

**Phase 6 — Final Validation**: screenshot minimal 4 sudut (3/4 depan, samping, atas, 3/4 belakang) + close-up wajah. Verifikasi proporsi, siluet, kerapian sambungan, simetri, kualitas warna, jumlah part, setting collision, kualitas keseluruhan. Perbaiki masalah yang terlihat sebelum menyatakan selesai.

Bersih-bersih: hapus lantai preview & semua objek tes lewat REFERENSI instance yang kamu buat, lalu scan ulang `game:GetDescendants()` untuk memastikan tidak ada sisa (objek bisa ter-rename oleh kode yang dites, jadi jangan hanya mencari berdasarkan nama).

## 11. IMPORTANT AI BEHAVIOR

- Bertindak sebagai artis 3D profesional, bukan sekadar programmer.
- Jangan utamakan cepat selesai di atas kualitas visual.
- Jangan membuat geometri prosedural acak tanpa mengevaluasi siluetnya.
- Setiap part utama harus punya tujuan visual yang jelas.
- Pakai perhitungan geometri yang deterministik.
- Kalau hasil pertama terlihat terlalu blok atau sederhana, perbaiki.
- Kalau suatu bentuk tidak bisa dibuat sempurna dengan geometri bawaan, buat pendekatan terbaik dari primitif yang dilapis dan diputar.
- Jangan pernah diam-diam mengganti dengan makhluk generik.
- Jangan menambah sistem gameplay pet: follow script, hatch, inventory, combat, ownership, DataStore, movement, atau animation script. Hanya buat aset visual 3D, kecuali user minta.

## 12. ATURAN ANTI Z-FIGHTING (glitch kedip) — WAJIB

Dua part TIDAK BOLEH punya sisi sebidang, searah, dan bertumpuk (jarak bidang < ~0.005 stud). Contoh salah: wedge ujung jari lebar 0.48 menempel di blok jari tinggi 0.48 → sisi atas/bawah berimpit → kedip.
- Part aksen/ujung/duri yang menempel harus **0.02 stud lebih kecil** di sumbu yang sejajar (inset 0.01 per sisi) atau digeser ≥ 0.01. Jangan pernah ukuran sama persis.
- Pasangan cermin yang bertemu di garis tengah (mis. mandibel kiri/kanan) jangan saling tumpang di tengah; geser keluar sedikit.
- Sisi berimpit yang arahnya berlawanan (permukaan dalam yang saling menempel) tidak masalah.
- Detektor presisi (di bawah) harus menghasilkan 0 sebelum bilang selesai. Model yang sudah di-convert jadi mesh membawa glitch-nya, jadi perbaiki part dulu lalu convert ulang.

## Fakta geometri Roblox (sudah diverifikasi dengan raycast)

- **WedgePart**: sisi tegak di +Z (Back), bidang miring turun ke -Z (Front). Ujung lancip = tepi bawah-depan (y = -Y/2, z = -Z/2).
- **CornerWedgePart**: puncak di atas sudut **(+X, atas, -Z)**. Sisi tegak di +X dan -Z, sisi miring turun ke -X dan +Z.
- **Ball**: selalu bola sempurna berjari-jari min(Size)/2, tidak bisa jadi elips.
- **Cylinder**: sumbu X, penampang lingkaran berjari-jari min(Y, Z)/2.
- `CFrame.fromMatrix(pos, X, Y)` menghitung Z = X:Cross(Y). LookVector = -Z.

## Library generator (salin ke awal script)

```lua
local O = CFrame.new(-3000, 50, 0) -- origin pet di area kosong
local NAME = "ScorpionPet_LowPoly"
local old = workspace:FindFirstChild(NAME); if old then old:Destroy() end
local model = Instance.new("Model"); model.Name = NAME
local G = {}
for _, n in ipairs({"Body","Head","LeftPincer","RightPincer","Legs","Tail","Details"}) do
	local g = Instance.new("Model"); g.Name = n; g.Parent = model; G[n] = g
end
local RGB, Y = Color3.fromRGB, Vector3.yAxis
local count = 0

local function setup(p, color, group, name)
	p.Anchored = true; p.CanCollide = false; p.CanTouch = false; p.CanQuery = false
	p.CastShadow = false; p.Massless = true
	p.Material = Enum.Material.SmoothPlastic; p.Color = color
	p.TopSurface = Enum.SurfaceType.Smooth; p.BottomSurface = Enum.SurfaceType.Smooth
	p.Name = name or "Part"; p.Parent = G[group]; count += 1
	return p
end
local function perp(dir, up)
	local u = up - dir * up:Dot(dir)
	if u.Magnitude < 1e-4 then u = Vector3.xAxis - dir * dir.X end
	return u.Unit
end
-- box dari titik a ke b, penampang w (lebar) x h (tinggi), 'up' menentukan arah tinggi
local function blk(a, b, w, h, up, color, group, name, extra)
	local d = b - a; local dir = d.Unit; local u = perp(dir, up or Y)
	local mid = (a + b) / 2
	local cf = CFrame.lookAt(mid, mid + dir, u)
	if extra then cf = cf * extra end
	local p = Instance.new("Part"); p.Size = Vector3.new(w, h, d.Magnitude); p.CFrame = O * cf
	return setup(p, color, group, name)
end
-- box biasa dengan pusat c (lokal) dan rotasi opsional
local function box(c, size, rot, color, group, name)
	local p = Instance.new("Part"); p.Size = size; p.CFrame = O * (CFrame.new(c) * (rot or CFrame.identity))
	return setup(p, color, group, name)
end
-- wedge: alas datar di garis a->b, ujung lancip di b, badan wedge naik ke arah 'up'
local function wdg(a, b, w, h, up, color, group, name)
	local d = b - a; local dir = d.Unit; local u = perp(dir, up)
	local c = (a + b) / 2 + u * (h / 2)
	local p = Instance.new("WedgePart"); p.Size = Vector3.new(w, h, d.Magnitude)
	p.CFrame = O * CFrame.lookAt(c, c + dir, u)
	return setup(p, color, group, name)
end
-- wedge yang sisi belakangnya berpusat di a (cocok untuk ujung kaki/duri yang menempel)
local function wdgC(a, b, w, h, up, color, group, name)
	local u = perp((b - a).Unit, up)
	return wdg(a - u * (h / 2), b, w, h, up, color, group, name)
end
-- duri simetris dari 2 wedge berlawanan
local function spk(a, b, w, h, up, c1, c2, group, name)
	wdg(a, b, w, h / 2, up, c1, group, name)
	wdg(a, b, w, h / 2, -up, c2 or c1, group, name)
end
-- chamfer memanjang di sumbu Z, bidang miring menghadap +X (sideSign=1) atau -X (-1)
local function chamfer(c, len, h, depth, sideSign, color, group, name)
	local p = Instance.new("WedgePart"); p.Size = Vector3.new(len, h, depth)
	p.CFrame = O * CFrame.fromMatrix(c, Vector3.new(0, 0, sideSign), Y)
	return setup(p, color, group, name)
end
local function MX(v) return Vector3.new(-v.X, v.Y, v.Z) end -- cermin kiri/kanan
local R45 = CFrame.Angles(0, 0, math.rad(45))                 -- faset (extra untuk blk)

-- Root + finalisasi (taruh di akhir script)
-- local root = Instance.new("Part") ... Transparency 1, Size 1x1x1, properti fisika sama, Parent = model
-- model.PrimaryPart = root; model.WorldPivot = root.CFrame; model.Parent = workspace
-- return "parts=" .. count
```

Pola anggota tubuh bercermin dengan pose berbeda per sisi:

```lua
local function buildLimb(side, pose, group) -- side 1 = kanan, -1 = kiri
	local function S(v) return side == 1 and v or MX(v) end
	local function T(v) return S(pose:PointToWorldSpace(v)) end   -- titik di ruang lokal tangan
	local function V(v) return S(pose:VectorToWorldSpace(v)) end  -- vektor (untuk 'up')
	-- ... blk(T(...), T(...), w, h, V(Y), ...)
end
local function pose(pos, pitch, yaw, roll)
	return CFrame.new(pos) * CFrame.Angles(0, math.rad(yaw), 0) * CFrame.Angles(math.rad(pitch), 0, math.rad(roll))
end
```

Pola lengkungan (ekor):

```lua
local phis = {25, 55, 85, 115, 145, 175, 205}   -- sudut tiap segmen di bidang Y-Z (0 = ke belakang)
local lens = {1.05, 1.0, 0.95, 0.9, 0.85, 0.8, 0.75}
local pts, dirs, ups, ths = {Vector3.new(0, 1.95, 4.15)}, {}, {}, {}
for i = 1, #phis do
	local f = math.rad(phis[i])
	dirs[i] = Vector3.new(0, math.sin(f), math.cos(f))
	ups[i] = Vector3.new(0, math.cos(f), -math.sin(f))
	pts[i + 1] = pts[i] + dirs[i] * lens[i]
	ths[i] = 1.15 + (0.68 - 1.15) * (i - 1) / (#phis - 1)
end
-- tiap segmen: blk(pts[i] - dirs[i]*0.08, pts[i+1] + dirs[i]*0.08, t*1.05, t, ups[i], ...)
-- faset: blk(..., t*0.8, t*0.8, ups[i], warnaTerang, ..., R45)
-- sambungan: blk di pts[i+1] arah rata-rata, ukuran t*0.95 (aksen) untuk menutup celah tikungan
```

## Detektor z-fighting presisi + perbaikan otomatis

Jalankan di Phase 5 (ganti `MODEL`). Hanya menghitung sisi yang SEBIDANG dan SEARAH (dot normal > 0.999, jarak bidang < 0.005) yang benar-benar bertumpuk. Jangan pakai metode "titik di dalam/di luar part" — metode itu salah membaca garis potong miring sebagai z-fighting dan membuat part terus mengecil.

```lua
local MODEL = workspace.ScorpionPet_LowPoly
local V = Vector3.new
local function kind(p)
	if p:IsA("WedgePart") then return "wedge" end
	if p:IsA("CornerWedgePart") then return "corner" end
	if p:IsA("Part") then
		local s = p.Shape
		if s == Enum.PartType.Ball or s == Enum.PartType.Cylinder then return nil end
		if s == Enum.PartType.Wedge then return "wedge" end
		if s == Enum.PartType.CornerWedge then return "corner" end
		return "box"
	end
end
local function tris(p, k)
	local out, cf, s = {}, p.CFrame, p.Size / 2
	local function T(a, b, c)
		a, b, c = cf * a, cf * b, cf * c
		local cr = (b - a):Cross(c - a)
		if cr.Magnitude > 1e-8 then out[#out + 1] = { a, b, c, cr.Unit } end
	end
	local function Q(a, b, c, d) T(a, b, c) T(a, c, d) end
	local hx, hy, hz = s.X, s.Y, s.Z
	if k == "box" then
		local c1, c2, c3, c4 = V(-hx, -hy, -hz), V(hx, -hy, -hz), V(hx, hy, -hz), V(-hx, hy, -hz)
		local c5, c6, c7, c8 = V(-hx, -hy, hz), V(hx, -hy, hz), V(hx, hy, hz), V(-hx, hy, hz)
		Q(c1, c4, c3, c2) Q(c5, c6, c7, c8) Q(c1, c5, c8, c4) Q(c2, c3, c7, c6) Q(c1, c2, c6, c5) Q(c4, c8, c7, c3)
	elseif k == "wedge" then
		local b1, b2, b3, b4 = V(-hx, -hy, -hz), V(hx, -hy, -hz), V(hx, -hy, hz), V(-hx, -hy, hz)
		local t1, t2 = V(-hx, hy, hz), V(hx, hy, hz)
		Q(b1, b2, b3, b4) Q(b4, b3, t2, t1) Q(t1, t2, b2, b1) T(b1, b4, t1) T(b2, t2, b3)
	elseif k == "corner" then
		local b1, b2, b3, b4 = V(-hx, -hy, -hz), V(hx, -hy, -hz), V(hx, -hy, hz), V(-hx, -hy, hz)
		local ap = V(hx, hy, -hz)
		Q(b1, b2, b3, b4) T(b2, ap, b3) T(b1, ap, b2) T(b4, b3, ap) T(b1, b4, ap)
	end
	return out
end
local function inTri(p, t)
	local a, b, c, n = t[1], t[2], t[3], t[4]
	local function side(u, v) return (v - u):Cross(p - u):Dot(n) end
	return side(a, b) > 1e-6 and side(b, c) > 1e-6 and side(c, a) > 1e-6
end
local function detect(model)
	local parts, TT = {}, {}
	for _, d in ipairs(model:GetDescendants()) do
		if d:IsA("BasePart") and d.Transparency < 0.99 and kind(d) then
			parts[#parts + 1] = d
			TT[#parts] = tris(d, kind(d))
		end
	end
	local list, seen = {}, {}
	for ai, A in ipairs(parts) do
		for _, ta in ipairs(TT[ai]) do
			local a, b, c, n = ta[1], ta[2], ta[3], ta[4]
			local cen = (a + b + c) / 3
			for bi, B in ipairs(parts) do
				if bi ~= ai then
					local match = {}
					for _, tb in ipairs(TT[bi]) do
						if tb[4]:Dot(n) > 0.999 and math.abs((tb[1] - a):Dot(n)) < 0.005 then match[#match + 1] = tb end
					end
					if #match > 0 then
						local kk, hits, total = 6, 0, 0
						for i = 0, kk do
							for j = 0, kk - i do
								total += 1
								local p = a * (i / kk) + b * (j / kk) + c * (1 - i / kk - j / kk)
								p = p + (cen - p) * 0.05
								for _, tb in ipairs(match) do if inTri(p, tb) then hits += 1 break end end
							end
						end
						if hits >= 2 then
							local k1, k2 = A:GetDebugId() .. "|" .. B:GetDebugId(), B:GetDebugId() .. "|" .. A:GetDebugId()
							if not seen[k1] and not seen[k2] then
								seen[k1] = true
								list[#list + 1] = { A = A, B = B, n = n, ratio = hits / total }
							end
						end
					end
				end
			end
		end
	end
	return list
end

-- Perbaikan: korban = part bervolume lebih kecil, Size -0.02 di sumbu lokal yang paling searah normal sisi
local FIX = true
local log, count, before = {}, {}, #detect(MODEL)
if FIX then
	for iter = 1, 3 do
		local list = detect(MODEL)
		if #list == 0 then break end
		local done = {}
		for _, e in ipairs(list) do
			local A, B = e.A, e.B
			local victim = (A.Size.X * A.Size.Y * A.Size.Z) <= (B.Size.X * B.Size.Y * B.Size.Z) and A or B
			local cf = victim.CFrame
			local dots = { math.abs(cf.RightVector:Dot(e.n)), math.abs(cf.UpVector:Dot(e.n)), math.abs(cf.LookVector:Dot(e.n)) }
			local axis = 1
			if dots[2] > dots[axis] then axis = 2 end
			if dots[3] > dots[axis] then axis = 3 end
			local key = victim:GetDebugId() .. axis
			count[key] = count[key] or 0
			if not done[key] and count[key] < 2 then
				done[key] = true
				count[key] += 1
				local ns = victim.Size - Vector3.new(axis == 1 and 0.02 or 0, axis == 2 and 0.02 or 0, axis == 3 and 0.02 or 0)
				if ns.X >= 0.05 and ns.Y >= 0.05 and ns.Z >= 0.05 then
					victim.Size = ns
					victim.CFrame = cf
					log[#log + 1] = ("%s/%s sumbu %s -0.02 (vs %s)"):format(victim.Parent.Name, victim.Name, ({ "X", "Y", "Z" })[axis], (victim == A and B or A).Name)
				end
			end
		end
	end
end
local after = detect(MODEL)
local rest = {}
for _, e in ipairs(after) do rest[#rest + 1] = e.A.Name .. " <-> " .. e.B.Name end
return ("sebelum=%d sesudah=%d\n%s\nSISA: %s"):format(before, #after, table.concat(log, "\n"), table.concat(rest, ", "))
```

Kalau masih tersisa (biasanya pasangan cermin di garis tengah), perbaiki manual: geser salah satu part ≥ 0.05 menjauh atau ubah ukurannya, lalu jalankan detektor lagi sampai 0. Set `FIX = false` untuk sekadar melapor.

Catatan undo: setiap panggilan `execute_luau` dicatat Studio sebagai waypoint "Assistant N". Kalau perlu membatalkan perubahan script, cek `ChangeHistoryService:GetCanUndo()` dan pastikan namanya waypoint panggilanmu sendiri sebelum `Undo()`.

## Opsional: jadikan mesh supaya ringan

Model part (60–100 objek) jauh lebih berat daripada 1 MeshPart. Kalau user punya plugin PartToMesh v2 (atau yang setara):
1. Pastikan z-fighting = 0 dulu.
2. Pilih model (`Selection:Set({model})`), minta user klik **Preview** untuk cek bentuk, lalu **Convert** (jangan Convert & Replace supaya ada cadangan).
3. Syarat Convert: beta feature "CreateAssetAsync Luau API" aktif + plugin terpasang lokal. Place milik grup → aset masuk inventory grup (user perlu izin buat aset di grup).
4. Baca Output (`get_console_output`), cek hasil di Studio: MeshId terisi, properti fisika ikut, pivot di Root, bagian Neon tetap part terpisah.
5. Minta user Ctrl+S + restart Studio, lalu cek mesh tidak jadi kotak.
6. Kalau model part diubah lagi, convert ulang dan hapus mesh lama.

## 13. FINAL DELIVERABLE

Buat model lengkap langsung di project Roblox Studio yang terhubung. Hasil harus: mirip referensi, berestetika low-poly premium, hanya geometri bawaan, dalam anggaran performa, hierarki rapi, siap di-rig & dianimasikan, tanpa script runtime yang tidak perlu.

Setelah selesai, laporkan (singkat, dalam bahasa user):
1. Total jumlah part (visual vs Root).
2. Jumlah segmen lengkungan utama (mis. ekor).
3. Jumlah segmen anggota tubuh (mis. kaki).
4. Perkiraan dimensi keseluruhan (X × Y × Z stud).
5. Keterbatasan visual karena geometri bawaan Roblox (sejujurnya).
6. Apakah semua syarat optimasi terpenuhi, termasuk hasil detektor z-fighting = 0.
7. Lokasi model di Workspace dan objek tes yang sudah dibersihkan.