# SPDX-License-Identifier: MIT
"""Wi-Fi Password Punchline: one-line joke about a Wi-Fi password.

Writes the entry to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os


JOKE = "My Wi-Fi password is 'incorrect', so every time I mistype it the router reassures me the password is incorrect."


def main() -> None:
    # Gate check, mirroring the competition gate: 1-140 chars, one line.
    assert 1 <= len(JOKE) <= 140, f"joke is {len(JOKE)} chars, must be 1-140"
    assert "\n" not in JOKE, "joke must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
