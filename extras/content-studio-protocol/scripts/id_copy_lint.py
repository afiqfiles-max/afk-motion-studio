#!/usr/bin/env python3
"""Pengecek pola "rasa terjemahan" dan "rasa AI" pada copy berbahasa Indonesia.

Pakai:
  python3 -I id_copy_lint.py draf.txt [--register kamu|lo|anda|kak]
  echo "teks" | python3 -I id_copy_lint.py - --register kamu

KERAS = hampir selalu salah, wajib diperbaiki. CEK = nilai konteksnya.
Exit 1 bila ada temuan KERAS. Lolos pengecek bukan berarti copy bagus:
tetap baca lantang (lihat references/bahasa-indonesia-alami.md).
"""
import re
import sys

K, C = "KERAS", "CEK"

# (regex, tingkat, saran). Semua case-insensitive.
RULES = [
    # Struktur warisan bahasa Inggris
    (r"\byang mana\b(?!\s*\?)", K, "'yang mana' sebagai penghubung (which): pakai 'yang' atau pecah kalimat"),
    (r",\s*di mana\b(?!\s*\?)", K, "', di mana' relatif (where): pakai 'yang', 'tempat', atau pecah kalimat"),
    (r"\b(tempat|saat|waktu|kondisi|situasi|era|dunia|platform|aplikasi|kelas|program|acara|zaman)\s+di mana\b(?!\s*\?)", K, "'X di mana' relatif: pakai 'yang'/'saat'/'tempat'"),
    (r"\bmemungkinkan\s+(\w+\s+)?untuk\b", K, "'memungkinkan ... untuk' (allows to): tulis langsung kata kerjanya ('Bayar dari aplikasi')"),
    (r"\bmelakukan\s+(pendaftaran|pembayaran|pengecekan|pemesanan|registrasi|login|pembelian|pengisian|pengiriman|penginputan|penilaian|pengecekan|konfirmasi)\b", K, "'melakukan + nomina': pakai kata kerjanya (daftar, bayar, cek, pesan)"),
    (r"\bmelakukan\s+(?!(pendaftaran|pembayaran|pengecekan|pemesanan|registrasi|login|pembelian|pengisian|pengiriman|penginputan|penilaian|konfirmasi)\b)(pe|per|ke)\w+an\b", C, "'melakukan + nomina' (do the X-ing): cek apakah kata kerjanya lebih hidup ('kuliah', 'ngecek')"),
    (r"\b(kesulitan|kendala|kemudahan)\s+dalam\b", C, "'kesulitan dalam' (difficulty in): 'susah bagi waktu', 'gampang daftar'"),
    (r"\b(di ?mana saja dan kapan saja|kapan saja dan di ?mana saja)\b", C, "klise 'anytime, anywhere': sebut situasinya ('habis Magrib', 'pas istirahat siang')"),
    (r"\bjangan (sampai )?(lewatkan|ketinggalan)\b|\bkesempatan emas\b|\bsekarang juga\b", C, "klise iklan (FOMO generik): ganti alasan konkret atau CTA tenang"),
    (r"\[NEED\b|\bTODO\b|\bXXX\b|\[(isi|ganti)[^\]]*\]", K, "penanda belum selesai (NEED/TODO/placeholder): isi dari sumber asli atau buang sebelum serah"),
    (r"[\u4e00-\u9fff\u3040-\u30ff\uac00-\ud7af]+", K, "karakter Mandarin/Jepang/Korea nyasar: kebocoran model, ganti dengan kata Indonesia"),
    (r"\btanpa\b[^.!?\n]{1,40},\s*(dan\s+)?tanpa\b[^.!?\n]{1,40},\s*(dan\s+)?tanpa\b", C, "daftar negasi 'tanpa A, tanpa B, tanpa C': sebut yang terjadi, simpan satu 'tanpa' yang nyata dekat CTA"),
    (r"(^|[.!?]\s+)bukan\s+[^.!?\n]{2,60}[.!?]\s+(tapi|melainkan|ini|itu)\b", C, "kontras 'Bukan X. Y.' (not X, it's Y): nyatakan Y langsung dengan alasannya"),
    (r"\b(ribuan|jutaan|ratusan)\s+(orang|pelanggan|mahasiswa|klien|pengguna|umkm)\s+(sudah|telah|udah)\b", C, "klaim jumlah besar tanpa angka/sumber: sebut angka asli bersumber atau satu kejadian spesifik"),
    (r"\b(membantu|mampu|berusaha|memutuskan|berhasil)\s+untuk\b", C, "'untuk' setelah kata kerja biasanya mubazir"),
    (r"\bapakah\s+(kamu|anda|lo|lu|kalian|kakak|kak)\s+(lelah|capek|pernah|tahu|siap|ingin|mau|sedang|merasa|sering|bingung)\b", C, "'Apakah kamu...?' terdengar terjemahan di laras santai: 'Pernah ngerasa...?' / langsung nyatakan"),
    (r"\bbayangkan\b", C, "'Bayangkan...' (Imagine): mulai dari situasi konkret"),
    (r"\bsiap untuk\b", C, "'Siap untuk...?' (Ready to): 'Mau mulai?' / CTA langsung"),
    (r"\bsebuah\s+(solusi|perjalanan|langkah|cara|pengalaman|kesempatan|platform|inovasi)\b", K, "'sebuah' = artikel 'a' Inggris: buang"),
    (r"\b(ini|itu)\s+adalah\b", C, "'ini/itu adalah' (it is): sering bisa dibuang ('Begini caranya')"),
    (r"\b(para|banyak|beberapa|berbagai|sejumlah|semua)\s+(\w+)-\2\b", K, "jamak ganda: 'para mahasiswa', bukan 'para mahasiswa-mahasiswa'"),
    (r"\b(manfaat|harga|fitur|kualitas|tujuan|keunggulan|kelebihan|kekurangan|desain|isi)\s+dari\b", C, "'dari' posesif (of): 'manfaat produk ini'"),
    (r"\bmemiliki\b", C, "'memiliki' (have) sering kaku: 'ada', 'punya', 'bisa'"),
    (r"(^|[.!?]\s+)dengan\s+(menggunakan|memakai|mengikuti|bergabung)\b", C, "'Dengan menggunakan...' di awal kalimat: 'Pakai...'"),
    (r"\bkamu akan (mendapatkan|mendapat|belajar|bisa)\b|\banda akan (mendapatkan|mendapat|belajar|bisa)\b", C, "'akan' berlebih (will): 'Dapat sertifikat'"),
    # Frasa calque dan klise AI
    (r"\b(ke\s+)?level\s+(berikutnya|selanjutnya)\b|\bnext level\b", K, "calque 'next level': sebut hasil konkretnya"),
    (r"\b(membuka|buka)\s+potensi\b", K, "calque 'unlock potential'"),
    (r"\bmemainkan peran\b", K, "calque 'play a role': 'penting buat...'"),
    (r"\bmembuat perbedaan\b", K, "calque 'make a difference'"),
    (r"\bdi ujung jari\b", K, "calque 'at your fingertips'"),
    (r"\bjangan ragu untuk\b", K, "calque 'don't hesitate to': 'Tanya aja lewat WA'"),
    (r"\bmerasa bebas untuk\b", K, "calque 'feel free to'"),
    (r"\b(mari kita selami|menyelami lebih dalam|selami lebih dalam)\b", K, "calque 'let's dive in'"),
    (r"\bkami (hadir|ada) di sini untuk (anda|kamu)\b", K, "calque 'we're here for you'"),
    (r"\bperjalanan\s+(belajar|karier|karir|bisnis|kuliah)?\s*(mu|anda|kamu)\b|\bperjalanan(mu)\b", C, "calque 'your journey': sebut prosesnya"),
    (r"\bsempurna untuk\b", C, "calque 'perfect for'"),
    (r"\bapa yang membuat\b.{0,40}\bberbeda\b", K, "calque 'What makes X different?'"),
    (r"\bdi sinilah\b.{0,40}\b(berperan|hadir|masuk|datang)\b", K, "calque 'This is where X comes in'"),
    (r"\bini (bukan|bukanlah) (tentang|soal)\b", K, "pola 'It's not about X': nyatakan isinya langsung"),
    (r"(^|\n|[.!?]\s+)(hasilnya|masalahnya|solusinya|rahasianya|jawabannya)\?", C, "'Hasilnya?' (The result?): pola tanya-jawab sendiri"),
    # Pembuka, transisi, penutup kosong
    (r"\bdi era (digital|modern|serba)\b|\bserba cepat ini\b|\bera yang serba\b", K, "pembuka kosong 'di era digital': mulai dari fakta"),
    (r"\blanskap\b|\bterus berkembang\b", K, "klise AI 'lanskap yang terus berkembang'"),
    (r"\bdengan semakin (meningkat|berkembang|pesat|maju)", K, "pembuka klise 'Dengan semakin meningkatnya'"),
    (r"\b(tak|tidak) dapat (dipungkiri|disangkal)\b", K, "klise 'tak dapat dipungkiri'"),
    (r"\b(sangat penting untuk dicatat|perlu dicatat bahwa|penting untuk diingat bahwa)\b", K, "klise 'it is important to note'"),
    (r"\bdi dunia\s+(?!ini\b|itu\b|nyata\b)\w+\s+yang\b", K, "pembuka 'Di dunia X yang...' (In the world of)"),
    (r"\bpada (akhirnya|intinya)\b", C, "transisi klise AI 'pada akhirnya/pada intinya'"),
    (r"\bsemoga bermanfaat\b", K, "penutup basi 'Semoga bermanfaat'"),
    (r"\btunggu apa lagi\b", C, "CTA klise 'tunggu apa lagi'"),
    (r"\b(halo|hai|hi) (guys|semuanya|gaes)\b", C, "pembuka sapaan basa-basi"),
    (r"(^|[.!?]\s+)(faktanya|percayalah|tentu saja|yang pasti)\b", C, "penanda terlalu yakin"),
    # Kata besar tanpa isi
    (r"\bsolusi\s+(terbaik|tepat|terpadu|inovatif|lengkap|cerdas|praktis|menyeluruh)\b", K, "'solusi terbaik/terpadu': sebut apa yang dikerjakan"),
    (r"\b(revolusioner|transformatif|holistik|terdepan|memberdayakan|tanpa batas|game.?changer|seamless|groundbreaking)\b", K, "kata besar tanpa isi"),
    (r"\binovatif\b|\binovasi terkini\b", C, "'inovatif' tanpa bukti: sebut inovasinya"),
    (r"\bsolusi\b", C, "'solusi' sering kosong: sebut tindakannya"),
    # Superlatif (Etika Pariwara Indonesia 1.2.2)
    (r"\b(terbaik|termurah|terlengkap|terpercaya|tercepat|terbesar|nomor (1|satu)|no\.?\s?1|#1|paling (murah|bagus|lengkap|cepat))\b", C, "superlatif: wajib ada bukti (EPI 1.2.2), kalau tidak, ganti fakta"),
    (r"\b\d{1,3}(,\d+)?\s?%\s+(orang|pengguna|mahasiswa|kreator|pebisnis|dari kalian|kamu)\b", C, "statistik persen di hook: wajib sumber, jangan karangan"),
    # Pleonasme
    (r"\badalah merupakan\b|\bdemi untuk\b|\bagar supaya\b|\bsangat[ \t]+\w+[ \t]+sekali\b", K, "pleonasme: pilih salah satu"),
    # Ejaan yang sering salah
    (r"\bsilahkan\b", K, "ejaan: silakan"),
    (r"\bpraktek\b", K, "ejaan: praktik"),
    (r"\bresiko\b", K, "ejaan: risiko"),
    (r"\baktifitas\b", K, "ejaan: aktivitas"),
    (r"\bkwalitas\b", K, "ejaan: kualitas"),
    (r"\bijin\b", K, "ejaan: izin"),
    (r"\bnasehat\b", K, "ejaan: nasihat"),
    (r"\bmerubah\b", K, "ejaan: mengubah"),
    (r"\bantri\b", K, "ejaan: antre"),
    (r"\bapotik\b", K, "ejaan: apotek"),
    (r"\bjaman\b", K, "ejaan: zaman"),
    (r"\bsekedar\b", K, "ejaan: sekadar"),
    (r"\banalisa\b", K, "ejaan: analisis"),
    (r"\bterlanjur\b", K, "ejaan: telanjur"),
    (r"\bkadaluarsa\b|\bkadaluwarsa\b", K, "ejaan: kedaluwarsa"),
    (r"\bhimbau(an)?\b", K, "ejaan: imbau/imbauan"),
    (r"\bmengkonsumsi\b", K, "ejaan: mengonsumsi"),
    (r"\bdiantara\b", K, "ejaan: di antara"),
    (r"\bkedepannya\b", K, "ejaan: ke depannya"),
    (r"\bdimana\b", K, "ejaan: di mana (dan cek apakah ini 'where' relatif)"),
    (r"\bsistim\b", K, "ejaan: sistem"),
    (r"\bjadual\b", K, "ejaan: jadwal"),
    (r"\bRp\.\s?\d|\bRp\s\d", K, "penulisan rupiah: Rp189.000 (tanpa titik/spasi)"),
]

REG_WORDS = {
    "kamu": r"\bkamu\b",
    "lo": r"\b(lo|lu|elo|elu|loe)\b",
    "anda": r"\banda\b",
    "kak": r"\bkak(ak)?\b",
}
SELF_WORDS = {"gue": r"\bgue\b", "gua": r"\bgua\b", "gw": r"\bgw\b"}
NEG_WORDS = {"nggak": r"\bnggak\b", "gak": r"\bgak\b", "ga": r"\bga\b", "enggak": r"\benggak\b"}
CORREL = r"\btidak (hanya|cuma|sekadar)\b.{1,80}?\b(tetapi|tapi|namun)\s+juga\b|\bbukan (hanya|sekadar|cuma)\b.{1,80}?\b(tetapi|tapi|melainkan)\b"


def lineno(text, pos):
    return text.count("\n", 0, pos) + 1


def lint(text, register=None):
    out = []
    for pat, lvl, tip in RULES:
        for m in re.finditer(pat, text, re.I | re.M):
            out.append((lineno(text, m.start()), lvl, m.group(0).strip(), tip))

    # Korelatif: sekali = CEK, lebih dari sekali = KERAS
    cor = list(re.finditer(CORREL, text, re.I | re.S))
    for m in cor:
        out.append((lineno(text, m.start()), K if len(cor) > 1 else C, m.group(0)[:50] + "...",
                    f"korelatif 'tidak hanya/bukan sekadar ... tapi' ({len(cor)}x): maksimal sekali"))

    # Tanda pisah: sisipan berpasangan sah (EYD; dipakai Mojok/Narabahasa). Yang terbaca AI
    # adalah pisah tunggal ala Inggris sebelum punchline. Cukup satu peringatan ringkas.
    dashes = [m.start() for m in re.finditer("—", text)]
    if len(dashes) > 2:
        out.append((lineno(text, dashes[0]), C, f"— x{len(dashes)}",
                    "banyak tanda pisah: pasangan sisipan boleh; pisah tunggal sebelum punchline ganti koma/titik/titik dua"))

    # Tiga fragmen pendek berturut-turut ("Kering. Dingin. Membosankan.")
    sents = [s.strip() for s in re.split(r"(?<=[.!?])\s+", text) if s.strip()]
    for i in range(len(sents) - 2):
        trio = sents[i:i + 3]
        if all(len(re.findall(r"\w+", s)) <= 2 for s in trio):
            out.append((lineno(text, text.find(trio[0])), C, " ".join(trio)[:50], "tiga fragmen dramatis berturut-turut (pola template)"))

    # Register
    found = {k: len(re.findall(p, text, re.I)) for k, p in REG_WORDS.items()}
    used = [k for k, n in found.items() if n]
    if register:
        for k in used:
            if k != register:
                out.append((0, K, f"{k} x{found[k]}", f"register '{register}' dipilih, tapi ada sapaan '{k}'"))
    elif len(used) > 1:
        out.append((0, K, ", ".join(f"{k} x{found[k]}" for k in used), "sapaan campur dalam satu karya: pilih satu"))
    selfs = [k for k, p in SELF_WORDS.items() if re.search(p, text, re.I)]
    if len(selfs) > 1:
        out.append((0, C, "/".join(selfs), "ejaan kata ganti campur (gue/gua/gw): pilih satu"))
    negs = [k for k, p in NEG_WORDS.items() if re.search(p, text, re.I)]
    if len(negs) > 1:
        out.append((0, C, "/".join(negs), "ejaan 'nggak/gak/ga/enggak' campur: pilih satu"))
    return sorted(out, key=lambda r: (r[0], r[1]))


def main(argv):
    args = [a for a in argv if not a.startswith("--")]
    register = None
    if "--register" in argv:
        i = argv.index("--register")
        register = argv[i + 1].lower() if i + 1 < len(argv) else None
        args = [a for a in args if a != register]
        if register not in REG_WORDS:
            sys.exit(f"--register harus salah satu: {', '.join(REG_WORDS)}")
    if not args:
        sys.exit(__doc__)
    text = sys.stdin.read() if args[0] == "-" else open(args[0], encoding="utf-8").read()
    res = lint(text, register)
    for ln, lvl, hit, tip in res:
        where = f"baris {ln}" if ln else "seluruh teks"
        print(f"[{lvl}] {where}: \"{hit}\" -> {tip}")
    nk = sum(1 for r in res if r[1] == K)
    nc = len(res) - nk
    print(f"\nRingkasan: {nk} KERAS, {nc} CEK. " + ("Perbaiki semua KERAS." if nk else "Tidak ada KERAS. Tetap baca lantang."))
    return 1 if nk else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
