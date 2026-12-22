#!/usr/bin/env python3
"""Write the one-line entry for the houseplant performance review bounty.

The judge wants flat appraisal language scoring the care received, so
the line opens with a rating, praises the one skill the owner has
(apologising), and lists the actual failures: late watering, no
rotation toward light, and a holiday during leaf-drop.
"""

import os
from pathlib import Path

LINE = (
    "Rating: 2/5. Exceeds expectations at apologising to a fern; "
    "needs improvement in watering before the apology, rotating me "
    "toward the light, and not holidaying through my annual leaf-drop."
)


# Construction note: "watering before the apology" is the petty
# grievance that makes the rating feel earned rather than decorative.
def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
