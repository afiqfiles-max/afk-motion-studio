# Craft — the studio patterns, translated to HyperFrames + GSAP

Source: Afiq's KB (`claude_motion_graphics_kb`, Nov 2026) distilled from prompt-motion.com,
skillry.dev, claudevideo.org and practitioner repos. The view counts and "20x" stats in that KB
are unverified heuristics; the patterns themselves are the value. Implementation helpers live in
`../lib/motion-rig.js` (`MotionRig.*`).

## 1. The six golden patterns

| # | Pattern | What it means on screen | How to build it here |
|---|---|---|---|
| 1 | **Shared-object chain** | One object never cuts: it becomes the next scene's main element (dot → button → slider → magnifier → chart point). | Write the chain as a sentence BEFORE code. Build the object as one persistent element on the root (not inside a scene clip) and morph it: `width/height` via `scale`, `border-radius`, `clip-path`, SVG `d` (registry/morph or two paths + stroke draw). Scenes appear *around* it. |
| 2 | **Direct-manipulation cursor + screen-studio camera** | No UI changes by itself. A cursor travels on an arc, grows ~8% on hover, shrinks to 0.85 on press, drags values live. Camera pushes into the action, one move at a time. | `MotionRig.cursorMove/cursorHover/cursorClick` (arc via split x/y eases + 6px anticipation). Value under drag = same tween time window as the cursor x. `MotionRig.cameraRig(tl,"#cam")` throws if two camera moves overlap. Probe real element positions with Playwright before writing cursor coordinates (guessing is off by hundreds of px). |
| 3 | **Something on every beat** | Plan in beats (120–124 BPM) or VO phrases, not loose seconds. Shots enter already moving, exit accelerating. Hard cuts land on the beat or 2 frames before. | `const B = MotionRig.beatGrid(120)`; schedule with `B(n)`. With VO, the phrase list from `scripts/transcribe.py` is the clock; visual lead 60–80 ms (`MotionRig.LEAD`). |
| 4 | **Restraint = premium** | 3 extraordinary moments beat 10 mediocre ones. Arc: Starting state (chaos) → Turn (control) → Payoff (clarity). Max 3 colors + black/white/paper. | Pick the 3 moments in the beat map and spend the detail there. Everything else holds still and readable. |
| 5 | **Typography as architecture** | Words do physical jobs: a beam others stand on, a column, a floor, split by a passing object, sagging on a wire. | For each key word write its job in the beat map ("'SAMBIL' = the beam the job icons rest on"). Build with per-word spans + transforms, never `<br>`. |
| 6 | **Visual anchor** | One living motif from first to last frame (a cursor, a dot, a doodle, a mascot's eyes) that lands as the logo/CTA. | Root-level element, own track, present in every scene. For kampus: the amber hand-drawn doodle ellipse. |

## 2. After-Effects grade vs web-UI slop

| Element | Banned (web-UI slop) | Required |
|---|---|---|
| Camera | elements move on a frozen canvas | camera rig with parallax depth (bg 0.4x, mid 1.0x, fg 1.4x), push-ins, one move at a time |
| Motion paths | straight `translateX/Y` | arcs (split eases) + anticipation 4–6 px |
| Reveals | `opacity 0→1`, crossfades | track mattes: `clip-path` polygon/inset/circle, split-line rise (`MotionRig.riseFromLine`), iris from click (`irisOpen`) |
| Rigging | every element independent | parent → child secondary action ~3 frames later → label follow-through ~2 frames later (at 24fps: 0.12 s / 0.08 s) |
| Motion blur | strobing fast moves | root `data-motion-blur="on"` + shutter 720/samples 64; wadah bergerak cepat diberi background padat, split = box setengah layar (bukan clip-path), zoom = tween `filter: blur` (lessons §G10–G11); bukti di snapshot |
| Texture | flat RGB dashboard | grain statis di finish (`finish.sh --grain 3`, bukan di halaman: grain di halaman membengkakkan dan memperlambat render; `grainBoil` hanya untuk gaya stop-motion/kertas yang memang butuh grain bergerak), selective glow on the active element only, background depth blur via pre-blurred asset (NOT animated CSS `filter: blur`, it dies in screenshot capture) |
| Morphology | box disappears, circle appears | shared-object morph |
| Systems | flat 2D boxes to explain a machine | layered SVG or Three.js cutaway / exploded view with leader-line labels |

## 3. Transition menu (≥4 distinct per piece, never the same twice in a row)

1. Shared-object morph 2. Portal zoom through an element (`scale` to ~7 + white flash overlay, never `filter: blur`)
3. Line promotion (one line stays, world texture swaps under a `clip-path` sweep) 4. Iris from cursor click
5. Split-line architectural wipe (two halves part with opposite parallax) 6. Carry-across match cut (result shrinks to 0.65 and lands in the next scene's slot)
7. Whip pan 10–14 frames (subframe blur sells it) 8. Exploded cutaway

Handoff law: the incoming reveal starts BEFORE the outgoing exit begins (overlap 0.25–0.40 s),
and a clip's `data-start` must be ≤ its earliest tween (tweens before `data-start` are silently
discarded → black flash). Full trap catalogue:
`references/hyperframes-render-traps.md`.

## 4. Five-layer stack (every frame)

1. Atmospheric ground: textured paper/blueprint/cinematic dark with a slowly breathing radial light. Never dead `#000`/`#FFF`.
2. Grounded assets: real screenshots, footage, cutaways, illustrations (parallax 0.4–0.8x).
3. Physical type + direct-manipulation UI + cursor.
4. Selective accent light and foreground depth elements (1.35x).
5. Tactile finish: grain / halftone + thin vignette, kecuali referensi terukur bersih (S17: grain σ 0,26, tanpa vinyet).

## 5. Timing laws

- Landed line holds dead-still ≥ `0.5 s + 0.3 s/word` (`MotionRig.holdFor`).
- Spring presets: snappy (UI/titles/numbers), hero (one luxurious overshoot, physical objects only, never text/UI/numbers), camera (heavy). Use `ease: MotionRig.springEase(p)` with `duration: MotionRig.settle(p)`. No `linear` on type, cards or camera (`none` is fine only for constant drifts/grain).
- Ruang kamera (Afiq 2026-12-08, lessons V3): tata letak didesain untuk frame TERKETAT yang dicapai kamera, bukan frame awal.
  - Isi penting (teks, angka, kartu, logo) ditarget ≥ 6 % lebar (±65 px di 1080) dari tepi frame di SETIAP saat (audit gagal di bawah 4 %), termasuk di puncak push/orbit. Hitung posisi di skala puncak: `asal + (X − asal) × skala + x`; blok teks lebar ≤ (lebar frame ÷ skala puncak) − 2 × 65 px.
  - Satu frame memuat 1 fokus + 2 pendukung (bukan lebih), ≤24 kata terbaca dan isi ≤50 % luas frame. Daftar panjang (lebih dari 3 butir) atau banyak kartu dipecah ke beberapa posisi di ruang 3D lalu kamera berpindah antar-posisi (truck/orbit), bukan dijejalkan di satu frame.
  - Dunia lebih besar dari frame: latar dan ornamen dibuat ≥1,4× frame (atau `bg` lebih besar) supaya push-out/orbit tidak memperlihatkan tepi kosong.
  - Bukti: `layout_audit.sh` kode `EDGE` (teks < 4 % lebar dari tepi), `CROWD` (isi > 50 % atau > 24 kata) dan `OUT` = 0 error.
- Safe zones (aturan Afiq 2026-11-27, menggantikan angka Reels kaku y 269–1248 / x 65–1015): JANGAN dipatuhi kaku, frame kosong ditolak. Zona kerja 9:16: konten y 220–1440, x 50–1030; hindari teks di kolom tombol kanan (x>930, y 1000–1500); caption di y ±1478, lebar ≤760. Ornamen dan latar bebas posisi. Probe safe_zone_probe.py: hasil di strip dikelompokkan, mockup/transisi yang sengaja = boleh, teks/lockup di strip = tambal. 16:9: margin 8%.
- Delivery 24 fps (Afiq's default). Render at 24 with `data-motion-blur="on"`; iterate at 24 draft.
- Kinetic type (angka dari PHANTOMTONYT/motion-design-skills, MIT, dibaca 2026-12-03):
  - Masuk 0,18–0,35 dtk (maksimal 0,8).
  - Keluar sekitar 75% durasi masuk (0,12–0,18 dtk, `power2.in`).
  - Total stagger satu grup maksimal 0,5 dtk.
  - Diam 0,3–0,75 dtk tepat sebelum payoff.
  - Satu kata hero per frasa: terbesar, beraksen, atau geraknya beda dari yang lain.
  - Maksimal 4 kata / 3 baris di layar sekaligus. Kalau tidak muat di waktunya, buang kata; jangan percepat gerak.
- Kamera selalu bergerak, energinya ikut jenis video (aturan Afiq 2026-12-08, lessons V1–V4):
  - Tidak ada frame dengan kamera diam, termasuk payoff. Payoff ditandai kamera melambat ke drift halus (≤0,3 % lebar/dtk), bukan berhenti.
  - **VO/narasi/explainer/iklan bicara (bukan musik):** gerak halus dan sinematik. Tanpa punch/stomp per kata dan tanpa shake handheld terus-menerus. Penekanan kata dibuat lewat tipografi dan speed ramp (push yang mendadak melaju lalu melambat), bukan sentakan. Maksimal 1 sentak per 8–10 dtk, hanya di momen puncak naskah. `SHAKE` hanya untuk kejadian fisik di layar (benturan, ledakan), amplitudo ≤0,3 %.
  - **Musik/lirik lagu:** punch, stomp dan shake boleh banyak, tapi dikunci ke beat/kick/snare/drop dan kata lirik yang memang ditekan penyanyi, bukan ke tiap kata. Bait pelan = drift + orbit, reff/drop = punch + shake burst + ramp `stutter`.
  - **3D adalah default, 2D pengecualian.** Tiap adegan dibangun di `STAGE3D` dengan ≥3 lapis z (belakang −400…−900, subjek 0, depan +250…+560) dan minimal separuh gerak kamera per video memakai `z`, `rotationX` atau `rotationY` (`references/camera-3d.md`). Geser/zoom satu bidang datar saja = 2D, dua kali ditolak (Q5, Q6, V2). Adegan yang sengaja 2D (UI layar penuh, kartu data) ditulis alasannya di SPEC.md.
  - Dua beat berdampingan tidak memakai keluarga gerak yang sama. Keluarganya: dolly/push ↔ truck/geser ↔ pedestal/crane ↔ pan/tilt ↔ roll/dutch ↔ orbit/arc ↔ zoom optik.
  - Tiap video minimal 6 gerak berbeda dari perbendaharaan di bawah, minimal 3 di antaranya gerak 3D, dicatat per adegan di SPEC.md. Cari dulu di referensi (`camera_path.py`, katalog `hyperframes-registry` "camera moves", reel sinematik di internet) sebelum memilih.
  - Perbendaharaan gerak 2D/datar: push-in lambat · pull-out reveal · tilt dari detail ke judul · pan mengikuti objek · whip pan (antar-adegan saja) · crash zoom (khusus musik/payoff) · float handheld lambat (drift sinus 0,1–0,2 %, bukan shake).
  - Perbendaharaan gerak 3D (nilai awal untuk P 1100, 9:16):
    - Dolly-through: kamera `z` 0→+450 menembus lapis depan (z +300) sampai lapis itu lewat di sisi frame; teks subjek di z 0 makin dekat.
    - Orbit/arc: `rotationY` ±18–35° + `x` lawan arah (±120–260 px) supaya subjek tetap di tengah; latar bergeser lebih lambat.
    - Crane-reveal: mulai `rotationX` 35–55° (lantai/meja terlihat dari atas) + `y` −300, turun ke `rotationX` 0 menghadap judul.
    - Top-down ke depan: adegan diletakkan rebah (`rotationX` 90° pada lapis lantai), kamera tilt dari atas lalu menghadap depan.
    - Truck parallax: `x` ±200–400 px dengan 3+ lapis; lapis depan bergeser 1,8×, latar 0,65×.
    - Dolly-zoom (vertigo): `z` kamera maju +300 sambil lapis subjek diskalakan lawan (subjek tetap, latar melar); 0,8–1,4 dtk, untuk momen kaget/payoff.
    - Spiral push: `z` +250 + `rotation` 6–12° + `rotationY` 8–12° bersamaan, ease `expo.inOut`.
    - Kartu di ruang: kartu/teks diletakkan di z berbeda dan dimiringkan (`rotationY` ±20–40°); kamera terbang dari satu kartu ke kartu berikut (truck + rotationY balik arah), bukan semua kartu dijejer di satu bidang.
    - Roll/dutch 3D: `rotation` 4–10° digabung `rotationX` 6–10° saat push, untuk ketegangan.
    - Rack focus antar lapis z: blur lapis subjek ↔ latar tukar (aset pra-blur, `references/camera-3d.md`).
  - **Speed ramp, keyframe, dan ease** (lessons V4):
    - Satu gerak kamera ≥1,2 dtk tidak boleh berlaju rata. Pakai speed ramp `MotionRig.speedRamp` (`lib/motion-rig.js`) lewat `CAM(sel, [[t, dur, props, "ramp:slowmo"]])` atau titik sendiri `[[0,0],[0.2,0.6],[0.8,0.7],[1,1]]` (pasangan waktu, progres; kemiringan = laju). Preset: `slowmo` (ngebut, slow-mo di tengah, ngebut), `punchIn` (lonjakan lalu meluncur), `windUp` (ancang-ancang lalu lepas), `hitHold` (sampai cepat, nyaris diam di payoff, lanjut), `stutter` (dua tahan sesaat, musik).
    - Puncak ramp (bagian paling lambat) diletakkan tepat di kata kunci VO atau beat; bagian cepat jatuh di antara kata.
    - Gerak kamera dirantai 3–6 keyframe per adegan (`CAM` berisi banyak key), bukan satu tween awal-akhir. Key bertemu tanpa berhenti: key berikut mulai sebelum key sebelumnya melambat ke nol, atau pakai ramp `hitHold`.
    - Ease digilir antar-key dan antar-adegan, minimal 5 jenis per video: `expo.inOut` (dolly panjang), `power4.out` (datang dari jauh, mendarat lembut), `power3.in` (pergi/whip keluar), `sine.inOut` (drift), `circ.inOut` (orbit), `back.out(1.2)` hanya untuk objek fisik, spring `MotionRig.springEase("camera")`, dan speed ramp. Ease yang sama di semua key = monoton.
  - Gerak kamera dan gerak elemen adalah dua sumbu terpisah: satu gerak kamera boleh ditemani banyak gerak elemen di dalam frame.
  - Bila referensi `never_stops` (lihat `ref-match.md`), shot itu tidak boleh punya frame diam. Ease yang melambat sampai nol dihitung gagal; sambung dengan drift ke key berikutnya.
- Tiap cut punya alasan yang bisa diucapkan (cinecode, MIT):
  - Alasan yang sah: langkah berikutnya · ini menjadi itu (morph bentuk) · masuk/keluar subjek · subjek tetap, dunia berganti · sebab-akibat · callback ke gambar awal yang berubah.
  - Cut tanpa alasan dibuang.
  - Panjang shot jangan seragam: lima shot berturut-turut dengan durasi hampir sama terbaca monoton.
- Event 1–6 frame (kilatan, whip, pop, sentak) diperiksa per frame lewat `npx hyperframes@0.10.10 measure frames --range a,b`. Sheet per detik melewatkannya. Membaca sheet juga BUKAN pengganti menonton sekali dengan kecepatan asli. Catat di laporan hanya cek yang benar-benar dilakukan (EGSECDA frame-review).

## 6. Banned list (paste into every brief)

No generative video/image/audio APIs (Higgsfield, Sora, Runway, Kling, Seedance, Luma, Pika,
Midjourney, Replicate, paid ElevenLabs, paid Mapbox). Pengecualian disetujui Afiq: Google Flow (Pro) dan Gemini TTS. No showreel clichés: context-free particle
balls, easing-box demos, crossfades, wild bounce on UI, lens flares, cheap camera shake, 3D card
spins, rainbow gradients on UI chrome. No web-UI slop: `opacity + translateY(20px)` on a static
canvas, UI changing with no cursor cause. No `linear` easing on type/cards/camera, no flat
black/white backgrounds, no emoji or unstyled stock icons. No `Math.random()` without seed,
`Date.now()`, `performance.now()`, timers, CSS transitions. No invented features, numbers,
testimonials, or redrawn logos. No cutting visual quality to save tokens.

## 7. Video musik / lirik (lagu dari Afiq)

Sumber: cinecode `music-video.md` (MIT), ditambah pengukuran proyek lirik 2026-12-03.

1. **Kunci grid dulu.**
   - `npx hyperframes@0.10.10 beats lagu.wav --json` memberi BPM dan `beatTimes`. proyek lirik: 114,3 BPM.
   - Waktu lirik diambil dari `scripts/transcribe.py` (kata per kata). Jangan menebak waktu baris dengan perasaan: baris pop sering cuma 2–3 dtk.
   - Potong klip lagu 1–2 bar sebelum baris pertama yang dipakai, supaya 0 dtk film jatuh di beat.
2. **Ganti adegan di beat**, idealnya di awal bar.
   - Ukur dengan `ref_match.py --ours-audio`: baris "porsi cut di beat" harus mendekati referensi.
   - Referensi S17: 71% cut di beat (±2 frame). proyek lirik v3 hanya 25%, karena cut ditaruh di batas baris lirik, bukan di beat.
3. **Bab = bagian lagu** (intro, verse, chorus, bridge).
   - Satu dunia per bab.
   - Ada satu benang merah lintas bab: motif yang berubah, set yang kembali, atau satu aturan transisi.
4. **Satu visual per baris lirik**, 1,5–4 dtk.
   - Tabel beat punya kolom lirik dan kolom **Keluar** (bagaimana shot pergi: whip, morph, iris, flash).
   - Ide yang butuh lebih lama dari barisnya dibawa ke baris berikutnya. Lagunya jangan diperlambat.
5. **Gambar memerankan lirik, bukan mengulang katanya.** Lirik di layar adalah lapisan tipografi tersendiri; ikuti aturan kinetic type di §5.
6. **Momen suara besar hanya sedikit**: lagu sudah mengisi spektrum. SFX jarang, dan kick sintetis tidak ditumpuk di atas kick lagu.
7. **Lagu komersial di platform sosial bisa di-mute atau diklaim.** Sebutkan sekali ke Afiq; tes pribadi tidak masalah.

