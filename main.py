#!/usr/bin/env python3
"""One Packet, One Genius Upgrade.

Writes one sentence, at most 180 characters, naming the single
best upgrade for a packet of instant noodles, to
/output/entry.txt.
"""
import os

TEXT = (
    "Whisk a spoon of peanut butter, chili crisp, and black "
    "vinegar into the hot noodle water before the packet, and "
    "the broth turns silky, fiery, and restaurant-deep."
)
CAP = 180

assert "\n" not in TEXT
assert TEXT.strip() == TEXT


def main():
    # Revision: exactly one sentence, exactly one upgrade.
    assert TEXT.count(".") == 1, "must stay a single sentence"
    assert "noodle" in TEXT, "upgrade must name the noodles"
    assert 1 <= len(TEXT) <= CAP, f"{len(TEXT)} chars over cap {CAP}"
    print(f"one-packet-upgrade: {len(TEXT)}/{CAP} chars")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
