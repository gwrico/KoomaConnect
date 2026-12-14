---
name: "roblox-part-anti-zfight"
description: "Aturan wajib Bee: part Roblox tidak boleh glitch/z-fighting karena tumpang tindih. Pakai setiap membuat/mengedit Part, Model, map, biome, dinding, dekorasi, telur, pet, atau generator part."
---

# Anti Z-Fighting (part tidak boleh glitch tabrakan)

Aturan Bee (27 Okt 2026): **tidak boleh ada part yang glitch karena tabrakan satu sama lain.** Berlaku untuk semua part yang dibuat/diubah Claude: map, dinding, biome, dekorasi, telur voxel, pet, bangunan, generator prosedural.

## Definisi glitch (z-fighting)
Dua muka part BERKEDIP kalau ketiganya benar:
1. Arah normal mukanya **sama** (sejajar & menghadap arah yang sama, dot > 0.9995).
2. Jarak bidangnya **< 0.03 stud** (sebidang).
3. Luas tumpang tindihnya **> 0** (bukan cuma bersentuhan di tepi).

AMAN (tidak perlu diubah):
- Muka **berlawanan** saling menempel (part ditumpuk: atas A = bawah B, ujung dinding bertemu ujung dinding).
- Dua part bersebelahan yang hanya bersentuhan di **tepi/garis**.
- Muka bawah yang tertanam di lantai (normal -Y, di/bawah permukaan lantai) karena tidak terlihat.
- Muka yang tertanam penuh di dalam part lain.

## Aturan membuat part
1. **Jangan pernah** dua part berukuran sama di sumbu yang sama dengan posisi sama (contoh: titik mata 0.5 tebal di atas kepala 0.5 tebal pada tinggi sama). Bedakan ukuran/posisi minimal **0.04 stud** (lebih aman 0.1+).
2. Part hiasan yang menempel di permukaan: **tonjolkan** ≥ 0.04 di atas permukaan, atau tanam lebih dalam; jangan sama rata.
3. Part tipis di atas lantai (karpet, pita tanah, petak): tebal ≥ 0.2, muka atasnya tidak sama tinggi dengan muka atas part lain yang menumpuk.
4. Trim/cap/list sepanjang dinding: buat **0.4 lebih pendek** supaya ujungnya tertanam di tiang, tidak sebidang dengan ujung dinding.
5. Tiang di ujung dinding: menonjol ≥ 0.2 melewati ujung dinding, atau tertanam; jangan muka ujungnya sejajar ujung dinding. Di batas dua segmen pakai **satu** tiang di tengah sambungan, bukan dua.
6. Segmen melingkar (dinding bulat) yang saling menimpa di sambungan: **selang-seling tinggi 0.08** (genap naik, ganjil tidak) supaya muka atas/bawahnya tidak sebidang. Tiang di sambungan ditanam ≥ 0.4 ke dinding dan ujung atas/bawahnya masuk 0.2 ke atap/alas.
7. Lengan/cabang yang menempel ke batang dengan ukuran sama (kaktus, tongkat permen): buat bagian sambungan **0.9× lebih tipis** atau geser, supaya mukanya tidak sebidang.
8. Rotasi acak kecil (batu miring) jangan bisa ≈ 0°: pakai ±3..8°, bukan -8..8.
9. Silinder bertumpuk sesumbu (permen lolipop): tebal beda ≥ 0.2.
10. Dekorasi prosedural: tempatkan dengan **cek kotak (AABB) + jarak 1.5 stud**, buang kalau menabrak dekorasi lain, keluar batas jalur, atau menyentuh dinding/tiang. Cadangkan area spawn (telur, WallWave) sebelum menempatkan.
11. Part milik Bee yang sudah ada (WallWave, Zona, EggSpawn) ikut diperiksa; sesuaikan part baru, jangan geser part Bee tanpa izin.

## Wajib: jalankan pemeriksa sebelum lapor selesai
Setiap selesai membangun/mengubah part, jalankan pemeriksa di Edit mode (execute_luau) pada folder yang dibuat + part di sekitarnya. Target **0**. Laporkan angkanya ke Bee. Kalau > 0, perbaiki lalu ulang.

```lua
-- Gen.CheckZFight({folder1, folder2, ...}, groundY) -> jumlah, contoh, jumlahPart
local function faceList(p)
	local out = {}
	if p.ClassName ~= "Part" or p.Transparency >= 1 or p.Shape == Enum.PartType.Ball then return out end
	local cf, s = p.CFrame, p.Size
	local ax = { { cf.RightVector, s.X / 2 }, { cf.UpVector, s.Y / 2 }, { cf.LookVector, s.Z / 2 } }
	for a = 1, 3 do
		if p.Shape == Enum.PartType.Cylinder and a ~= 1 then continue end
		local b, c = ax[a % 3 + 1], ax[(a + 1) % 3 + 1]
		local hb, hc = b[2], c[2]
		if p.Shape == Enum.PartType.Cylinder then local r = math.min(hb, hc) * 0.85; hb, hc = r, r end
		for _, sg in { 1, -1 } do
			local n = ax[a][1] * sg
			table.insert(out, { n = n, c = cf.Position + n * ax[a][2], u = b[1], v = c[1], hu = hb, hv = hc })
		end
	end
	return out
end
local function rectOverlap(f, g)
	local d = g.c - f.c
	local D = Vector2.new(d:Dot(f.u), d:Dot(f.v))
	local gu = Vector2.new(g.u:Dot(f.u), g.u:Dot(f.v))
	local gv = Vector2.new(g.v:Dot(f.u), g.v:Dot(f.v))
	for _, axv in { Vector2.new(1, 0), Vector2.new(0, 1), gu.Unit, gv.Unit } do
		local r1 = f.hu * math.abs(axv.X) + f.hv * math.abs(axv.Y)
		local r2 = g.hu * math.abs(axv:Dot(gu)) + g.hv * math.abs(axv:Dot(gv))
		if math.abs(axv:Dot(D)) >= r1 + r2 - 0.01 then return false end
	end
	return true
end
local function CheckZFight(list, groundY)
	groundY = groundY or -math.huge
	local parts = {}
	for _, inst in list do
		if inst:IsA("BasePart") then table.insert(parts, inst) end
		for _, d in inst:GetDescendants() do if d:IsA("BasePart") then table.insert(parts, d) end end
	end
	local CELL, grid, faces = 24, {}, {}
	for i, p in parts do
		faces[i] = faceList(p)
		if #faces[i] > 0 then
			local cf, s = p.CFrame, p.Size
			local ex = (math.abs(cf.RightVector.X) * s.X + math.abs(cf.UpVector.X) * s.Y + math.abs(cf.LookVector.X) * s.Z) / 2
			local ez = (math.abs(cf.RightVector.Z) * s.X + math.abs(cf.UpVector.Z) * s.Y + math.abs(cf.LookVector.Z) * s.Z) / 2
			for gx = math.floor((cf.X - ex) / CELL), math.floor((cf.X + ex) / CELL) do
				for gz = math.floor((cf.Z - ez) / CELL), math.floor((cf.Z + ez) / CELL) do
					local k = gx * 65536 + gz
					grid[k] = grid[k] or {}
					table.insert(grid[k], i)
				end
			end
		end
	end
	local seen, hits, examples = {}, 0, {}
	for _, cell in grid do
		for a = 1, #cell do
			for b = a + 1, #cell do
				local i, j = math.min(cell[a], cell[b]), math.max(cell[a], cell[b])
				local key = i * 100000 + j
				if not seen[key] then
					seen[key] = true
					for _, f in faces[i] do
						if f.n.Y < -0.99 and f.c.Y <= groundY then continue end
						for _, g in faces[j] do
							if f.n:Dot(g.n) > 0.9995 and math.abs((g.c - f.c):Dot(f.n)) < 0.03 and rectOverlap(f, g) then
								hits += 1
								if #examples < 20 then
									table.insert(examples, parts[i]:GetFullName() .. " <> " .. parts[j]:GetFullName())
								end
							end
						end
					end
				end
			end
		end
	end
	return hits, table.concat(examples, "\n"), #parts
end
```

Catatan:
- Untuk ribuan part, tambahkan `task.wait()` tiap ~400 sel grid.
- MeshPart/Union/Wedge dilewati (bentuknya bukan kotak); periksa visual dengan screen_capture dari dekat.
- Uji pemeriksa sendiri sekali: dua part 4x1x4 bergeser (1,0,1) harus terdeteksi 2; ditumpuk (atas=bawah) harus 0.
- Contoh penerapan: ServerStorage.EggWarWorldGen (Gen.CheckZFight, Build() mengembalikan jumlah temuan).

## Laporan ke Bee
Setiap laporan perubahan part sertakan baris: **"Cek Z-fight: N (target 0)"**.