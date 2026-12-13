#!/usr/bin/env python3
"""Stage 02 check: every layer is valid SVG, self-contained, Night Roast colours only, under budget.

Writes stages/02_ui-layers/output/check.md starting "Status: pass" or "Status: fail".
Usage: python3 scroll-story/_tools/check_layers.py
"""
from __future__ import annotations

import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

STAGE = Path(__file__).resolve().parents[1] / "stages" / "02_ui-layers" / "output"
LAYERS = Path(__file__).resolve().parents[2] / "assets" / "story"
PER_LAYER_BYTES = 16 * 1024
TOTAL_BYTES = 64 * 1024  # a small slice of the plan's 1.5 MB first-load budget
TOKENS = {"#140f0c", "#16110e", "#221a16", "#2a211b", "#3a2e25", "#f0e4d2", "#aa9b8a",
          "#8a7c6d", "#e8a33d", "#7fcb7a", "#d2685a", "#8b5a2b", "none"}
COLOUR_ATTR = re.compile(r'(?:fill|stroke|stop-color|color)="([^"]+)"')


def problems_for(path: Path) -> list[str]:
    text = path.read_text()
    found = []
    try:
        root = ET.fromstring(text)
    except ET.ParseError as error:
        return [f"not valid XML ({error})"]
    if not root.get("viewBox"):
        found.append("no viewBox")
    if not root.get("aria-label"):
        found.append("no aria-label")
    if re.search(r"<script|<image|href=|url\(|<foreignObject|Gradient", text):
        found.append("script, image, link or gradient inside")
    for colour in COLOUR_ATTR.findall(text):
        if colour.lower() not in TOKENS:
            found.append(f"colour {colour} is not a Night Roast token")
    if path.stat().st_size > PER_LAYER_BYTES:
        found.append(f"{path.stat().st_size} bytes, over {PER_LAYER_BYTES}")
    return found


def main() -> int:
    files = sorted(LAYERS.glob("*.svg"))
    rows, failed = [], not files
    total = sum(f.stat().st_size for f in files)
    for f in files:
        issues = problems_for(f)
        failed |= bool(issues)
        rows.append(f"| {f.name} | {f.stat().st_size:,} | {'ok' if not issues else '; '.join(issues)} |")
    if total > TOTAL_BYTES:
        failed = True
    status = "fail" if failed else "pass"
    report = "\n".join([
        f"Status: {status}",
        "",
        f"Layers: {len(files)}, total {total:,} bytes (budget {TOTAL_BYTES:,}; each under {PER_LAYER_BYTES:,}).",
        "",
        "| Layer | Bytes | Result |",
        "| --- | ---: | --- |",
        *rows,
        "",
    ])
    (STAGE / "check.md").write_text(report)
    print(report)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
