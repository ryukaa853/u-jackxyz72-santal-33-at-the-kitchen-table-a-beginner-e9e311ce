#!/usr/bin/env python3
"""Write the Santal 33-inspired beginner perfume recipe to the output directory."""

import os
from pathlib import Path

RECIPE = """SANTAL 33-INSPIRED KITCHEN PERFUME (100g batch)
Weigh on a 0.1g scale into a glass beaker: perfumer's alcohol (96% ethanol) 79g; sandalwood oil/accord 10g; cedarwood oil 3g; leather accord 2g; ambrox accord 2g; iris accord 1.5g; papyrus accord 1.5g; violet accord 0.5g; cardamom oil 0.5g. Total: 100g.
1. Wearing gloves, stir the sandalwood, cedar, leather, ambrox, iris and papyrus into the alcohol for 1 minute. Add violet and cardamom last so the bright notes stay clear.
2. Pour into a dark glass spray bottle, cap tightly, shake 10 seconds.
3. Macerate 4 weeks in a cool, dark cupboard, shaking daily for the first week. Test on a paper strip weekly; if cloudy, chill overnight and strain through a coffee filter.
Safety: ethanol is flammable: keep from flames, eyes and children. Patch-test first: spray a little on your inner elbow, wait 24-48 hours, and do not use it if it itches or reddens. Never apply to broken or irritated skin; follow each supplier's maximum skin-use limit.
"""


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
