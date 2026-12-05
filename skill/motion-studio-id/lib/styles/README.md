# lib/styles — kit kode per gaya yang disetujui Afiq

Satu modul per gaya tingkat A/B yang sudah DISETUJUI di `references/style-library.md`. Isinya komponen khas gaya itu,
di-port dari generator proyek asalnya, dengan palet sebagai PERAN (bukan hex proyek lama).

## Kapan dipakai (urutan keputusan, jangan dibalik)
1. **Gerbang Q&A tetap wajib** (SKILL.md §0). Kit tidak menjawab pertanyaan gaya, palet, aset, audio, atau fakta.
   Ada yang belum jelas? Tanya dulu. Kit baru dibuka setelah `build/BRIEF.md` terisi.
2. **Ada video/gambar referensi = tiru referensinya, bukan kit.** Alur 1a: `ms ref` → `ms campath` → STYLE.md
   terukur → `ms match` wajib LOLOS (`references/ref-match.md`). Kit boleh dipakai sebagai mesin/komponen bila
   grammarnya kebetulan sama, tapi angka referensi (titik potong, kamera, palet, tipe) yang menang.
3. **Tanpa referensi**: gaya dipilih lewat rotasi di style-library.md, lalu kit gaya itu jadi **titik awal**:
   salin pola pemakaian dari docstring modul, ganti isi, posisi, waktu, dan aset sesuai cerita. Demo bukan template:
   teks, foto, dan tata letak demo tidak boleh ikut ke video jadi.
4. Palet SELALU dari BRIEF (ATURAN PALET). Foto/tekstur ikut palet lewat `B.duotone` / `B.tint`.

## Daftar kit
| Gaya | Modul | Peran palet | Catatan |
|---|---|---|---|
| S5 editorial kata | `s05_editorial_kata.py` | PAPER INK ACC HI | kata hantu tertinta saat diucapkan, coretan, banjir lingkaran, roda angka, grafik |
| S6 kolase kertas | `s06_kolase_kertas.py` + `s06_collage.js` | PAPER INK ACC HI | stop-motion 12 langkah/dtk; render `motion_blur='off'` |
| S7 arsip glow | `s07_arsip_glow.py` | DARK LIGHT INK ACC HI | kalender 3D ditembus, neon, siluet berjalan, reveal terang; pasca-render `halation.sh`; peringatan `text_occluded` kalender bertumpuk = sengaja |
| S11 tutorial langkah | `s11_tutorial_langkah.py` (mesin S14) | BG INK DARK ACC ACC2 HI | kartu UI 3D, jari sentuh, ketik |
| S12 tablescape | `s12_tablescape.py` | PAPER INK ACC HI DEEP VIG | HUD gelap + meja flat-lay |
| S13 editorial patung | `s13_editorial_patung.py` | PAPER INK INK2 ACC ACC2 DEEP ALERT | patung + dunia gelap glow |
| S14 tipografi grid | `s14_tipografi_grid.py` | BG INK DARK ACC ACC2 HI | dunia light/dark/grid |
| S16 talking head kata-mengitari | `s16_talking_kata.py` | DARK ACC HI INK LIGHT | butuh footage + matte (`npx hyperframes remove-background`); demo memakai patung diam sebagai STAND-IN; jalur video dalam sub-komposisi belum diuji lewat kit |
| S17 lyric riot (4:3) | `s17_lyric_riot.py` | CH PAPER ACC BOARD CREAM INK | SIZE 1440x1080 |
| S18 lyric UI + pill swarm | `s18_lyric_ui.py` (PILLS WALL BOARD REPEAT WORLD ORBIT POLAROID CHAT LOCK CARDS SCRAP PIXFIELD END) | INK PAPER ACC HOT C2 C3 C4 C5 C6 C7 TRK PIX MSG | 9:16 |

## Kontrak modul
`use(pal)` → palet aktif · `demo(start) -> end` → adegan contoh (dipakai gallery) · opsional `SIZE = (w, h)`.
Dasar bersama `_base.py`: `init`, `asset`, `textw`, `fit`, `tok`, `use_fonts`, `icon`, `mix`, `duotone`, `tint`,
`write_scene`, `index`. Satu adegan = satu komposisi di `compositions/`; mesin JS didefinisikan ulang per komposisi
(script komposisi HyperFrames ter-scope, mesin bersama dari komposisi lain = host null).

### Panggung 3D otomatis (`_base.DEPTH`, Afiq 2026-12-04: "2D dan 3D harus seimbang 50:50")
`write_scene` menyisipkan panggung 3D ke adegan yang belum 3D sendiri (tanpa `preserve-3d` di HTML-nya):
lapisan adegan dibungkus `translateZ` + skala kompensasi (ukuran tampak tetap 1x), latar mundur ke -ZB dengan
overscan 1,32, overlay maju; kamera panggung orbit ±6° + dolly kecil sepanjang adegan. Hitungan per kit (modul
pemanggil): adegan pertama tiap kit 2D, berikutnya bergantian, jadi tiap kit ±50:50 (kit yang 3D sendiri tetap 3D).
- `DEPTH['mode']`: `'balance'` (bawaan), `'off'` (semua datar, untuk A/B), `'all'`. Per adegan: `write_scene(..., depth=True/False)`.
- Lapisan penuh dianggap latar/overlay HANYA bila tanpa teks dan semua gambarnya juga penuh; wadah teks berukuran
  penuh tetap konten (skala bersih 1x). Lapisan `mix-blend-mode` atau tidak `absolute` tidak dibungkus.
- Terukur 2026-12-04 di demo (`ms gallery`): 20 dari 34 adegan 3D; A/B dengan `'off'` = komposisi sama, tanpa teks terpotong.

## Jebakan yang sudah terjadi (2026-12-04)
- Script komposisi ter-scope: `document` di script satu komposisi hanya melihat komposisinya. Mesin bersama yang
  dijaga `window.X ||` dari komposisi lain = `querySelector` pada null. Definisikan ulang mesin per komposisi.
- Spasi di markup bisa runtuh saat render (JANGANBERHENTI). Jarak antarkata = margin eksplisit per kata.
- `document.querySelector('[data-composition-id=ID]')` mengembalikan placeholder LUAR di index.html, bukan `#root`
  komposisi. Panggung 3D yang memakai `firstElementChild`-nya membungkus seluruh adegan sebagai satu lapisan latar
  (overscan 1,32: teks terpotong di tepi). Turun dulu lewat rantai anak tunggal berukuran penuh sampai wadah adegan.
- Aset demo tidak boleh dipakai ulang lintas kit (Afiq menolak galeri README yang gambarnya berulang); tiap kit punya
  folder `assets/demo/sNN/` sendiri, satu-satunya pengecualian patung S13.
- Wrapper ber-`mask-image` dengan tinggi 0 menghilangkan isinya. Beri wrapper ukuran kanvas penuh + gradien px.
- Emoji (S17) dirender dari font Noto sistem: mesin lain tanpa Noto Color Emoji = emoji beda/kotak.
- `text_occluded` pada kata raksasa S16 (di belakang orang) dan kalender bertumpuk S7 = grammar, bukan cacat.

## Contoh semua gaya
`ms gallery [S05 S16 ...] [--out DIR]` → `GALLERY.jpg` (3 frame per gaya, berlabel). Juga uji regresi: exit 1 bila
kit gagal dibangun, snapshot gagal, atau frame nyaris satu warna. Jalankan tiap kit diubah.
Kit baru: port dari `build/gen.py` proyek yang disetujui, palet jadi peran, `demo()` dengan aset `assets/demo/`
berlisensi bebas (catat di `assets/demo/CREDITS.md`), lalu `ms gallery <kit>` dan buka semua frame.
