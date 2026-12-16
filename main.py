import os
from pathlib import Path

LINE = "3 a.m., production is down. Priya found the one bad config at 3:04 and is reverting it now. Please sleep — next update at 3:30."


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
