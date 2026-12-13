#!/usr/bin/env python3
"""Stage 02: draw the app UI layers for the scroll story as small SVGs.

Redrawn from the Crema Clip editor's own shapes and Night Roast tokens (timeline track,
waveform, trim handle, 9:16 frame), not screen captures: captures would carry private stream
footage, and vectors stay sharp and tiny. Deterministic, so a rerun gives the same files.

Usage: python3 scroll-story/_tools/make_layers.py
"""
from __future__ import annotations

import math
import random
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "stages" / "02_ui-layers" / "output" / "layers"

# Night Roast tokens (crema-clip docs/DESIGN.md). check_layers.py allows only these.
BG, BG2, PANEL, FILL, LINE = "#140F0C", "#16110E", "#221A16", "#2A211B", "#3A2E25"
CREAM, MUTED, FAINT = "#F0E4D2", "#AA9B8A", "#8A7C6D"
AMBER, BROWN = "#E8A33D", "#8B5A2B"

# Where the three picked moments sit on the 3-hour timeline (fraction of the width).
MOMENTS = (0.22, 0.51, 0.78)


def svg(width: int, height: int, body: str, label: str) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
        f'width="{width}" height="{height}" role="img" aria-label="{label}">\n{body}</svg>\n'
    )


def loudness(count: int, seed: int) -> list[float]:
    """Smooth, stream-like loudness 0..1 with spikes at the picked moments."""
    rng = random.Random(seed)
    values, level = [], 0.35
    for i in range(count):
        level += rng.uniform(-0.08, 0.08)
        level = min(0.62, max(0.14, level))
        x = i / (count - 1)
        spike = max(math.exp(-(((x - m) / 0.012) ** 2)) for m in MOMENTS)
        values.append(min(1.0, level + 0.55 * spike))
    return values


def timeline_stream() -> str:
    """A 3-hour stream: one bar per minute; the picked moments stand tall."""
    w, h, n = 1440, 120, 180
    step = w / n
    bars = []
    for i, v in enumerate(loudness(n, 7)):
        x = i * step
        bh = round(12 + v * (h - 28), 1)
        hot = any(abs(i / (n - 1) - m) < 0.012 for m in MOMENTS)
        bars.append(
            f'<rect x="{x + 1:.1f}" y="{h - 8 - bh:.1f}" width="{step - 2:.1f}" height="{bh}" rx="1" fill="{AMBER if hot else LINE}"/>'
        )
    return svg(w, h, f'<rect width="{w}" height="{h}" rx="8" fill="{BG2}"/>\n' + "\n".join(bars) + "\n", "Three-hour stream timeline")


def waveform() -> str:
    """The editor's timeline track: panel, centred rail, mirrored waveform bars."""
    w, h, n = 720, 40, 120
    step = w / n
    mid = h / 2
    parts = [f'<rect width="{w}" height="{h}" rx="4" fill="{PANEL}"/>', f'<rect x="0" y="{mid - 2}" width="{w}" height="4" rx="2" fill="{FILL}"/>']
    rng = random.Random(11)
    for i in range(n):
        amp = 3 + 15 * abs(math.sin(i * 0.21) * 0.6 + rng.uniform(-0.35, 0.35))
        amp = min(17.0, amp)
        parts.append(f'<rect x="{i * step + 1:.1f}" y="{mid - amp:.1f}" width="{step - 2:.1f}" height="{2 * amp:.1f}" rx="1" fill="{BROWN}"/>')
    return svg(w, h, "\n".join(parts) + "\n", "Clip waveform")


def trim_handle() -> str:
    """The editor's trim handle: 12 px bar, 1 px border, 2 px grip (globals.css .timeline-trim-bar)."""
    w, h = 12, 40
    body = (
        f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="2" fill="{FILL}" stroke="{LINE}"/>\n'
        f'<rect x="5" y="{h / 2 - 7}" width="2" height="14" rx="1" fill="{MUTED}"/>\n'
    )
    return svg(w, h, body, "Trim handle")


def clip_still() -> str:
    """Original flat art for the 9:16 clip: dusk rooftop, a player stepping off the edge."""
    w, h = 360, 640
    parts = [
        f'<rect width="{w}" height="{h}" fill="{BG}"/>',
        f'<circle cx="262" cy="170" r="54" fill="{AMBER}" opacity="0.85"/>',
        f'<rect x="0" y="300" width="70" height="340" fill="{BG2}"/>',
        f'<rect x="84" y="250" width="56" height="390" fill="{PANEL}"/>',
        f'<rect x="232" y="280" width="128" height="360" fill="{BG2}"/>',
    ]
    for x in (96, 120):
        for y in range(272, 560, 34):
            parts.append(f'<rect x="{x}" y="{y}" width="10" height="14" rx="1" fill="{AMBER}" opacity="0.5"/>')
    # The roof the player walks off, then the player mid-step.
    parts += [
        f'<rect x="140" y="380" width="92" height="260" fill="{FILL}"/>',
        f'<rect x="136" y="372" width="100" height="10" rx="2" fill="{LINE}"/>',
        f'<circle cx="244" cy="334" r="9" fill="{CREAM}"/>',
        f'<rect x="237" y="345" width="14" height="24" rx="4" fill="{CREAM}"/>',
        f'<path d="M240 368 L232 388 M249 368 L262 382" stroke="{CREAM}" stroke-width="5" stroke-linecap="round"/>',
        f'<path d="M238 350 L226 340 M250 350 L264 342" stroke="{CREAM}" stroke-width="4" stroke-linecap="round"/>',
        f'<path d="M270 330 q10 6 4 16 M278 318 q14 10 6 26" fill="none" stroke="{MUTED}" stroke-width="2" stroke-linecap="round"/>',
    ]
    return svg(w, h, "\n".join(parts) + "\n", "Clip frame: player steps off a rooftop at dusk")


def phone_frame() -> str:
    """The 9:16 frame the clip snaps into (cream outline, 16 px radius)."""
    w, h = 364, 644
    return svg(w, h, f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="16" fill="none" stroke="{CREAM}" stroke-width="2"/>\n', "Vertical 9:16 frame")


LAYERS = {
    "timeline-stream.svg": timeline_stream,
    "waveform.svg": waveform,
    "trim-handle.svg": trim_handle,
    "clip-still.svg": clip_still,
    "phone-frame.svg": phone_frame,
}


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for name, draw in LAYERS.items():
        (OUT / name).write_text(draw())
        print(f"wrote {name}")


if __name__ == "__main__":
    main()
