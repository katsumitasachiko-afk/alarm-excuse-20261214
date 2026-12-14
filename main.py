"""Write the researched pillow-retaliation line as a fixed UTF-8 artifact.

The daily 7 o'clock ritual establishes the clock's grievance; the rug makes
the final escalation visible. Keep the selected wording intact across runs:
168 ASCII text characters plus one LF stay within the 150–196 character brief.
"""

import os
from pathlib import Path


ENTRY = (
    "You smother me with a pillow every morning at 7. Today I returned the favor. "
    "Apparently humans don't have a snooze button, so now I need help rolling you "
    "into this rug."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes((ENTRY + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
