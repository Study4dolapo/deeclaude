#!/usr/bin/env python3
"""Split a narration/dialogue script into 3-5 second beats.

Usage: python split_beats.py script.md --out OUTDIR [--wps 2.5] [--max-sec 5]

Lines starting with '#' are segment headings (not narration). Lines like
'NAME (emotion): text' are treated as dialogue; the speaker is kept per beat.
Writes OUTDIR/beats.json and OUTDIR/beats.csv.
"""
import argparse, csv, json, os, re

DIALOGUE = re.compile(r"^([A-Z][A-Z0-9 .'-]{1,30})(\s*\([^)]*\))?:\s*(.+)$")


def chunks(text, max_words):
    """Split text into sentence/clause chunks of at most max_words words."""
    sentences = re.split(r"(?<=[.!?])\s+", text.strip())
    out = []
    for s in sentences:
        words = s.split()
        while len(words) > max_words:
            # prefer breaking at a comma/semicolon inside the window
            window = words[:max_words]
            cut = max((i + 1 for i, w in enumerate(window) if w.endswith((",", ";", ":", "—"))
                       and i + 1 >= max_words // 2), default=max_words)
            out.append(" ".join(words[:cut]))
            words = words[cut:]
        if words:
            out.append(" ".join(words))
    # merge tiny trailing fragments into the previous chunk when it still fits
    merged = []
    for c in out:
        if merged and len(c.split()) < 3 and len(merged[-1].split()) + len(c.split()) <= max_words:
            merged[-1] += " " + c
        else:
            merged.append(c)
    return merged


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("script")
    ap.add_argument("--out", required=True)
    ap.add_argument("--wps", type=float, default=2.5, help="spoken words per second (2.5 = 150 wpm)")
    ap.add_argument("--max-sec", type=float, default=5.0)
    a = ap.parse_args()

    max_words = max(4, int(a.wps * a.max_sec))
    beats, segment, n = [], "", 0
    with open(a.script, encoding="utf-8") as f:
        for raw in f:
            line = raw.strip()
            if not line or line.startswith(("*", ">", "---")):
                continue
            if line.startswith("#"):
                segment = line.lstrip("#").strip()
                continue
            speaker, text = "NARRATOR", line
            m = DIALOGUE.match(line)
            if m:
                speaker, text = m.group(1).strip(), m.group(3)
            for c in chunks(text, max_words):
                n += 1
                secs = max(3, min(int(a.max_sec), round(len(c.split()) / a.wps)))
                beats.append({"beat": f"{n:04d}", "segment": segment, "speaker": speaker,
                              "text": c, "seconds": secs})

    os.makedirs(a.out, exist_ok=True)
    with open(os.path.join(a.out, "beats.json"), "w", encoding="utf-8") as f:
        json.dump(beats, f, indent=1, ensure_ascii=False)
    with open(os.path.join(a.out, "beats.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["beat", "segment", "speaker", "text", "seconds"])
        w.writeheader()
        w.writerows(beats)
    total = sum(b["seconds"] for b in beats)
    print(f"{len(beats)} beats, ~{total // 60}m{total % 60:02d}s -> {a.out}")


if __name__ == "__main__":
    main()
