#!/usr/bin/env python3
"""Shared web check for the scroll-story pages (fixed pass/fail gates only).

Gates:
  1. weight: the page plus every local file it loads is under 1.5 MB (first load) and 4 MB (total);
  2. links: every local file the page loads exists, and nothing loads from another site;
  3. layout motion: no transition, animation or keyframe changes a layout property;
  4. hidden content: nothing starts hidden (opacity 0, visibility hidden) outside a
     `prefers-reduced-motion: no-preference` block, so reduced motion and no-JS show everything.
Overflow is checked in a browser at 375, 768 and 1440 px (see the stage's check.md); smoothness by eye.

Usage: python3 scroll-story/_tools/check_page.py [page.html] [--out stage/output/check.md]
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FIRST_LOAD = 1_500_000
TOTAL = 4_000_000
LAYOUT_PROPS = r"(?:width|height|top|left|right|bottom|margin[\w-]*|padding[\w-]*|inset|font-size|grid[\w-]*|flex[\w-]*)"
LOAD_ATTR = re.compile(r'<(?:img|script|link|source|video|audio)\b[^>]*?\b(?:src|href)="([^"]+)"', re.I)
CSS_URL = re.compile(r'url\(\s*["\']?([^"\')]+)')


def strip_motion_ok_blocks(css: str) -> str:
    """Drop `@media (prefers-reduced-motion: no-preference) { ... }` blocks (brace-balanced)."""
    out, i = [], 0
    pattern = re.compile(r"@media[^{]*prefers-reduced-motion:\s*no-preference[^{]*\{")
    while (m := pattern.search(css, i)):
        out.append(css[i:m.start()])
        depth, j = 1, m.end()
        while j < len(css) and depth:
            depth += {"{": 1, "}": -1}.get(css[j], 0)
            j += 1
        i = j
    out.append(css[i:])
    return "".join(out)


def keyframe_blocks(css: str) -> list[str]:
    """The body of every @keyframes block (brace-balanced), so later rules are not read as frames."""
    blocks = []
    for m in re.finditer(r"@keyframes[^{]*\{", css):
        depth, j = 1, m.end()
        while j < len(css) and depth:
            depth += {"{": 1, "}": -1}.get(css[j], 0)
            j += 1
        blocks.append(css[m.end():j - 1])
    return blocks


def check(page: Path) -> tuple[list[tuple[str, bool, str]], int]:
    # A canonical link names the page itself; it loads nothing.
    html = re.sub(r'<link[^>]+rel="canonical"[^>]*>', "", page.read_text())
    css = "\n".join(re.findall(r"<style[^>]*>(.*?)</style>", html, re.S))
    refs = set(LOAD_ATTR.findall(html)) | set(CSS_URL.findall(css))
    for linked in re.findall(r'<link[^>]+rel="stylesheet"[^>]+href="([^"]+)"', html):
        refs.add(linked)

    external = sorted(r for r in refs if re.match(r"(?:https?:)?//", r))
    local = sorted(r for r in refs if not re.match(r"(?:https?:|//|data:|#)", r))
    missing = [r for r in local if not (page.parent / r).is_file()]
    found = [page.parent / r for r in local if (page.parent / r).is_file()]
    # Icons and the share image are not part of the page view.
    first = page.stat().st_size + sum(f.stat().st_size for f in found if "favicon" not in f.name and "touch-icon" not in f.name)
    total = page.stat().st_size + sum(f.stat().st_size for f in found)

    motion_css = css
    for js in re.findall(r"<script[^>]*>(.*?)</script>", html, re.S):
        motion_css += "\n" + js
    layout_motion = sorted(set(
        re.findall(rf"transition(?:-property)?\s*:\s*[^;]*\b({LAYOUT_PROPS})\b", motion_css)
        + [prop for block in keyframe_blocks(css) for prop in re.findall(rf"[{{;\s]({LAYOUT_PROPS})\s*:", block)]
    ))

    plain = strip_motion_ok_blocks(css)
    hidden = re.findall(r"([^{}]+)\{[^}]*(?:opacity\s*:\s*0(?:\.0*)?\s*[;}]|visibility\s*:\s*hidden)", plain)
    hidden += re.findall(r'style="[^"]*(?:opacity\s*:\s*0\b|visibility\s*:\s*hidden)', html)

    gates = [
        ("weight", first <= FIRST_LOAD and total <= TOTAL, f"first load {first:,} B (limit {FIRST_LOAD:,}); total {total:,} B (limit {TOTAL:,})"),
        ("links", not missing and not external, "all local files present, none from other sites" if not missing and not external else f"missing {missing}; external {external}"),
        ("layout motion", not layout_motion, "none" if not layout_motion else f"animates {layout_motion}"),
        ("hidden content", not hidden, "nothing starts hidden" if not hidden else f"starts hidden: {[h.strip()[:60] for h in hidden]}"),
    ]
    return gates, first


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("page", nargs="?", default=str(ROOT / "index.html"))
    parser.add_argument("--out", help="write a check.md here")
    parser.add_argument("--extra", default="", help="extra lines for check.md (e.g. browser overflow results)")
    args = parser.parse_args()
    gates, _ = check(Path(args.page).resolve())
    ok = all(passed for _, passed, _ in gates)
    lines = [f"Status: {'pass' if ok else 'fail'}", "", f"Page: {Path(args.page).name}", "", "| Gate | Result | Detail |", "| --- | --- | --- |"]
    lines += [f"| {name} | {'pass' if passed else 'FAIL'} | {detail} |" for name, passed, detail in gates]
    if args.extra:
        lines += ["", args.extra]
    report = "\n".join(lines) + "\n"
    if args.out:
        Path(args.out).parent.mkdir(parents=True, exist_ok=True)
        Path(args.out).write_text(report)
    print(report)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
