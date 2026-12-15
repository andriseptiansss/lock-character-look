#!/usr/bin/env python3
"""Lock the Character, Lock the Look — reusable AI video formula.

Writes the formula (1000 characters max) to
<MAKEFUN_OUTPUT_DIR>/entry.txt, default /output.
"""

import os
from pathlib import Path

TEXT = (
    "1 sheet: front/side/back/three-quarter of [name], same "
    "pose, plain bg. anchors, pasted into every prompt: face "
    "[shape/eyes], hair [cut/colour], outfit [exact items], "
    "palette [4 hex], proportions [heads tall]. 2 shot: "
    "'[anchors], [action], [expression], [camera+lens], "
    "[lighting], [style], seed [fixed], ref [sheet crop]'. "
    "negative: 'different face, extra fingers, changed outfit, "
    "text, watermark'. 3 continuity: same seed/ref/LoRA-or-"
    "adapter every shot, wardrobe/props/bg named identically, "
    "last frame of shot N = ref for N+1, cut on movement. "
    "4 sound: voice profile [age/pitch/accent/pace] locked, "
    "same TTS settings, time dialogue, lip-sync after picture "
    "lock, room tone under cuts, music -18dB under voice, SFX "
    "on visible steps/hits only. 5 finish: upscale 2x post-"
    "edit, interpolate 24fps, deflicker, re-roll worst 10 "
    "frames, export 1080x1920 h264, -14 LUFS. face drifts? "
    "raise ref weight, shorter shots. outfit changes? outfit "
    "into anchors, drop style words."
)

MIN_CHARS = 1
MAX_CHARS = 1000
REQUIRED = ("sheet", "anchors", "negative", "seed", "LoRA",
            "lip-sync", "upscale", "export")


def check(text):
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text)))
    if not text.strip():
        raise ValueError("entry is only white space")
    missing = [word for word in REQUIRED if word not in text]
    if missing:
        raise ValueError("missing: " + ", ".join(missing))
    return text


def main():
    check(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(TEXT)
    print(len(TEXT))


if __name__ == "__main__":
    main()
