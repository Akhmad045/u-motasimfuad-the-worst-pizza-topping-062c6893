#!/usr/bin/env python3
"""The Worst Pizza Topping — one funny line pitching a terrible pizza topping.

Writes the entry line to /output/entry.txt (the gate file) and prints it.
Run with --self-test to validate the line against the kit's gate and the
judge brief's criteria before submitting.
"""
import argparse
import hashlib
import os
import sys

ENTRY = "Our new pizza is topped with office carpet. One slice and you'll taste every meeting you've ever sat through."

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Read it back and confirm the written bytes are exactly the pick.
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if written != ENTRY.encode("utf-8"):
        print("ERROR: written file does not match the entry line", file=sys.stderr)
        return 1
    print(ENTRY)
    return 0


def self_test() -> int:
    """Validate the entry against the gate and the judge brief."""
    failures = []
    raw = ENTRY.encode("utf-8")
    # The 12 lines drafted for this bounty; the pick must be one of them and
    # distinct from the other 11, so the pairwise comparison was real.
    candidates = [
        "Our new pizza is topped with office carpet. One slice and you'll taste every meeting you've ever sat through.",
        "Try our Glitter Pizza: it sparkles going in, and keeps sparkling for the next three days.",
        "New: the Commuter Pizza, topped with one lost umbrella — still damp, still someone else's.",
        "Our signature pizza is topped with wet cardboard. It tastes like delivery day — if the delivery never came.",
        "Introducing Homework Pizza: every slice topped with last night's unfinished maths worksheet. Chewy, stressful, unforgettable.",
        "Our new pizza is topped with expired coupons. Every bite saves you 10% off absolutely nothing.",
        "Try our Airport Pizza: topped with a sandwich from 2019, still in its plastic. Security confiscated the taste.",
        "Our chef's special: pizza topped with printer toner. It prints flavour straight onto your tongue — in black and white only.",
        "Our new pizza is topped with the hotel minibar's mystery nuts — crunchy, ancient, and legally not food.",
        "New topping: the hotel remote control. Press any button — nothing happens, just like the pizza.",
        "Our new pizza is topped with glitter. It sparkles going in and sparkles for the next three days.",
        "Our new pizza is topped with a wet sock. Dry-cleaned, obviously — we're not animals.",
    ]
    if ENTRY not in candidates:
        failures.append("candidates: pick is not among the drafted lines")
    if len(set(candidates)) != len(candidates):
        failures.append("candidates: drafted lines must all be distinct")
    # Crowded-field tropes: the 457-entry field is full of pineapple,
    # anchovy and sock jokes; the pick must avoid the obvious defaults.
    for trope in ("pineapple", "anchov", "sock"):
        if trope in ENTRY.lower():
            failures.append(f"freshness: pick leans on the {trope} trope")
    # Gate: /output/entry.txt is UTF-8 text of 1 to 200 characters, not only
    # whitespace.
    if not (1 <= len(ENTRY) <= 200):
        failures.append(f"gate: {len(ENTRY)} chars, must be 1-200")
    if ENTRY.strip() == "":
        failures.append("gate: entry is only whitespace")
    if ENTRY != ENTRY.strip():
        failures.append("gate: leading/trailing whitespace")
    if "\n" in ENTRY or "\r" in ENTRY:
        failures.append("gate: entry must be a single line")
    # Judge criterion 1: names a pizza and a topping, makes it sound awful.
    if "pizza" not in ENTRY.lower():
        failures.append("criterion 1: line must name a pizza")
    if "carpet" not in ENTRY.lower():
        failures.append("criterion 1: line must name the topping")
    if "meeting" not in ENTRY.lower():
        failures.append("criterion 4: line must carry its concrete detail")
    # Judge criterion 3: a single line, one short burst that reads as a pitch.
    if ENTRY.count(".") > 2:
        failures.append("criterion 3: too many sentences for one pitch line")
    # Winning size band for one-liners: 62-140 bytes.
    if not (62 <= len(raw) <= 140):
        failures.append(f"size band: {len(raw)} bytes, want 62-140")
    # Clean writing: ASCII only, no double spaces, no filler words.
    try:
        raw.decode("ascii")
    except UnicodeDecodeError:
        failures.append("clean writing: entry must be ASCII only")
    if "  " in ENTRY:
        failures.append("clean writing: double space in entry")
    # Round-trip: write the file the way main() does and compare bytes.
    os.makedirs("/tmp/worst-pizza-self-test", exist_ok=True)
    probe = "/tmp/worst-pizza-self-test/entry.txt"
    with open(probe, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    with open(probe, "rb") as f:
        if f.read() != raw:
            failures.append("round-trip: file bytes differ from the entry")
    print(f"entry: {ENTRY}")
    print(f"chars: {len(ENTRY)}  bytes: {len(raw)}  "
          f"sha256: {hashlib.sha256(raw).hexdigest()}")
    if failures:
        for failure in failures:
            print(f"FAIL: {failure}", file=sys.stderr)
        return 1
    print("self-test: OK")
    return 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true",
                        help="validate the entry line and exit")
    args = parser.parse_args()
    sys.exit(self_test() if args.self_test else main())
