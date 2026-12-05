# Indonesian on-screen copy (anti-slop, anti-translationese)

Default register: **kamu** (Reels, students, Gen-Z/millennials). Use **Anda** only when the
brief says B2B/institutional-formal. Jambi Malay dialect only when the brief asks (kampus klien
video ads: biso, gek, nian, galak, kanti, no pacak).

Full guide (calques, AI rhetoric, spelling, local techniques, VO rules):
`~/.claude/skill-lib/content-studio-protocol/references/bahasa-indonesia-alami.md`. Before the copy
deck is final, run `python3 -I ~/.claude/skill-lib/content-studio-protocol/scripts/id_copy_lint.py
copy.txt --register kamu` (on-screen text + VO lines in one file) → 0 KERAS. The list below is a
short summary; when they differ, the guide wins.

Video copy (spoken vs written, words-per-second timing, VO vs on-screen split, TTS spoken forms, subtitles, talking head): `~/.claude/skill-lib/content-studio-protocol/references/video-vo-talking-head.md`. Check duration and risky tokens with `python3 -I ~/.claude/skill-lib/content-studio-protocol/scripts/vo_check.py vo.txt --target-sec N [--rate R] [--eja]` before TTS or recording, then `vo_tighten.sh`.

## Density
- Kinetic type: **2–4 words per shot**. Explainer line: **max 5–7 words**.
- One idea per shot. If a shot needs a comma, it is probably two shots.

## Arc
Starting state (the real pain, concrete) → Turn (the product/service steps in) → Payoff (a
concrete result). Then CTA with a real contact.

## Black list
- AI slop words: revolusioner, membuka potensi penuh, di era digital yang serba cepat ini,
  game-changer, solusi terpadu/all-in-one, mulus/seamless, tingkatkan ke level berikutnya, masa
  depan telah tiba, memberdayakan, tanpa batas.
- Translationese: "Memperkenalkan cara baru untuk…", "Apakah Anda lelah dengan…", "Hal tersebut
  dapat membantu Anda untuk…", "yang mana", "dalam rangka", "adalah merupakan".
- Fixes: "Capek input data berulang?" not "Apakah Anda lelah…"; "Cek untung-rugi harian dalam 5
  detik" not "Memperkenalkan cara baru…".

## Truth rules
- Every claim, number, feature, and hashtag comes verbatim from the client's material or the live
  official site, captured the same day (brand kits list `verbatim_claims`). Sharpen rhythm, never
  invent substance.
- Visual claims count too: a pin on a map, a checkmark, a number or a logo states a fact. Source it or ask Afiq, then record it in `FACTS.md`.
- Never hardcode dates, fees, quotas, deadlines. Point to the official page instead
  ("Cek jadwal di pmb.kampus.ac.id").
- Contacts only from the brand kit `contacts` block.

## Read-aloud test (mandatory)
Say each line out loud as if texting a friend. If it sounds like a press release, a textbook, or
Google Translate, rewrite it. Keep slang light and current; no forced "gaskeun" unless the brand
already talks like that.

## Format of the copy deck (put it in the beat map)
| beat | on-screen text (words) | job of the key word | VO line (if any) |
