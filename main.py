"""Write the laptop's one-percent battery excuse."""

from pathlib import Path

ENTRY_TEXT = 'I kept 47 tabs open for you. All of them were "how to save battery." You\'re welcome. I\'m done.'


def main():
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
