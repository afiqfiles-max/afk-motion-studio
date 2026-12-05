#!/usr/bin/env python3
"""transcribe.py — local word-level transcript for a user VO / talking-head file (faster-whisper, CPU).

Writes the HyperFrames word shape (array of {text,start,end}) so media-use tools
(transcript-cut.mjs, audio-duck.mjs) and per-word kinetic type can consume it directly,
plus phrases.json: words grouped into on-screen phrases (the "32-phrase sync" unit).

Run with the motion-studio venv:
  ~/.local/share/motion-studio/venv/bin/python transcribe.py VO.wav --out-dir build/vo \
      [--model small] [--lang id] [--max-words 4] [--gap 0.35]

Model guide on this VPS (CPU, ~1 GB free RAM): tiny < base < small (default; good for clear
Indonesian VO) < medium (slow, ~2 GB RAM — only for noisy recordings, run in background).
"""
import argparse, json, os, sys, time


def group_phrases(words, max_words, gap):
    phrases, cur = [], []
    for w in words:
        brk = cur and (len(cur) >= max_words or w["start"] - cur[-1]["end"] > gap
                       or cur[-1]["text"].rstrip().endswith((".", ",", "?", "!", ";", ":")))
        if brk:
            phrases.append(cur); cur = []
        cur.append(w)
    if cur:
        phrases.append(cur)
    return [{"i": i, "text": " ".join(x["text"] for x in p), "start": p[0]["start"], "end": p[-1]["end"],
             "words": len(p)} for i, p in enumerate(phrases)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("media")
    ap.add_argument("--out-dir", default=".")
    ap.add_argument("--model", default="small")
    ap.add_argument("--lang", default="id")
    ap.add_argument("--max-words", type=int, default=4, help="words per on-screen phrase (2-4 kinetic, <=7 explainer)")
    ap.add_argument("--gap", type=float, default=0.35, help="silence (s) that forces a phrase break")
    a = ap.parse_args()
    from faster_whisper import WhisperModel

    os.makedirs(a.out_dir, exist_ok=True)
    t0 = time.time()
    model = WhisperModel(a.model, device="cpu", compute_type="int8")
    # Decode with system ffmpeg (handles mp4/mov/odd WAV codecs that PyAV's decoder rejects).
    import subprocess, numpy as np
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", a.media, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"],
                         capture_output=True, check=True).stdout
    audio = np.frombuffer(raw, np.int16).astype(np.float32) / 32768.0
    segs, info = model.transcribe(audio, language=a.lang, word_timestamps=True, vad_filter=True,
                                  beam_size=5)
    words = []
    for s in segs:
        for w in (s.words or []):
            t = w.word.strip()
            if t:
                words.append({"text": t, "start": round(w.start, 3), "end": round(w.end, 3),
                              "p": round(w.probability, 3)})
    if not words:
        sys.exit("no words recognised — check the file has speech and --lang")
    phrases = group_phrases(words, a.max_words, a.gap)
    json.dump(words, open(os.path.join(a.out_dir, "transcript.json"), "w"), ensure_ascii=False, indent=1)
    json.dump(phrases, open(os.path.join(a.out_dir, "phrases.json"), "w"), ensure_ascii=False, indent=1)
    low = [w for w in words if w["p"] < 0.5]
    print(f"words={len(words)} phrases={len(phrases)} dur={info.duration:.2f}s lang={info.language} "
          f"model={a.model} took={time.time()-t0:.1f}s low_conf={len(low)}")
    if low:
        print("  check these words by ear (p<0.5):", ", ".join(f"{w['text']}@{w['start']}" for w in low[:15]))
    for p in phrases[:40]:
        print(f"  [{p['start']:6.2f}-{p['end']:6.2f}] {p['text']}")


if __name__ == "__main__":
    main()
