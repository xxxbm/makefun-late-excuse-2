"""Late-excuse entry: the snooze button did overtime.

The brief asks for one short excuse a real person could send to a
boss, teacher, friend or partner while running behind. This program
assembles that single line from its three beats -- the alarm, the
snooze button, and the traffic negotiation -- checks it stays one
line, and writes it where the harness reads it.
"""
from pathlib import Path

OPENING = "Running 10 minutes late:"
ALARM_BEAT = "my alarm did its job,"
SNOOZE_BEAT = "my snooze button did overtime,"
CLOSING = "and now I'm negotiating with traffic like it owes me a favor."

EXCUSE = " ".join([OPENING, ALARM_BEAT, SNOOZE_BEAT, CLOSING])


def validate(text: str) -> None:
    if "\n" in text:
        raise ValueError("excuse must stay on one line")
    if len(text) > 200:
        raise ValueError("excuse is too long to send")
    if "late" not in text:
        raise ValueError("excuse forgot to admit being late")


def emit(text: str) -> Path:
    destinations = [Path("/output/entry.txt"), Path("output/entry.txt")]
    for destination in destinations:
        try:
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_text(text + "\n", encoding="utf-8")
            return destination
        except OSError:
            continue
    raise OSError("no writable output destination")


if __name__ == "__main__":
    validate(EXCUSE)
    emit(EXCUSE)
    print(EXCUSE)
