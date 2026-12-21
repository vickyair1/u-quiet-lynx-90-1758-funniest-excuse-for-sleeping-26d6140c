"""Write one short line: an excuse for sleeping through an alarm."""

import os

LINE = "Heard the alarm, thought 'good, the neighbor's up,' rolled over. I live alone."


def main():
    target_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(target_dir, exist_ok=True)
    with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
