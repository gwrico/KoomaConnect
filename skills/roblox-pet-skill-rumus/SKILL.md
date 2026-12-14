---
name: "roblox-pet-skill-rumus"
description: "Aturan wajib Bee untuk rumus skill pet garden Steal A Fruit (gaya Grow a Garden): Dasar/PerKg/Batas, efek Golden/Rainbow, berat per Age. Pakai saat membahas/membuat/mengubah skill pet atau mutasi pet."
---

# Rumus Skill Pet (Steal A Fruit, gaya Grow a Garden)

Diputuskan Bee 2026-10-21. Dicocokkan dengan data Peacock GAG (cocok 100%).
Kode: `ReplicatedStorage.Shared.GardenPetConfig` (bagian `GardenPetConfig.Skills`, `StatValue`, `StatMaxKg`, `Buffed`, `SkillFor`).
Panduan lengkap di project doc `claude/rumus-mutasi-skill-pet-gaya-gag.md`.

## 1. Rumus satu statistik skill

    Nilai = (Dasar x Mut) + (PerKg x berat kg)   lalu dijepit ke Batas

- **Dasar** = nilai di 0 kg. **PerKg** = tambahan tiap 1 kg. **Batas** = Max (statistik naik) atau Min (jeda).
- Statistik naik (EXP, radius, peluang, bonus %, durasi): Mut polos 1 . Golden **1,1** . Rainbow **1,2**. PerKg positif.
- Statistik jeda (Interval): Mut polos 1 . Golden **0,9** . Rainbow **0,8**. PerKg negatif.
- Luck (x1,10 dst.): yang dihitung hanya bagian di atas x1 (Offset 1).
- **Mutasi HANYA mengubah Dasar.** PerKg & Batas sama untuk polos, Golden, Rainbow.
- BUKAN persen dari hasil akhir (bukan 554 x 20%). Contoh Peacock 8,6 kg: jeda polos 606 − 6x8,6 = 9:14; Rainbow 606x0,8 − 51,6 = 7:13.

## 2. Cara langsung memperkirakan efek Rainbow / Golden

1. **Bonus Rainbow = 20% x Dasar** (Golden 10%), angkanya TETAP di semua berat / Age.
2. **Rainbow = pet lebih berat**: tambahan kg = 0,2 x Dasar ÷ |PerKg| (Golden 0,1 x Dasar ÷ |PerKg|).
3. **Berat saat max** = (Batas − Dasar x Mut) ÷ PerKg. Rainbow sampai max lebih ringan; polos tetap bisa max tapi harus lebih berat.
4. Patokan GAG: Dasar ≈ 100 x |PerKg| -> Golden ≈ +10 kg, Rainbow ≈ +20 kg.
5. Statistik yang sebagian besar dari Dasar (mis. jeda 600 dtk) -> efek Rainbow BESAR. Statistik yang tumbuh banyak dari berat (Dasar kecil, PerKg besar, mis. EXP Candy Spider) -> efek Rainbow KECIL. Kalau ingin efek Rainbow lebih terasa: perbesar Dasar, kecilkan PerKg.

## 3. Berat dari Age

- Berat = BaseKg (0,8–2,0) x pengali kelas (Normal x1, Big x2, Huge x4, Titanic x6) x (1 + 0,1 x Age).
- Pet menetas di **Age 1** (sejak 2026-10-21). Mesin mutasi reset ke Age 1.
- Tambah berat per Age = berat Age 1 ÷ 11. **Age 100 = 10 x berat Age 1.**
- Pet acuan: Age 1 = **8,6 kg**, +0,78 kg per Age, Age 100 = **86 kg**.

## 4. Aturan Opsi B (Bee)

- Target: pet **Rainbow tepat max** di berat max skill (mis. Candy Spider 86 kg); pet polos di berat itu lebih lemah dan baru max kalau lebih berat.
- Nilai polos di 1 kg dipertahankan (= angka awal yang Bee berikan).
- Konversi dari "v1 di 1 kg -> Batas di K kg":
  - Naik: Dasar = (v1 x K − Batas) ÷ (K − 1,2)
  - Jeda: Dasar = (v1 x K − Batas) ÷ (K − 0,8)
  - PerKg = v1 − Dasar
- Statistik tanpa berat (Headless Pony Success 20%, Dart Frog Growth x3) TIDAK ikut mutasi.
- Pet Rainbow dari Premium Halloween Egg (`pet.Rainbow`) = SkillMult x2, terpisah dari mutasi mesin, dibiarkan (belum dibahas ulang).

## 5. Saat Bee membahas skill pet baru — langsung lakukan

1. Ubah usulan Bee ke Dasar / PerKg / Batas per statistik (pakai konversi bagian 4 kalau Bee memberi "angka 1 kg -> angka max di K kg").
2. Hitung dan tampilkan tabel **polos / Golden / Rainbow** di Age 1 (8,6 kg), Age 50 (46,9 kg), Age 100 (86 kg).
3. Tampilkan berat saat max untuk polos dan Rainbow, plus "Rainbow setara +X kg".
4. Beri catatan kalau efek Rainbow terlalu kecil/besar (aturan 2.5).
5. Hitung pakai skrip (python/Luau), jangan kira-kira. Jeda tampil m:ss (clock membulatkan ke atas).
6. JANGAN ubah kode sampai Bee bilang "gas". Bee sering minta "full diskusi".

## 6. Template kode (GardenPetConfig.Skills)

```lua
Nama_Pet = {
	Name = "Skill Name",       -- teks UI bahasa Inggris
	Kind = "KindBaru",
	Stats = {
		Interval = down(Dasar, -PerKg, Min), -- jeda (detik)
		XP = up(Dasar, PerKg, Max),          -- statistik naik
		Luck = up(Dasar, PerKg, Max, 1),     -- luck: Offset 1
	},
},
```

- Fungsi `s.Interval(kg)`, `s.XP(kg)`, dst. dibuat otomatis dari Stats; versi mutasi lewat `GardenPetConfig.SkillFor(pet)`.
- Kind baru juga perlu ditambah di `SkillText` / `SkillShort` dan logika di `ServerScriptService.GardenPetSystem`.
- Backup dulu ke ServerStorage (`Sebelum_<Fitur>_<tanggal>`), uji di Play, cek console, catat ke project doc.

## 7. Contoh acuan

| Pet | Statistik | Dasar | PerKg | Batas | Polos @K | Rainbow @K |
|---|---|---|---|---|---|---|
| Peacock (GAG) | Jeda | 606 | −6 | min 15 | 86 kg: 1:30 | 0:15 (max di 78 kg) |
| Candy Spider | Jeda | 605,458 | −5,45775 | min 15 | 86 kg: 2:17 | 0:15 |
| Candy Spider | EXP | 866,745 | +133,255 | max 12.500 | 86 kg: 12.326 | 12.500 |
| Headless Pony | Jeda | 605,303 | −5,30303 | min 60 | 80 kg: 3:02 | 1:00 |