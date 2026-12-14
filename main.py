"""Entry: a reusable AI-video formula that locks a character's look."""

FORMULA = """LOCK THE CHARACTER, LOCK THE LOOK
1. SHEET FIRST: front, three-quarter, profile, back, three expressions, plain grey. Every shot starts from it as reference. No sheet, no scene.
2. IDENTITY BLOCK, verbatim in every prompt: "[NAME], [age/build], [hair color, length, signature shape], [eyes], [signature outfit item + exact color], [one permanent mark], flat 2D animation, clean line art, same face every frame." A checksum, not a description; paraphrasing starts drift.
3. ONE CHANGE PER SHOT: action and background only. Camera/lighting fixed list (medium/close-up/wide, eye-level, soft daylight).
4. VOICE LOCK: clone one 10-second reference take for all lines. Never re-cast per scene.
5. FINISH ONCE: music bed -18 LUFS under dialogue, same resolution/frame rate, one grade at the end.
6. 3-SECOND TEST: freeze a frame; if shot one's viewer cannot name the character in three seconds, regenerate, block first.
"""


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(FORMULA)


if __name__ == "__main__":
    main()
