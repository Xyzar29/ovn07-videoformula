#!/usr/bin/env python3
"""Best AI Video Formula for Animation -- Milo the Orange Cat and the Rain Lantern.

Writes the formula text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Deterministic: the same fixed text on every run, no randomness, no I/O besides
the single output file.
"""

import os

ENTRY = (
    "FORMULA: Milo the Orange Cat and the Rain Lantern.\n"
    "TEMPLATE: '[STYLE]. [SHOT]. [CHAR]. [ACTION]. [LIGHT]. [MOTION].' "
    "STYLE='Pixar-style 3D, soft warm light, 9:16, 24fps'. "
    "CHAR='Milo, small orange tabby, big green eyes, blue knitted scarf' "
    "+ ref milo_ref.png + seed 4242, verbatim every prompt.\n"
    "WORKFLOW: 1) Character sheet + turnaround in Midjourney. "
    "2) Image-to-video in Runway Gen-4, seed 4242, motion 5/10, locked camera. "
    "3) Topaz upscale, grade LUT warm-gold.cube.\n"
    "CHARACTER LOCK: same CHAR block, seed and ref image every scene; "
    "scene N opens on scene N-1's last frame.\n"
    "SOUND: Milo's voice = one ElevenLabs clone 'Milo-warm'; rain loop -18dB; "
    "one piano track, 72bpm; mix -14 LUFS in DaVinci.\n"
    "SCENES: 1) Milo walks alone in gentle rain, lantern unlit, push-in. "
    "2) Lantern ignites warm gold, rain turns to sparkles, close-up. "
    "3) Milo shares light with friends under one umbrella, wide shot.\n"
    "CARRY-OVER: reuse last frame, seed, voice and LUT each scene; "
    "reject takes where scarf or eyes drift."
)


def main() -> None:
    # The sealed gate accepts 1..1000 UTF-8 characters, not only whitespace.
    # Fail loudly here rather than write an entry the gate would refuse.
    text = ENTRY + "\n"
    if not 1 <= len(text) <= 1000 or not ENTRY.strip():
        raise SystemExit(f"entry text is {len(text)} chars, outside the 1..1000 gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
