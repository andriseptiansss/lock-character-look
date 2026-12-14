#!/usr/bin/env python3
"""Lock the Character, Lock the Look.

Writes one dense reusable AI video formula, 1000 characters
or fewer, to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output).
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

# Gate: /output/entry.txt must be UTF-8 text of 1 to 1000 characters.
MIN_TEXT_LENGTH = 1
MAX_TEXT_LENGTH = 1000


def validate_text(text: str) -> str:
    """Return text unchanged, or raise if it cannot be scored."""
    if not MIN_TEXT_LENGTH <= len(text) <= MAX_TEXT_LENGTH:
        raise ValueError(
            f"entry text must be {MIN_TEXT_LENGTH}-{MAX_TEXT_LENGTH} "
            f"characters, got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only white space")
    for needle in ("sheet", "anchors", "negative", "seed",
                   "LoRA", "lip-sync", "upscale", "export"):
        if needle not in text:
            raise ValueError(f"missing {needle}")
    return text


def main() -> None:
    validate_text(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    print(TEXT)
    print(len(TEXT))


if __name__ == "__main__":
    main()
