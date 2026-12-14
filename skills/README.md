# Skill bersama KoomaConnect

Folder ini berisi semua skill (aturan kerja) yang dipakai **semua AI** di ruang chat Kooma: Claude, Antigravity, DeepSeek, Gemini, dan AI baru yang nanti disambungkan.

## Cara kerjanya

- Satu skill = satu folder `skills/<nama>/` berisi `SKILL.md` (format standar: frontmatter `name` + `description`, lalu isi aturannya). File pendukung (script, contoh) boleh ditaruh di folder yang sama.
- Bridge KoomaConnect memindai folder ini setiap menyusun primer. Daftar "SKILL WAJIB" (nama, kapan dipakai, path) otomatis masuk ke primer setiap AI web.
- Kalau ada skill yang ditambah atau diubah, primer ikut berubah, jadi AI yang sedang tersambung otomatis dikirimi pembaruan aturan. AI baru langsung menerimanya waktu pertama tersambung.
- AI membaca isi lengkap `SKILL.md` sendiri lewat alat `read_file` sebelum mengerjakan tugas yang cocok.

## Menambah atau memperbarui skill

1. Buat folder `skills/<nama-skill>/` lalu tulis `SKILL.md`:
   ```markdown
   ---
   name: nama-skill
   description: Kapan skill ini wajib dipakai, satu-dua kalimat.
   ---
   # Isi aturan...
   ```
2. Skill yang dibuat lewat Claude Code (`~/.claude/skills/` atau skill yang disinkron dari akun claude.ai) disalin ke sini dengan:
   ```powershell
   pwsh -File KoomaConnect\skills\sinkron_skill.ps1
   ```
   Script itu menimpa salinan lama dengan versi terbaru. Skill bawaan Anthropic tidak ikut.

## Daftar skill saat ini

| Skill | Kapan dipakai |
|---|---|
| `asset-gaya-bee` | Asset Gaya Bee: desain monster/makhluk 3D asli di Blender untuk game PW Roblox Bee — model low-poly, atlas 512, Neon terpisah, rig tulang + 6 klip... |
| `replica-architect` | Plans the stack, database schema and API for an app clone from the replica-recon map, and orders the build as a vertical slice first. |
| `replica-backend` | Builds an app clone's backend: auth, migrations and access rules, Stripe payments, email, jobs and official-API integrations, with a security check... |
| `replica-brand` | Names and rebrands an app clone so it is your own: name candidates with trademark/domain checks, new palette, logo brief, voice, and a sweep for le... |
| `replica-build` | Rebuilds an app clone screen by screen from the recon map: shell, core vertical slice, then every screen with all states, clean-room (no copied cod... |
| `replica-design` | Rebuilds an app clone's design system (colour roles, type, spacing, components) as tokens and specs with your own assets, plus a WCAG contrast check. |
| `replica-diff` | Compares an app clone against the original: weighted feature parity score with the missing list, plus a colour-blind screenshot layout diff. |
| `replica-entrepreneur` | Reads real public reviews of the app being cloned, ranks what users hate or miss, and turns it into a fix plan and positioning angle. Every quote r... |
| `replica-recon` | Reverse-engineers an app into a recon map (screens, flows, components, data model, feature matrix) from public sources. First step of the Replica p... |
| `replica-test` | Tests an app clone for bugs: test plan from the recon flows, Playwright e2e tests, manual click-through, and bug reports with severity S1 to S4. |
| `roblox-anim-sync` | Aturan wajib Bee untuk sistem sync dance/animasi multi-player di Roblox (speed, crossfade, replika, koreksi fase). Pakai saat membuat/mengedit/meng... |
| `roblox-blender-asset` | Aturan wajib Bee untuk membuat atau merekonstruksi aset 3D Roblox di Blender lewat Blender MCP (senjata, tool, pickaxe, pedang, pet, prop, dekorasi... |
| `roblox-blender-biome` | Aturan wajib Bee untuk membuat biome/zona/map lengkap di Blender lewat Blender MCP untuk Roblox (terrain, tebing, pohon, landmark, marker gameplay,... |
| `roblox-cosmic-nebula-env-art` | Brief Bee untuk redesign zona/asset 3D Roblox gaya premium simulator (arah seni Cosmic Nebula). Pakai saat redesign zona, pohon, mesin buah, atau j... |
| `roblox-lowpoly-pet-builder` | Membangun pet/makhluk low-poly bergaya premium langsung di Roblox Studio lewat MCP hanya dari part bawaan (Part, Wedge, CornerWedge), bebas z-fight... |
| `roblox-part-anti-zfight` | Aturan wajib Bee: part Roblox tidak boleh glitch/z-fighting karena tumpang tindih. Pakai setiap membuat/mengedit Part, Model, map, biome, dinding,... |
| `roblox-pemain-tembus` | Aturan wajib Bee: di setiap game Roblox pemain tidak saling bertabrakan (NPC juga ditembus) lewat Collision Group. Pakai setiap membuat game, map,... |
| `roblox-pet-skill-rumus` | Aturan wajib Bee untuk rumus skill pet garden Steal A Fruit (gaya Grow a Garden): Dasar/PerKg/Batas, efek Golden/Rainbow, berat per Age. Pakai saat... |
| `roblox-ui-gaya-d` | Gaya D (ContohUI) + font standar SourceSansPro Heavy untuk UI Roblox Bee; menggantikan aturan font Comic Neue di roblox-ui-responsive. Pakai saat m... |
| `roblox-ui-responsive` | Aturan wajib Bee untuk UI Roblox yang fully responsive (tiga pilihan gaya UI: Gaya 1 gradasi/navy, Gaya 2 Pet kayu ber-stud, Gaya C kayu referensi... |
| `roblox-ui-toggle-button` | Aturan wajib Bee: setiap Toggle Button di UI Roblox (tombol di layar/HUD yang membuka-menutup panel, dan tombol ON/OFF) tanpa background dan tanpa... |
| `roblox-ui-ukiran-panel` | Gaya baku Bee untuk isi panel UI Roblox: kotak seksi bergaris navy + judul (MATERIALS/RECIPES) dan kartu grid berukiran (alur gelap + garis terang)... |
| `style-club-kit-1` | Gaya UI Roblox \"Style Club Kit 1\" (graphite + cyan, patokan panel Music CLUB RADIO). Pakai HANYA saat Bee menyebut Style Club Kit 1 untuk membuat... |
| `ui-anti-slop` | Standar wajib Kooma untuk UI web/app (KiwChat, ai_chat, website, PWA, admin) supaya tidak terlihat "AI slop" - zero emoji UI (pakai ikon garis SVG... |
