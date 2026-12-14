---
name: "roblox-pemain-tembus"
description: "Aturan wajib Bee: di setiap game Roblox pemain tidak saling bertabrakan (NPC juga ditembus) lewat Collision Group. Pakai setiap membuat game, map, spawn, atau NPC baru."
---

# Pemain Tembus (aturan wajib Bee, 3 Des 2026)

Setiap game yang dibuat Claude untuk Bee WAJIB punya aturan ini sejak awal:
**antar pemain tidak bertabrakan**, dan **NPC (penjual, avatar toko, dll.) juga bisa ditembus pemain**.
Pemain tetap menapak tanah, naik tangga, dan menabrak dinding/bangunan seperti biasa.

## Cara yang benar
- Pakai **Collision Group** "Pemain" yang `CollisionGroupSetCollidable("Pemain", "Pemain", false)`.
- Grup Default TIDAK diubah, jadi pemain tetap bertabrakan dengan dunia.
- Semua BasePart karakter (badan, aksesori, rambut, alat yang dipegang) masuk grup, termasuk yang ditambahkan belakangan (`DescendantAdded`) dan setiap respawn (`CharacterAdded`).
- NPC: model ber-Humanoid yang bukan karakter pemain juga dimasukkan ke grup "Pemain".

## Cara yang SALAH (jangan)
- Mematikan `CanCollide` di badan pemain: pemain jatuh tembus tanah, dan Humanoid mengembalikan tabrakan badan secara otomatis.
- Mengubah tabrakan grup Default.

## Script baku (ServerScriptService.PemainTembus)
Sesuaikan folder NPC (`NPC_ROOTS`) dengan game-nya. Kalau game tidak punya NPC, kosongkan daftarnya.

```lua
-- PemainTembus (aturan wajib Bee): pemain tidak saling bertabrakan, NPC juga ditembus.
local Players = game:GetService("Players")
local PhysicsService = game:GetService("PhysicsService")

local GROUP = "Pemain"
local NPC_ROOTS = { "Pusat" } -- folder di Workspace yang berisi NPC (sesuaikan per game)

if not PhysicsService:IsCollisionGroupRegistered(GROUP) then
	PhysicsService:RegisterCollisionGroup(GROUP)
end
PhysicsService:CollisionGroupSetCollidable(GROUP, GROUP, false)

local function setPart(d)
	if d:IsA("BasePart") then d.CollisionGroup = GROUP end
end

local function bindModel(model)
	for _, d in ipairs(model:GetDescendants()) do setPart(d) end
	model.DescendantAdded:Connect(setPart)
end

local function onPlayer(p)
	p.CharacterAdded:Connect(bindModel)
	if p.Character then bindModel(p.Character) end
end
Players.PlayerAdded:Connect(onPlayer)
for _, p in ipairs(Players:GetPlayers()) do onPlayer(p) end

for _, name in ipairs(NPC_ROOTS) do
	task.spawn(function()
		local root = workspace:WaitForChild(name, 30)
		if not root then return end
		local done = {}
		local function bindNpc(h)
			local m = h.Parent
			if h:IsA("Humanoid") and m and m:IsA("Model") and not done[m] and not Players:GetPlayerFromCharacter(m) then
				done[m] = true
				bindModel(m)
			end
		end
		for _, d in ipairs(root:GetDescendants()) do bindNpc(d) end
		root.DescendantAdded:Connect(bindNpc)
	end)
end
```

## Wajib: uji sebelum lapor
Di playtest (Server):
1. Semua BasePart karakter pemain & NPC ber-`CollisionGroup == "Pemain"` (hitung yang bukan = 0).
2. `PhysicsService:CollisionGroupsAreCollidable("Pemain", "Pemain") == false` dan `("Pemain", "Default") == true`.
3. Uji fisik: taruh karakter tepat di posisi NPC, tunggu 1,5 dtk, pastikan tidak terdorong keluar dan tetap menapak tanah. Ambil screenshot.
4. Kalau memungkinkan, Bee bisa cek 2 pemain lewat Test -> Clients and Servers.

## Laporan ke Bee
Sertakan baris: **"Pemain tembus: aktif (grup Pemain, NPC ikut)"** dan hasil uji di atas.

Contoh penerapan pertama: place "Desa" (ServerScriptService.PemainTembus, NPC di Workspace.Pusat).