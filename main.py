"""Where the GPS Finally Gives Up.

Writes the one line a navigation device says out loud at the moment it
finally stops trying to place you: the GPS quits its job, hands the wheel
back to the driver, and stays behind as a spectator.

Standard library only. The grader runs this in a sandbox with no network
and reads /output/entry.txt (MAKEFUN_OUTPUT_DIR when set).
"""

import os

# The line, in the device's own flat, passive-aggressive voice.
ENTRY = "Fine. You drive. I will just sit here and watch you get lost."


def main() -> None:
    # Gate check, same as the sealed scorer: 1-200 chars, not only whitespace.
    text = ENTRY.strip()
    if not 1 <= len(ENTRY) <= 200 or not text:
        raise SystemExit("entry fails the 1-200 character gate")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(f"wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
