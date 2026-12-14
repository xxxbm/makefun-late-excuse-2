"""One-line excuse for being late. Writes /output/entry.txt."""
from pathlib import Path

LINE = (
    "Running 10 minutes late: my alarm did its job, my snooze button "
    "did overtime, and now I'm negotiating with traffic."
)


def main() -> None:
    assert len(LINE) <= 200, len(LINE)
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(LINE + "\n", encoding="utf-8")
            break
        except OSError:
            continue
    print(LINE)


if __name__ == "__main__":
    main()
