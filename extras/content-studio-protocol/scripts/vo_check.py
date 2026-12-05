#!/usr/bin/env python3
"""Periksa naskah VO / talking head sebelum rekam atau TTS.

Pakai:  python3 -I vo_check.py naskah.txt [--target-sec 30] [--eja]
        (file "-" = stdin)

Keluaran: jumlah kata, perkiraan durasi, kalimat yang terlalu panjang untuk satu napas,
dan token yang rawan salah ucap (angka, Rp, %, singkatan, URL). Dengan --eja, mencetak
"versi ucap" untuk TTS (angka, Rp, %, x, S1/D3 dieja). Perkiraan durasi memakai kata per
detik hasil ukur 6 video kreator Indonesia (2026-11-25), BUKAN standar: rekam pembicara
sebenarnya, hitung ulang, lalu pakai --rate.
"""
import argparse, re, sys

# kata per detik, termasuk jeda alami. Sumber: references/video-vo-talking-head.md §2
RATES = {"pelan/emosional": 1.8, "santai/explainer": 2.3, "padat/Reels": 3.0}

SATUAN = ["nol", "satu", "dua", "tiga", "empat", "lima", "enam", "tujuh", "delapan", "sembilan"]


def terbilang(n: int) -> str:
    if n < 10:
        return SATUAN[n]
    if n == 10:
        return "sepuluh"
    if n == 11:
        return "sebelas"
    if n < 20:
        return SATUAN[n - 10] + " belas"
    if n < 100:
        s = SATUAN[n // 10] + " puluh"
        return s + (" " + SATUAN[n % 10] if n % 10 else "")
    if n < 200:
        return "seratus" + (" " + terbilang(n - 100) if n > 100 else "")
    if n < 1000:
        s = SATUAN[n // 100] + " ratus"
        return s + (" " + terbilang(n % 100) if n % 100 else "")
    if n < 2000:
        return "seribu" + (" " + terbilang(n - 1000) if n > 1000 else "")
    for besar, nama in ((10**12, "triliun"), (10**9, "miliar"), (10**6, "juta"), (1000, "ribu")):
        if n >= besar:
            s = terbilang(n // besar) + " " + nama
            return s + (" " + terbilang(n % besar) if n % besar else "")
    return str(n)


def angka_ke_ucap(m: re.Match) -> str:
    raw = m.group(0)
    desimal = None
    if "," in raw and re.search(r",\d+$", raw):
        raw, desimal = raw.rsplit(",", 1)
    n = int(raw.replace(".", ""))
    s = terbilang(n)
    if desimal is not None:
        s += " koma " + " ".join(SATUAN[int(d)] for d in desimal)
    return s


NUM = r"\d{1,3}(?:\.\d{3})+(?:,\d+)?|\d+(?:,\d+)?"


def eja(text: str) -> str:
    t = text
    t = re.sub(r"\b([SD])([1-4])\b", lambda m: {"S": "es", "D": "de"}[m.group(1)] + " " + SATUAN[int(m.group(2))], t)
    t = re.sub(r"Rp\s?(" + NUM + r")", lambda m: angka_ke_ucap(re.match(NUM, m.group(1))) + " rupiah", t)
    t = re.sub(r"(" + NUM + r")\s?%", lambda m: angka_ke_ucap(re.match(NUM, m.group(1))) + " persen", t)
    t = re.sub(r"\b(\d+)\s?[xX]\b", lambda m: SATUAN[int(m.group(1))] + " kali" if int(m.group(1)) < 10 else terbilang(int(m.group(1))) + " kali", t)
    t = re.sub(r"(?<![\w.])(" + NUM + r")(?![\w.]*\d)", angka_ke_ucap, t)
    t = t.replace("&", " dan ")
    return t


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("--target-sec", type=float)
    ap.add_argument("--rate", type=float, help="kata per detik pembicara sebenarnya (hasil ukur)")
    ap.add_argument("--eja", action="store_true")
    a = ap.parse_args()
    text = sys.stdin.read() if a.file == "-" else open(a.file, encoding="utf-8").read()
    # abaikan baris penanda ([jeda], # komentar)
    body = "\n".join(l for l in text.splitlines() if l.strip() and not l.lstrip().startswith(("#", "[")))
    words = body.split()
    n = len(words)
    sents = [s.strip() for s in re.split(r"(?<=[.!?])\s+|\n", body) if s.strip()]
    print(f"Kata: {n}   Kalimat: {len(sents)}   Rata-rata {n / max(len(sents), 1):.1f} kata/kalimat")

    rates = dict(RATES)
    if a.rate:
        rates = {"pembicara ini": a.rate}
    for nama, r in rates.items():
        print(f"  {nama:18s} {r:.1f} kata/dtk -> {n / r:5.1f} dtk")
    if a.target_sec:
        r = a.rate or 2.3
        status = "pas" if abs(n / r - a.target_sec) <= a.target_sec * 0.1 else ("kepanjangan" if n / r > a.target_sec else "kependekan")
        print(f"Target {a.target_sec:.0f} dtk: kira-kira {a.target_sec * (a.rate or 2.0):.0f}-{a.target_sec * (a.rate or 2.6):.0f} kata; sekarang {n} kata -> {status} (laju {r:.1f})")

    bad = 0
    for i, s in enumerate(sents, 1):
        w = len(s.split())
        if w > 15:
            bad += 1
            print(f"[CEK] kalimat {i} ({w} kata): kepanjangan untuk satu napas, pecah: \"{s[:60]}...\"")

    flags = []
    for m in re.finditer(r"Rp\s?\d[\d.,]*|\d[\d.,]*\s?%|\b[SD][1-4]\b|\d[\d.,]*|\b[A-Z]{2,6}\b|https?://\S+|\b\S+\.(?:ac\.id|co\.id|id|com)\S*|\S*@\S+|[/&+]", body):
        flags.append(m.group(0))
    seen = []
    for f in flags:
        if f not in seen:
            seen.append(f)
    if seen:
        print("Rawan salah ucap (tulis cara ucapnya untuk TTS, atau latih penutur):")
        for f in seen[:25]:
            print("  -", f)
    if a.eja:
        print("\n== VERSI UCAP (periksa lagi; singkatan huruf dan URL tidak diubah) ==")
        print(eja(body))
    return 0


if __name__ == "__main__":
    sys.exit(main())
