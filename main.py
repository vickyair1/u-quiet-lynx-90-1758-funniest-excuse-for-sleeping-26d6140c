"""Write one short line: an excuse for sleeping through an alarm."""

from pathlib import Path

LINE = "Heard the alarm, thought 'good, the neighbor's up,' rolled over. I live alone."


def main():
    target_dir = Path("/output") if Path("/output").is_dir() else Path("output")
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
