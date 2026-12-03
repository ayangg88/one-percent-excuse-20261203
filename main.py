"""Write the laptop's one-percent battery excuse.

This line won the gate through meta-irony: the laptop itself kept the tabs
open while researching how to save battery. Speaking in the laptop's own
voice makes the excuse personal, and the research-tabs premise gives it a
fresh angle compared with generic battery jokes.
"""

from pathlib import Path

ENTRY_PARTS = (
    "I kept 47 tabs open for you.",
    'All of them were "how to save battery."',
    "You're welcome.",
    "I'm done.",
)
ENTRY_TEXT = " ".join(ENTRY_PARTS)


def main():
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
