"""Write a reusable AI video formula that locks a character's look.

The text is a fixed, deterministic string inside the competition gate
(1 to 1000 characters): numbered, checkable steps covering a
reference sheet, identity anchors, a shot template, continuity,
sound, finish and troubleshooting. It is written to
/output/entry.txt, the path the competition harness reads, creating
the directory first so the program does not depend on the current
working directory.
"""

from pathlib import Path

TEXT = (
    "1 CHARACTER LOCK: build a reference sheet (front/side/back, "
    "6 expressions, 4 poses) for original hero [NAME]: "
    "[face/hair/outfit/palette/proportions]; reuse it as the image "
    "reference every shot, same seed, LoRA/adapter if supported. "
    "2 SHOT TEMPLATE: '[REF] [NAME], [action], [location], "
    "[camera: wide/medium/close, lens, move], [lighting], "
    "[style], consistent wardrobe/props/background, negative: "
    "extra fingers, warped face, outfit change, flicker.' "
    "3 CONTINUITY: one wardrobe/prop set per story; match screen "
    "direction and eyelines; cut last-frame to first-frame. "
    "4 SOUND: fixed voice profile [age/timbre/accent/pace]; make "
    "all lines in one session, time each to its shot, lip-sync, "
    "duck music "
    "under speech, add room ambience and spot SFX. "
    "5 FINISH: denoise, deflicker, interpolate to 24fps, upscale "
    "1080x1920, export H.264 at high bitrate. "
    "FIX: face drift, stronger reference and less motion; voice "
    "drift, same seed and profile; flicker, deflicker, fewer cuts."
)


def check(text: str) -> str:
    """Fail loudly rather than emit text outside the gate."""
    if not 1 <= len(text) <= 1000 or not text.strip():
        raise ValueError("text must be 1-1000 characters")
    return text


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(check(TEXT) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
