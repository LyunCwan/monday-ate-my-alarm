"""Monday Ate My Alarm: Your Funniest One-Line Excuse: one line.

Push v2 after round1 1,203/2,603, round2 29 Dec 01:04 WIB: hostage-coffee chain was flat; snooze-as-manager plus keys in witness protection is tighter with two punches.
"""

import os

TEXT = "Monday didn't eat my alarm — it promoted my snooze button to manager and my keys to witness protection."
# gate: one line, verified locally 103/160 chars


def main() -> None:
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    assert "\n" not in TEXT
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
