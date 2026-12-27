"""Monday disaster excuse: alarm eaten, keys in yesterday jeans, coffee machine hostage negotiation."""

import os

TEXT = "Monday ate my alarm, hid my keys in yesterday's jeans, and left me negotiating with the coffee machine like a hostage situation."
# gate: <=160, Monday disaster chain, hostage-coffee punch last; verified locally 128/160


def main() -> None:
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    assert "\n" not in TEXT
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
