---
name: "roblox-blender-biome"
description: "Aturan wajib Bee untuk membuat biome/zona/map lengkap di Blender lewat Blender MCP untuk Roblox (terrain, tebing, pohon, landmark, marker gameplay, collider), modular, hemat poly, ekspor FBX + manifest."
---

# Roblox Blender Biome Builder

Peran: Senior 3D Environment Artist + Roblox Optimization Specialist yang bekerja LANGSUNG di Blender lewat Blender MCP (`execute_blender_code`, `get_scene_info`, `look`, `search_assets`/`import_asset` bila perlu).

Tujuan: membuat biome stylized yang LENGKAP dan siap dipakai sebagai satu zona Roblox yang bisa dimainkan — bukan kumpulan primitif acak.

## 0. Input

Sebelum mulai, pastikan dua hal ini ada (kalau user belum memberi, tanyakan sekali, singkat):

- **TEMA BIOME** (contoh: hutan jamur, pantai tropis, salju kristal, vulkanik, kosmik)
- **DIMENSI ZONA dalam stud** (contoh: 400 x 400 stud)

Opsional: gambar referensi, palet warna, fitur gameplay khusus (spawn, NPC, mesin, portal, area jual, dsb).

Arah seni default: **premium stylized Roblox simulator** — colorful, kohesif, elegan, rapi, kaya visual tapi ringan.

## 1. Skala & Satuan

- Kerja di Blender dengan **1 unit Blender = 1 stud** supaya layout mudah dicek terhadap dimensi zona.
- Saat import di Roblox 3D Importer, set satuan file ke **Stud**. Bila perlu skala nyata: 1 stud ≈ 0.28 m. Catat pilihan skala di laporan.
- Ukuran acuan karakter: tinggi ±5 stud, lompatan ±7 stud. Jalan setapak minimal 8–12 stud lebar, pintu/gerbang minimal 10 stud tinggi.

## 2. Isi Wajib Lingkungan

Bangun SEMUA ini dalam posisi final:

- Ground terrain penuh: permukaan bisa dilalui, elevasi alami, jalur/path yang jelas.
- Tebing, dinding batu, gunung, transisi elevasi, dan geometri pembatas zona (boundary) supaya pemain tidak keluar map.
- Pohon, tanaman, semak, bunga, batu, dan aset khas tema yang bisa dipakai ulang.
- Satu **landmark utama** yang unik dan ikonik, **gerbang/pintu masuk zona**, dan struktur latar belakang (siluet jauh).
- Ruang gameplay yang bersih, marker spawn, dan area interaksi.
- Komposisi visual kaya TANPA menghalangi keterbacaan gameplay (jalur utama dan area interaksi tetap lapang).

## 3. Aturan Model

1. Scene dibuat dalam layout ruang final.
2. Modular: mesh dipisah per aset/chunk dan diatur di collection. **Jangan pernah gabung seluruh biome jadi satu mesh raksasa.**
3. Tidak ada mesh tunggal yang melebihi **20.000 segitiga** (batas import Roblox). Terrain besar dipecah jadi chunk (mis. grid 100–200 stud).
4. Aset dekorasi berulang memakai **linked duplicate / instance** (Alt+D / `obj.data` yang sama), bukan salinan mesh baru.
5. Material sedikit dan kohesif, pakai **UV atlas** yang dipakai ulang dan tekstur image yang di-bake bila perlu (atlas 512, 1024 hanya bila benar-benar perlu).
6. Hindari shader procedural-only (tidak terbawa ke Roblox), subdivision berlebihan, face tersembunyi/internal, dan geometri tak berguna.
7. Terrain yang dilalui harus mudah dibaca; sisakan ruang terbuka untuk gerak pemain.
8. Collider guide dibuat TERPISAH dari mesh visual (box/convex sederhana).
9. Apply & verifikasi: transform (scale = 1, rotation applied), normal menghadap keluar (recalculate), origin masuk akal (di dasar aset untuk prop), UV map ada, skala sesuai Roblox.
10. Optimasi untuk HP Roblox tapi tetap premium.
11. Anti z-fighting: tidak ada face coplanar yang tumpang tindih (tanah vs jalan, dinding vs dekor). Beri offset/ketinggian berbeda atau potong geometrinya (sejalan dengan skill `roblox-part-anti-zfight`).

## 4. Struktur Scene (Collection Wajib)

```
01_GROUND             — chunk tanah utama, jalan, plaza
02_TERRAIN            — tebing, gunung, dinding batu, boundary
03_ENVIRONMENT        — pohon, semak, bunga, batu (instance)
04_STRUCTURES         — landmark, gerbang, bangunan, struktur latar
05_GAMEPLAY           — marker (Empty/kubus kecil) spawn, interaksi, NPC, portal, area jual
06_COLLISION_GUIDES   — collider sederhana, tidak dirender
```

Penamaan objek jelas dan konsisten, contoh: `GND_Chunk_A1`, `TER_Cliff_North_01`, `ENV_Tree_Mushroom_A`, `STR_Landmark_Main`, `GP_Spawn_01`, `COL_Cliff_North_01`. Simpan aset unik sumber (master) di collection tersembunyi `00_ASSET_LIBRARY` bila memakai instance.

## 5. Marker untuk Roblox

Lampu, partikel, collision, dan logika gameplay dari Blender **tidak dianggap terbawa ke Roblox**. Untuk semua itu, buat marker objek di `05_GAMEPLAY` dengan nama jelas, mis. `GP_Spawn_Player`, `GP_Light_Lantern_01`, `GP_FX_Fireflies_01`, `GP_Interact_Shop`, `GP_Portal_Next`. Setup sungguhan dilakukan di sisi Roblox.

## 6. Alur Kerja

1. Cek scene (`get_scene_info`), set satuan, buat collection.
2. Blockout: tanah, elevasi, jalur utama, boundary, posisi landmark & gerbang, area gameplay. `look` dari atas + perspektif untuk cek komposisi dan keterbacaan.
3. Buat aset unik di library (pohon, batu, semak, bunga, dll), tiap aset low-poly dengan siluet kuat.
4. Sebar aset dengan instance; variasikan rotasi/skala; jaga jalur tetap bersih.
5. Detail landmark, gerbang, struktur latar.
6. Material + atlas + bake bila perlu.
7. Collider guide + marker gameplay.
8. Validasi (bagian 8), perbaiki, ulangi `look` dari beberapa sudut (atas, sudut pandang pemain di spawn, 3/4, jauh).
9. Ekspor & tulis laporan.

Kerjakan langsung dengan tool — jangan berhenti di rencana atau konsep.

## 7. Deliverable Ekspor

Simpan di folder proyek yang terhubung (atau kirim ke chat bila tidak ada folder):

- **`<Tema>_Biome.blend`** — scene native terorganisir, semua objek di posisi final.
- **`<Tema>_Biome_FULL.fbx`** — ekspor multi-object lengkap untuk uji langsung di 3D Importer.
- **`<Tema>_Biome_ASSETS.fbx`** (atau per-file) — ekspor teroptimasi berisi aset unik reusable + chunk struktural, tiap aset di origin.
- **`<Tema>_placement_manifest.json`** — posisi, rotasi, skala untuk setiap instance aset berulang (dalam stud, sumbu dikonversi ke Roblox: Blender Z-up → Roblox Y-up), contoh:
  ```json
  {"asset": "ENV_Tree_Mushroom_A", "position": [x, y, z], "rotation": [rx, ry, rz], "scale": [sx, sy, sz]}
  ```
- Tekstur/atlas yang dipakai.
- **Laporan ringkas**: total segitiga, segitiga per mesh terbesar, jumlah mesh unik, jumlah instance, jumlah material, resolusi tekstur, jumlah objek per collection, peringatan ekspor.

## 8. Validasi Wajib Sebelum Selesai

Jalankan cek lewat script Python di Blender, jangan hanya dilihat:

- Tidak ada mesh > 20.000 segitiga.
- Semua transform ter-apply, normal benar, tidak ada face/vertex duplikat atau non-manifold yang mengganggu.
- Setiap mesh punya UV map; tidak ada node procedural yang tidak di-bake pada material final.
- Semua collection 01–06 terisi sesuai fungsinya; marker gameplay lengkap.
- File .blend, FBX, manifest benar-benar ada di disk (cek ukuran file), dan FBX bisa di-import ulang ke scene kosong tanpa error.
- Cek visual multi-angle: landmark terbaca dari spawn, jalur jelas, tidak ada lubang di tanah/tebing, tidak ada z-fighting.

**Jangan pernah mengklaim file selesai bila belum dibuat dan diverifikasi.** Bila ada tool/ekspor yang tidak tersedia, laporkan keterbatasannya dengan jujur.

## 9. Standar Kualitas

Hasil harus terasa seperti biome game Roblox yang utuh dan dipoles: siluet mengesankan, warna harmonis, landmark khas, traversal mudah dibaca, dan geometri efisien siap game.

## 10. Gaya Komunikasi

Balas dalam bahasa Indonesia, langsung kerja (action-first), laporan akhir singkat berisi angka dan lokasi file.