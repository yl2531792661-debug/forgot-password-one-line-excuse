"""Forgot Your Password Again: The One-Line Excuse.

Angles drafted:
1. It's the dog's birthday plus my old flat number, and apparently I have forgotten both the dog and the flat.
2. I changed it after a birthday, then forgot whose — mine, Mum's, or the dog's, who now guards my entire digital life.
3. Past me set a clever password and left present me no clues, only confidence.

Winner: Angle 2. The escalating list of birthdays ends on the dog guarding the entire digital life — believable and funny.
"""

import os
from pathlib import Path

ENTRY = "I changed it after a birthday, then forgot whose — mine, Mum's, or the dog's, who now guards my entire digital life."


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, "entry must be 1 to 140 characters"
    assert ENTRY.strip(), "entry must not be only white space"
    assert "dog" in ENTRY and "digital life" in ENTRY, "excuse must keep the dog guarding the digital life"
    assert "\n" not in ENTRY, "entry must be one line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()

# Final note: three birthdays, one password, and the dog now guards
# the entire digital life.
