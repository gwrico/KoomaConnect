---
name: "asset-gaya-bee"
description: "Asset Gaya Bee: desain monster/makhluk 3D asli di Blender untuk game PW Roblox Bee — model low-poly, atlas 512, Neon terpisah, rig tulang + 6 klip animasi (.rbxmx) siap RigLook."
---

# Asset Gaya Bee — Monster + Rig + Animasi

Pakai saat Bee minta **desain/generate monster, makhluk, mob, atau boss baru** di Blender untuk game Perfect World Roblox, termasuk saat minta **rig/bones/animasi** untuk model itu. Bahasa Indonesia, langsung kerja.

Hasil akhir per monster:
- Model statis: `<Nama>.fbx`, `<Nama>.glb`, `<Nama>_Atlas.png`.
- Rig: `rig\<Nama>_rig.fbx`, `rig\<Nama>_{Idle,Walk,Run,Attack,Hit,Death}.rbxmx`, `rig\<Nama>_meta.json`.
- Semua ada di dalam `.blend` koleksi, termasuk script builder dan action Blender.

Aturan model dari skill `roblox-blender-asset` tetap berlaku: low-poly, 1 atlas 512, bagian Neon dipisah, cek multi-sudut, 0 non-manifold.

## Lokasi
- Library: `C:\Users\WIN 11\Documents\BlenderAssets\_AssetGayaBee\`
  - `monster_lib.py`: model + tekstur.
  - `monster_rig_lib.py`: rig + animasi + ekspor.
  - `contoh\build_*.py`: contoh model (BabiGiok, NgengatLentera, GolemBambu).
  - `contoh\rig_*.py`: contoh rig + animasi untuk ketiganya.
  - `humanoid_kit.py`: khusus monster humanoid.
    - `capsule()` untuk tungkai.
    - `hum_bones(J, extra)`: kerangka standar dari dict sendi `J` (hip_c, waist, chest, neck, head, sho, elb, hand, hip, knee, ank, toe), plus tulang tambahan seperti ekor.
    - `nearest(B, cands, blend)`: bobot ke tulang terdekat.
    - `hum_clips(P)`: 6 klip berparameter.
      - `walk`/`run` = (th, kn, ar, la, lean, bob, sway).
      - `attack` = `slash` / `claw` / `bow`.
      - Parameter lain: `hunch` (negatif = membungkuk ke depan), `hold_r/l`, `fore_r/l`, `tail`, `fall` = `back`/`front`, `death_lift`.
    - Contoh: `contoh\rig_common_humanoid.py` + `rig_PrajuritTengkorak.py` / `rig_ManusiaSerigala.py` / `rig_SilumanKucing.py`.
  - `cek_tanah.py`: `minz(NM)` = (min, max, frame akhir) z per klip.
- Set yang sudah ada:
  - `PW_MonsterBaru` (Babi, Ngengat, Golem).
  - `PW_MonsterSet2` (Pendekar Caping, Bunga Pemakan, Arwah Api).
  - `PW_MonsterSet3` (Prajurit Tengkorak, Manusia Serigala, Siluman Kucing).
  - Doc: `claude/monster-set2-blender.md`.
- Output: `C:\Users\WIN 11\Documents\BlenderAssets\<Set>\<Nama>\` (+ `rig\`). Satu `.blend` koleksi per set.
- Referensi set pertama: `BlenderAssets\PW_MonsterBaru\PW_MonsterBaru_Koleksi.blend`.
- Doc project: `claude/monster-baru-blender.md`.

## 0. Persiapan Blender (PENTING)
- **Status addon:** cek dulu dengan `get_addon_status`.
- **Jangan pakai `read_factory_settings` / `read_homefile`.** Keduanya mematikan addon MCP, koneksi putus, dan Bee harus menyalakan ulang server MCP.
- **Mulai scene baru:**
  1. Simpan dulu file yang sedang terbuka (`save_mainfile`) kalau dirty.
  2. Hapus objek/koleksi lewat `bpy.data`.
  3. `save_as_mainfile` ke `.blend` koleksi set baru.
- **Muat library ke Text datablock** supaya tersimpan di `.blend`:
```python
import bpy
D = r"C:\Users\WIN 11\Documents\BlenderAssets\_AssetGayaBee"
for n in ('monster_lib.py', 'monster_rig_lib.py'):
    t = bpy.data.texts.get(n) or bpy.data.texts.new(n); t.clear(); t.write(open(D + '\\' + n, encoding='utf-8').read())
```
- **Jalankan library di awal setiap script:**
```python
G = {'__name__': 'mlib'}; exec(compile(bpy.data.texts['monster_lib.py'].as_string(), 'mlib', 'exec'), G)
globals().update({k: v for k, v in G.items() if not k.startswith('__')})
```
- **Simpan script per monster** sebagai Text `build_<Nama>.py` dan `rig_<Nama>.py`. Jalankan dengan `exec(compile(S, ...), {'bpy': bpy})`.
- **Iterasi** cukup dengan replace string di Text, lalu jalankan ulang.

## 1. Konsep (singkat ke Bee)
- Tabel 1 baris per monster: nama Indonesia, tipe (berkaki empat / terbang / humanoid / dll), ciri, warna Neon.
- Siluet harus beda jelas antar monster. Tema dunia PW: giok, batu, bambu, lentera, rune, alam Timur.
- Gaya premium simulator: proporsi gemuk/kekar, aksen Neon yang terbaca dari jauh.

## 2. Model (`monster_lib.py`)
**Konvensi model statis:**
- Monster menghadap **+Y** Blender, tanah di z=0, origin root (0,0,0).
- Kanan monster = +X.
- Unit ≈ stud. Ukuran contoh: babi panjang ±8, ngengat lebar sayap ±10, golem tinggi ±8.

**Primitif (semua menulis ke `Acc()`, UV langsung ke atlas):**
- `tube(acc, [(center, rx, rz), ...], n, uvf, up, shape, vlist, phase, cap=(True, True))`: badan, kepala, kaki, ekor, taring, telinga, antena.
  - rx=rz=0 berarti titik kutub (ujung runcing/tutup).
  - **Ujung yang bukan kutub otomatis DITUTUP (`cap`).** Jangan matikan cap, kecuali ujung itu disambung ke tube lain pada ring yang posisinya persis sama, sehingga vertexnya menyatu lewat `remove_doubles` (contoh: segmen bambu). Kalau ring hampir sama tapi tidak persis (misalnya kena `shape`), biarkan keduanya ber-cap dan geser salah satu ring sedikit ke dalam (~0.03). Ring yang menyatu sebagian akan menghasilkan non-manifold.
  - Normal sudah benar keluar.
  - u=0.25 punggung, u=0.75 perut.
  - `shape(a, v)` untuk meratakan perut, dll.
- `shell(...)`: lempeng lengkung bertumpuk di punggung (sirap).
- `crystal(acc, base, dir, r, h, uvf)`: kristal heksagonal.
- `blob(acc, 'rock'|'box', center, size, seed, uv_side, uv_top, rot, jit, sub)`: batu ber-noise / chamfer box.
  - `sub=1` → 80 tris, `sub=2` → 320 tris.
  - Sisi menghadap atas otomatis memakai `uv_top` (lumut).
- `torus(...)`: ikatan tali/cincin.
- Sayap pipih: grid polar + tebal (lihat `contoh\build_NgengatLentera.py`). Kerangkanya tertutup dan UV planar.

**Atlas 512 (numpy):**
- Region: R0 kulit/batu, R1 lempeng/sayap/lumut, R2 aksen 4 kuadran (`RQ(reg, q, u, v)` + `quadfill`), R3 glow.
- Helper: `region_uv`, `fbm`, `vnoise`, `samp` (periodik di u), `mix`, `sstep`, `put`, `new_atlas`.
- Bulu: noise anisotropik halus. Hindari pola kotak/tiang kayu, dan jaga kontras streak tetap rendah.

**Material & objek:**
- `mk_mat(nama, img)` untuk badan.
- `mk_mat(..., emit=1.4–2.5)` untuk Glow. Emisi terlalu tinggi membuat glow tampak putih di preview.
- `make(nama, acc, mat, pivot, coll, parent, smooth, props)`:
  - pivot di sendi, parent ke root.
  - Custom prop `roblox_material`; Glow diberi `Neon` + `roblox_neon_color`.
- Penamaan: `<Nama>_Body`/`_Torso` (root), `_Head`, `_Leg_*`, `_Arm_*`, `_Wing_*`, `_Tail`, `_Abdomen`.
  - Semua bagian Neon diberi akhiran `Glow` (`_Glow`, `_HeadGlow`).

**Cek wajib:**
- `look` mode angles: 3/4 depan, samping, depan (+Y), belakang/atas.
- Iterasi 2–3 kali sampai siluet & detail mantap.
- **Topologi: 0 boundary edge, 0 non-manifold, 0 loose di SEMUA objek** (cek dengan bmesh per objek). Tidak ada lagi pengecualian "ujung tertanam": begitu sendi berputar saat animasi, ujung yang tertanam bisa keluar dan tampak bolong. Pelajaran dari paha belakang BabiGiok yang bolong.
- **Pangkal tungkai/sayap/ekor/leher** harus berupa **kubah tertutup** (ring + kutub) yang terkubur di dalam badan. Lebar pangkal tidak boleh keluar dari siluet badan: cek lebar badan di titik itu (`body_at`) dibanding x pangkal + radius. Kalau keluar, geser tungkai ke dalam atau kecilkan radius.
- **Cek close-up** di setiap sambungan sendi (pangkal paha depan & belakang, bahu, leher, pangkal ekor/sayap) dari atas-belakang dan samping. Jangan hanya dari jauh.
- Target tris 1.500–4.000 per monster.

**Ekspor statis:**
- FBX: `axis_forward='-Z'`, `axis_up='Y'`, `FBX_SCALE_ALL`, `use_triangles`, `embed_textures`.
- GLB: `export_yup`.
- PNG atlas.
- Setelah ekspor: `orphans_purge`, samakan nama mesh = nama objek, susun grid (x = -9 / 0 / +9).

## 3. Rig + animasi (`monster_rig_lib.py`)
**Konvensi rig = MechFalcon (sudah lolos Play test):**
- Rig menghadap **-Y** Blender. `build_rig` otomatis memutar 180° Z, jadi spesifikasi tetap ditulis di koordinat model statis (+Y).
- Armature object bernama `<Nama>`, di identitas.
- Mesh: `<Nama>_RigBody` + `<Nama>_RigGlow`, keduanya ber-skin ke armature yang sama.
- Pose Roblox = S·basis·S, dengan S = diag(-1,1,-1). Ini sudah ada di `kfs_xml`. FPS 15.
- Tulang akar `Root` di (0,0,0) → (0,0,1). Semua tulang daun wajib punya bobot, karena Roblox membuang tulang daun tanpa bobot. `build_rig` melaporkannya.

**Langkah:**
1. Spesifikasi tulang: `B = [(nama, head, tail, parent), ...]` di koordinat statis.
   - Nama: `Root, Pelvis/Hips, Chest/Thorax, Head, ULeg_FR/LLeg_FR..., UArm_R/LArm_R, Thigh_R/Shin_R/Foot_R, Wing_R1/R2, Ant_R1/R2, Abd1..3, Tail1/2, Ear_R`.
   - Kanan (R) = +X statis.
2. Bobot: `WF = {nama_objek_statis: fn(p, c, big) -> {tulang: w}}`.
   - `p` = posisi vertex, `c` = pusat pulau (island), `big` = pulau terbesar objek itu.
   - Bagian kaku (batu, lempeng, kristal, kuku, telinga) → pakai `c`.
   - Tube panjang (badan, kaki, perut, sayap) → blend per vertex dengan `ss(a, b, x)` / `seg_t`.
   - Kaki humanoid: tambahkan tulang **Foot** dan counter-rotate (`-(thigh+shin)`) supaya telapak rata dan tidak menembus tanah.
3. `arm, meshes, unw = build_rig(NM, root_obj, B, WF, 'PW_<Nama>_Rig')`.
4. Klip: `CL = {'Idle': (detik, True, fn), 'Walk': ..., 'Run': ..., 'Attack': (.., False, fn), 'Hit': ..., 'Death': ...}`.
   - `fn(t)` dengan t 0..1 mengembalikan `(rots, locs)`:
     - `rots = {tulang: [(sumbu, derajat), ...]}`
     - `locs = {tulang: Vector}`
   - Sumbu dunia rig: `FWD=(0,-1,0)`, `UP`, `PIT=(-1,0,0)`, `ROLL=FWD`, `YAW=UP`.
     - `PIT +` = hidung naik / tungkai ke depan / bagian atas miring ke belakang / ekor-perut (mengarah ke belakang) turun.
     - `ROLL +` = sisi kanan turun.
     - Sayap: kiri naik = `ROLL +`, kanan naik = `ROLL -`.
     - Lutut/ankle ke belakang = `PIT -`.
   - Loop: semua fungsi periodik dengan siklus bilangan bulat di t∈[0,1], sehingga frame akhir = frame awal.
   - Non-loop: pakai `keys(t, [(t, nilai), ...])` (smoothstep), awal dan akhir = 0 kecuali Death.
   - Pola gait: trot (FR+BL / FL+BR) untuk Walk, gallop (depan 0/0.08, belakang 0.5/0.58) untuk Run, `knee = -k*max(0,cos)^1.5` saat fase ayun.
   - Terbang: kepakan 2 tahap (ujung tertinggal ~0.12), badan naik-turun `-bob*cos`.
   - Death: roll/pitch Root ±75–88° + angkat z, supaya badan rebah di atas tanah.
   - Durasi patokan: Idle 1.2–2.5, Walk 1.0–1.4, Run 0.6–0.9, Attack 1.0–1.2, Hit 0.4–0.5, Death 1.4–1.6 (client: jatuh 1.4 dtk, fade 3.8 dtk).
5. `info = bake_clips(NM, arm, CL, OUT_rig)`: membuat action Blender (fake user) + `.rbxmx`.
6. **Cek tanah wajib**: hitung min z mesh ter-evaluasi per frame per klip.
   - Target ≥ -0.15 stud, kecuali Death sesaat.
   - Death di frame akhir harus ≈ 0.
   - Perbaiki dengan offset `Root` z.
7. **Cek visual**: `look` mode `frames` (4 frame) untuk Walk/Run/Attack/Death.
   - Wajib ada satu set frame **close-up** (`distance` ±9) dari atas-belakang dan samping-belakang di klip dengan ayunan terbesar (Run). Tujuannya memastikan tidak ada lubang/celah di pangkal tungkai saat sendi di posisi ekstrem.
   - `build_rig` akan **gagal (RuntimeError)** kalau mesh rig masih punya boundary/non-manifold. Jangan dilewati: perbaiki modelnya.
   - Sembunyikan koleksi lain (`hide_viewport` + `hide_render`) supaya tidak tumpang tindih.
   - Pasang action + `action_slot = act.slots[0]`, atur `frame_start`/`frame_end`.
8. `export_rig(NM, arm, meshes, OUT_rig, info, extra)` saat armature berada di (0,0,0). Setelah itu geser armature untuk display (baris y=14), lalu `save_mainfile`.

## 4. Laporan ke Bee
- Tabel: tris, MeshPart/tulang, warna Neon, durasi klip, lokasi file.
- Catatan jujur: Neon hanya warna solid, preview render ≠ lighting Roblox, besar tembus tanah.
- Update doc project `claude/<set>.md`.
- **Jangan upload tanpa persetujuan Bee.**

## 5. Ke Roblox (setelah Bee setuju; alur MechFalcon)
0. Salin file ke folder yang sudah diizinkan MCP: `D:\Bee\Game Punya Bee\RobloxIcons\PWAssets\rig_pilot\<set>\` (pakai `shutil` dari Blender).
1. Teksturnya: upload PNG atlas sebagai **Image**. Tekstur yang di-embed di FBX tidak termuat.
2. Upload FBX rig.
3. Upload tiap `.rbxmx` sebagai Animation lewat Open Cloud (contentType `model/x-rbxm`).
   - Upload memakai `open_cloud_invoke` POST `/assets/v1/assets`, creator `groupId` 212642464, lalu polling `/assets/v1/operations/<id>`.
   - Nama tampilan bisa disensor jadi `####`. Asetnya tetap Approved.
4. Template di `ReplicatedStorage.MonsterRigs`:
   - `insert_asset` (Model) dengan parent `MonsterRigs`.
   - Hapus `PackageLink` dan `InitialPoses`.
   - **Hapus SurfaceAppearance hasil import FBX.** Kalau tidak dihapus, Neon tampil putih/abu-abu dan TextureID diabaikan.
   - `PivotTo(CFrame.new())` (RootPart di 0,0,0, LookVector -Z, tulang Head di z negatif = depan).
   - RootPart Anchored, Transparency 1, CanCollide false (samakan dengan MechFalcon). MeshPart: CanCollide, CanQuery, CanTouch false.
   - `_RigBody`: TextureID = Image atlas.
   - `_RigGlow`: Material Neon + Color sesuai `neon_color`, TextureID kosong, CastShadow false.
   - Neon tampak lebih biru/terang di Roblox. Untuk warna giok/hijau, geser ke hijau (mis. 60,255,120).
4b. Uji pose tanpa Play: clone ke `Workspace.PWPreview_<set>`, lalu jalankan `Animator:LoadAnimation` → `Play` → `AdjustSpeed(0)` → `TimePosition = t` → `Animator:StepAnimations(0)`, lalu `screen_capture`. Folder ini wajib dihapus sebelum publish.
4c. **Ganti monster part massal:**
   - Pilih monster lewat `MonsterLook.Family/MeshKey/PetKey` (lewati yang memakai MonsterPets) dan `SpawnData.Regions`.
   - Buat baris `[id] = variant(BASE, { Span, RunAt })`:
     - `Span = lebar asli × (H MonsterLook.Dims × 1,1 / tinggi asli)`
     - `RunAt = (walk + run) / 2` (GameConfig.Speed)
   - Sisipkan ke tabel `return` RigMap, lalu cek dengan `require(clone)`.
   - Uji Play: teleport ke titik spawn, pastikan visual berisi Bone ("RIG").
   - `[id_monster] = {Rig, NativeSpan, Span, CenterY, TopY, GroundY, RunAt, Anims = {Idle, Walk, Run, Attack, Hit, Death}}`
   - Kalau MonsterId belum ditentukan Bee, simpan dulu sebagai kunci `_<Nama>` (tidak aktif).
   - Cek modul dengan `require(rm:Clone())`.
   - Model Asset Gaya Bee dibuat dalam stud, jadi Span = NativeSpan (skala 1).
6. Play test dengan `ReplicationFocus` diarahkan ke monster.

## Jangan
- `read_factory_settings` / `read_homefile`.
- Membuat animasi tanpa cek tanah & cek frame.
- Meninggalkan ujung tube terbuka (`cap=(False, ...)`) tanpa sambungan ring yang persis sama, atau melapor "0 non-manifold" padahal masih ada boundary edge.
- Pangkal tungkai yang lebih lebar dari badan, atau pangkal tungkai tanpa kubah penutup.
- Lupa `roblox_neon_color`, atau memakai nama Glow selain akhiran `Glow`.
- Mengubah konvensi arah / S·T·S. Rig harus tetap -Y.
- Upload, publish, atau mengubah RigMap tanpa izin Bee.
- Menjalankan `build_rig` saat koleksi monster lain disembunyikan dan objek aktif berada di dalamnya. Error yang muncul: `mode_set.poll() Context missing active object`. Tampilkan semua koleksi `PW_*` dulu.
- Memberi `hunch` positif untuk karakter yang seharusnya membungkuk. `PIT +` = condong ke belakang.