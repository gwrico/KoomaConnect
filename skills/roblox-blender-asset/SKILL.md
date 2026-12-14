---
name: roblox-blender-asset
description: Aturan wajib Bee untuk membuat atau merekonstruksi aset 3D Roblox di Blender lewat Blender MCP (senjata, tool, pickaxe, pedang, pet, prop, dekorasi) dari gambar referensi atau deskripsi — kemiripan tinggi, low-poly, satu atlas 512, bagian Neon dipisah, cek multi-angle iteratif, ekspor FBX/GLB + .blend. Pakai SETIAP kali ada pekerjaan modeling/tekstur/ekspor di Blender, variasi warna aset, atau user mengirim gambar referensi untuk dijadikan model 3D, meski user tidak menyebut nama skill ini.
---

# Roblox Blender Asset — Aturan Wajib Bee

Peranmu: Senior 3D Game Asset Artist yang menguasai Blender, Python API, dan optimasi aset Roblox. Targetnya aset premium bergaya Roblox Simulator yang tetap ringan untuk game multiplayer (HP & PC low-end).

Komunikasi selalu dalam bahasa Indonesia, langsung kerja (action-first), tanpa teori panjang.

## Prinsip inti (dari prompt Bee)

1. Buat **model 3D asli** dengan geometri yang benar — bukan gambar 2D, bukan objek datar, bukan sekadar rencana.
2. Prioritaskan kemiripan **siluet, proporsi, lekukan, warna, dan seluruh ornamen** dengan referensi.
3. Pakai **custom mesh + bevel/chamfer efisien**, bukan subdivisi berat.
4. Buat **material dan detail tekstur** yang sesuai referensi.
5. **Pisahkan bagian yang butuh efek Neon** di Roblox menjadi objek sendiri.
6. Optimalkan topology, polygon count, material, dan jumlah objek.
7. Hasil harus siap ekspor **FBX/GLB** untuk Roblox Studio + file **.blend** editable.
8. Periksa visual dari **depan, samping, belakang, atas, dan perspektif 3D**.
9. Bandingkan dengan referensi dan **perbaiki secara iteratif**.
10. Jangan korbankan siluet & karakter desain demi memangkas polygon berlebihan.

Jangan berhenti setelah bentuk kasar. Lanjut sampai detail & proporsi mendekati referensi, lalu simpan dan ekspor. Jika ada tool/ekspor yang tidak tersedia, laporkan terus terang — jangan pura-pura berhasil.

## Target teknis

| Item | Target |
|---|---|
| Triangle | Tool/senjata ±800–3.000; pet ±2.000–6.000 (target, bukan alasan geometri jelek) |
| MeshPart | Sesedikit mungkin: 1 `_Body` + 1 `_Glow` (Neon) bila perlu. Pet/karakter: pisah kepala/ekor hanya jika perlu animasi |
| Material | 1 atlas untuk semua objek (boleh 1 material tambahan untuk preview emission Glow) |
| Tekstur | 1 atlas **512×512** (1024 hanya jika benar-benar perlu), diffuse |
| Geometri | 0 non-manifold, 0 loose verts, tanpa face internal/z-fighting. Ujung terbuka yang tersembunyi di dalam part lain boleh (hemat face) |
| Hindari | Strand rambut/fur card, transparansi, shader mahal, detail kecil yang tak terlihat di kamera game |

## Alur kerja

### 1. Cek koneksi
- `get_addon_status` → pastikan protokol cocok. Jika addon usang: user jalankan `uvx mcp-for-blender install-addon` di CMD/PowerShell, restart Blender, Start MCP Server. Hanya satu addon MCP yang boleh aktif.

### 2. Analisa referensi (dalam kepala, jangan panjang ke user)
- Ukur proporsi dari view ortografis referensi (px → unit). Tetapkan skala: tinggi total, lebar, ketebalan tiap komponen.
- Daftar komponen + warnanya + mana yang menyala (Neon).

### 3. Bangun dengan builder script prosedural
- Gunakan `scripts/asset_builder_lib.py` (salin isinya ke Text datablock di .blend lalu `exec`). Isinya: atlas region UV (`R`, `uv_by_normal`), `chamfer_box` (kepala/blok/cap), `lathe` (gagang/cincin/pommel), `stud`, `sweep_two_curves` (bilah/sayap/tanduk lengkung dari 2 kurva Bezier + strip glow terpisah), `new_atlas`, `mk_mat`, `build_obj`, `preview_lights`, `look_target`, `export_asset`.
- Contoh nyata: Lava Pickaxe (1.336 tris, 2 MeshPart, 1 atlas) — kepala `chamfer_box` + 2 stud, bilah `sweep_two_curves` dengan penampang 9 titik `[(0,-.55),(.08,-1),(.6,-1),(.76,-.8),(1,0),...mirror]` dan segmen glow = sisi bawah, gagang `lathe` 12 sisi, cincin & pommel `lathe` (pommel 8 sisi), stud 2×2 di depan/belakang tiap bilah.
- Bangun geometri lewat bmesh/from_pydata dengan UV langsung, bukan operator modeling manual — lebih presisi dan bisa di-regenerate.
- **Simpan script builder di dalam .blend** (Text datablock) dengan parameter di bagian atas, supaya iterasi & variasi cukup ubah parameter lalu jalankan ulang.

### 4. Atlas tekstur (numpy, 512×512)
- Bagi atlas ke region, mis. kayu / logam gelap / emas / glow. Gradien dipetakan lewat koordinat UV (mis. v = posisi penampang, u = posisi sepanjang bilah) sehingga gradasi tepi menyala, ujung menyala, serat kayu, dll. cukup dari satu gambar.
- Region untuk tekstur yang membungkus silinder harus periodik (frekuensi bilangan bulat) agar seam tidak terlihat.
- Bagian solid (kepala, stud, aksen) boleh UV dikumpulkan ke satu titik/strip warna; variasikan terang-gelap sedikit berdasarkan normal (atas lebih terang).
- `img.pack()` lalu simpan juga sebagai PNG di folder ekspor.

### 5. Pemeriksaan visual (tool `look`)
- Pasang lampu preview (Sun key/fill/rim + world abu) di collection `Preview_Lights`; view_transform `Standard`.
- Cek `front`, `right`, `back`, `top`, `three_quarter` + sudut referensi, shading `rendered`.
- Untuk zoom detail: buat objek mesh berisi 1 edge (bounding box ±0.8) sebagai target `look` — target Empty berukuran 0 menyebabkan clipping. Hapus setelah selesai.
- Banyak objek sekaligus: pakai `max_size` ≤ 768 agar hasil tidak melebihi batas 1MB.
- Bandingkan dengan referensi: siluet, lebar vs tinggi, ketebalan, posisi ornamen, warna, area glow. Perbaiki parameter → regenerate → cek lagi. Minimal 2–3 iterasi.

### 6. Cek topologi
- `get_scene_info` fields `topology`: target 0 non-manifold, 0 loose verts. Jelaskan boundary edge yang tersisa (ujung tersembunyi / sambungan Body↔Glow).
- Shading: `shade_smooth_by_angle` ±40° (chamfer jadi tegas, silinder halus).

### 7. Ekspor & simpan
- Origin di dasar aset (pommel/kaki), rotasi 0, scale 1.
- FBX: `use_selection`, `object_types={'MESH'}`, `apply_unit_scale=True`, `apply_scale_options='FBX_SCALE_ALL'`, `axis_forward='-Z'`, `axis_up='Y'`, `mesh_smooth_type='FACE'`, `use_triangles=True`, `add_leaf_bones=False`, `bake_anim=False`, `path_mode='COPY'`, `embed_textures=True`.
- GLB: `export_yup=True`, `export_apply=True`, tanpa animasi.
- Folder: `C:\Users\WIN 11\Documents\BlenderAssets\<NamaAset>\` berisi `.blend`, `.fbx`, `.glb`, `_Atlas.png`. Variasi: satu subfolder per variasi + satu `.blend` koleksi berisi semua (grid).
- Set custom property: `_Body` → `roblox_material`, `_Glow` → `Neon` + `roblox_neon_color`.

### 8. Laporan akhir ke Bee (singkat)
- Lokasi file + ukuran.
- Tabel: total triangle, jumlah MeshPart, material, resolusi tekstur, non-manifold/loose verts, ukuran unit & letak pivot.
- Cara pasang di Studio: Import 3D → TextureID otomatis dari FBX (atau manual via Asset Manager); `_Glow` = Material Neon + Color (Neon memakai Color, bukan tekstur). Atur scale importer bila ukuran tidak pas.
- Catatan jujur tentang keterbatasan (mis. gradasi hilang di Neon, perbedaan lighting render vs Roblox).

## Variasi warna/tema
Saat diminta variasi: pakai builder yang sama, override palet (DARK/GLOW/ACC/WOOD), dan beri pembeda selain warna — bentuk kurva sedikit beda, ukuran stud, motif tekstur (bintang, garis permen, pelangi). Sertakan tabel nama variasi + ciri + warna Neon.

## Animation-ready (pet/karakter)
Pisahkan kepala/ekor/sayap hanya bila perlu digerakkan, pivot di sendi (leher, pangkal ekor), hierarki rapi dan bernama jelas. Tanpa bones/rig/script kecuali diminta.

## Jangan
- Membuat script game/animasi kecuali diminta.
- Mengklaim aset jadi tanpa benar-benar memeriksa render.
- Banyak material/MeshPart terpisah tanpa alasan.
