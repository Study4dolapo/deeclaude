#!/usr/bin/env python3
"""Turn a dialogue screenplay into a shot list and per-character voice-line files.

Usage: python screenplay_to_shots.py screenplay.md --out OUTDIR [--wps 2.5] [--max-sec 8]

Screenplay format:
  ## SCENE 1 — INT. KITCHEN — NIGHT
  [ACTION] Sarah slams the letter on the table.
  SARAH (furious): How long, Mark?

Writes:
  OUTDIR/shots.csv, OUTDIR/shots.json   one row per line/action (long lines split)
  OUTDIR/voice-lines/<CHARACTER>.csv    lines to generate per voice
  OUTDIR/voice-script.md                full read-through by scene
"""
import argparse, csv, json, os, re

SCENE = re.compile(r"^#{1,3}\s*(SCENE\s*(\d+)\b.*)$", re.I)
DIALOGUE = re.compile(r"^([A-Z][A-Z0-9 .'\-]{0,30}?)\s*(?:\(([^)]*)\))?\s*:\s*(.+)$")
ACTION = re.compile(r"^\[(ACTION|INSERT|REACTION)\]\s*(.+)$", re.I)


def split_line(text, max_words):
    """Split a spoken line at sentence/clause breaks so each part fits one clip."""
    words = text.split()
    if len(words) <= max_words:
        return [text]
    parts, cur = [], []
    for sent in re.split(r"(?<=[.!?…])\s+", text):
        sw = sent.split()
        if cur and len(cur) + len(sw) > max_words:
            parts.append(" ".join(cur)); cur = []
        while len(sw) > max_words:
            cut = max((i + 1 for i, w in enumerate(sw[:max_words])
                       if w.endswith((",", ";", "—", "-")) and i + 1 >= max_words // 2), default=max_words)
            parts.append(" ".join(sw[:cut])); sw = sw[cut:]
        cur += sw
    if cur:
        parts.append(" ".join(cur))
    return parts


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("screenplay")
    ap.add_argument("--out", required=True)
    ap.add_argument("--wps", type=float, default=2.5, help="spoken words per second (2.5 = 150 wpm)")
    ap.add_argument("--max-sec", type=float, default=8.0, help="longest clip your video/lip-sync tool makes")
    a = ap.parse_args()
    max_words = max(5, int(a.wps * a.max_sec))

    shots, scene_no, scene_head = [], 0, ""
    shot_in_scene = line_in_scene = 0
    last_speakers = []  # speakers in current scene, most recent last

    def add(kind, speaker, emotion, text, seconds, line_id=""):
        nonlocal shot_in_scene
        shot_in_scene += 1
        listener = next((s for s in reversed(last_speakers) if s != speaker), "") if speaker else ""
        shots.append({
            "shot": f"S{scene_no:02d}-{shot_in_scene:03d}", "scene": scene_no, "scene_heading": scene_head,
            "kind": kind, "speaker": speaker, "listener": listener, "emotion": emotion,
            "text": text, "seconds": seconds, "voice_file": line_id,
        })

    with open(a.screenplay, encoding="utf-8") as f:
        for raw in f:
            line = raw.strip()
            if not line:
                continue
            m = SCENE.match(line)
            if m:
                scene_head = m.group(1).strip()
                scene_no = int(m.group(2))
                shot_in_scene = line_in_scene = 0
                last_speakers = []
                continue
            if line.startswith("#") or line.startswith(("*", ">", "---")):
                continue
            if scene_no == 0:
                scene_no, scene_head = 1, "SCENE 1"
            m = ACTION.match(line)
            if m:
                add(m.group(1).lower(), "", "", m.group(2).strip(), 3)
                continue
            m = DIALOGUE.match(line)
            if m and not m.group(1).strip().startswith(("INT", "EXT")):
                speaker = m.group(1).strip()
                emotion = (m.group(2) or "").strip()
                text = m.group(3).strip().strip('"')
                for part in split_line(text, max_words):
                    line_in_scene += 1
                    vid = f"S{scene_no:02d}_L{line_in_scene:03d}_{re.sub(r'[^A-Z0-9]+', '', speaker)}"
                    secs = max(2, min(int(a.max_sec), round(len(part.split()) / a.wps + 0.5)))
                    add("dialogue", speaker, emotion, part, secs, vid)
                last_speakers.append(speaker)
                continue
            add("action", "", "", line, 3)  # untagged prose = action

    # first speaker of a scene has no earlier listener: use the next different speaker in that scene
    for i, s in enumerate(shots):
        if s["kind"] == "dialogue" and not s["listener"]:
            s["listener"] = next((t["speaker"] for t in shots[i + 1:] if t["scene"] == s["scene"]
                                  and t["speaker"] and t["speaker"] != s["speaker"]), "")

    os.makedirs(os.path.join(a.out, "voice-lines"), exist_ok=True)
    fields = ["shot", "scene", "scene_heading", "kind", "speaker", "listener", "emotion", "text", "seconds", "voice_file"]
    with open(os.path.join(a.out, "shots.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields); w.writeheader(); w.writerows(shots)
    with open(os.path.join(a.out, "shots.json"), "w", encoding="utf-8") as f:
        json.dump(shots, f, indent=1, ensure_ascii=False)

    by_char = {}
    for s in shots:
        if s["kind"] == "dialogue":
            by_char.setdefault(s["speaker"], []).append(s)
    for char, rows in by_char.items():
        path = os.path.join(a.out, "voice-lines", f"{re.sub(r'[^A-Za-z0-9]+', '_', char)}.csv")
        with open(path, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f); w.writerow(["voice_file", "emotion", "line"])
            for r in rows:
                w.writerow([r["voice_file"] + ".mp3", r["emotion"], r["text"]])

    md, cur = ["# Voice script (read-through)", ""], None
    for s in shots:
        if s["scene"] != cur:
            cur = s["scene"]; md += ["", f"## {s['scene_heading']}", ""]
        if s["kind"] == "dialogue":
            md.append(f"**{s['speaker']}** ({s['emotion']}) `{s['voice_file']}`: {s['text']}")
        else:
            md.append(f"*[{s['kind'].upper()}] {s['text']}*")
    with open(os.path.join(a.out, "voice-script.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(md) + "\n")

    total = sum(s["seconds"] for s in shots)
    n_dlg = sum(1 for s in shots if s["kind"] == "dialogue")
    print(f"{len(shots)} shots ({n_dlg} dialogue) across {len({s['scene'] for s in shots})} scenes, "
          f"{len(by_char)} speaking characters, ~{total // 60}m{total % 60:02d}s -> {a.out}")


if __name__ == "__main__":
    main()
