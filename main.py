#!/usr/bin/env python3
"""Entry for make.fun competition u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2."""
import os
from pathlib import Path

TEXT = "Inspired-by Santal 33 (not affiliated), 20g concentrate: Iso E Super 6.0g, Javanol 2.4g, Sandalore 2.0g, Ambroxan 1.6g, cardamom CO2 0.5g, violet leaf absolute 0.3g, iris butter 0.8g, papyrus oil 0.4g, leather accord 0.6g, cedarwood Virginia 1.8g, DPG 3.6g. Warm the DPG to 40C, dissolve the solids, add the oils, rest 48 hours. Dilute to 18% in perfumer's alcohol (3.6g concentrate + 16.4g ethanol) for an EDP. Macerate sealed in the dark for 4 weeks, shaking gently weekly; chill 24 hours and filter. Patch-test the diluted spray on your inner elbow and stop if it irritates. Keep away from flame and eyes, and check current IFRA limits for your materials."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
