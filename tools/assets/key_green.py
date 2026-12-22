#!/usr/bin/env python3
"""Chroma-key a #00FF00 green (or --key magenta) background to a clean RGBA PNG.

Requires Pillow and numpy (install inside a venv or run on Linux cloud):
    pip install pillow numpy

Steps:
  1. Convert RGB to HSV and mark background key pixels.
  2. Dilate the background mask by 2 px to eat anti-aliased fringe halos.
  3. Drop any alpha value below 64 to 0 (prevents dirty semi-transparent specks).
  4. Despill green (or magenta) tint along remaining edge pixels.
  5. Save RGBA PNG.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

try:
    import numpy as np
    from PIL import Image
except ImportError as exc:  # pragma: no cover
    print(
        f"Missing dependency ({exc}). Install in a venv: pip install pillow numpy",
        file=sys.stderr,
    )
    raise SystemExit(2)


def _rgb_to_hsv(rgb: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Vectorized RGB [0..1] -> HSV (H in degrees [0..360), S, V in [0..1])."""
    r, g, b = rgb[:, :, 0], rgb[:, :, 1], rgb[:, :, 2]
    cmax = np.maximum(np.maximum(r, g), b)
    cmin = np.minimum(np.minimum(r, g), b)
    delta = cmax - cmin

    h = np.zeros_like(cmax)
    nz = delta > 1e-6

    mask_r = nz & (cmax == r)
    mask_g = nz & (cmax == g)
    mask_b = nz & (cmax == b)
    h[mask_r] = (60.0 * ((g[mask_r] - b[mask_r]) / delta[mask_r]) + 360.0) % 360.0
    h[mask_g] = (60.0 * ((b[mask_g] - r[mask_g]) / delta[mask_g]) + 120.0) % 360.0
    h[mask_b] = (60.0 * ((r[mask_b] - g[mask_b]) / delta[mask_b]) + 240.0) % 360.0

    s = np.where(cmax > 1e-6, delta / np.maximum(cmax, 1e-6), 0.0)
    v = cmax
    return h, s, v


def _dilate_mask(mask: np.ndarray, radius: int = 2) -> np.ndarray:
    """Fast pure-numpy binary dilation with a square structuring element."""
    out = mask.copy()
    for _ in range(radius):
        padded = np.pad(out, 1, mode="constant", constant_values=False)
        out = (
            padded[:-2, :-2]
            | padded[:-2, 1:-1]
            | padded[:-2, 2:]
            | padded[1:-1, :-2]
            | padded[1:-1, 1:-1]
            | padded[1:-1, 2:]
            | padded[2:, :-2]
            | padded[2:, 1:-1]
            | padded[2:, 2:]
        )
    return out


def key_image(src: Path, dst: Path, key_color: str = "green", dilate_px: int = 2) -> None:
    with Image.open(src) as img:
        rgba = np.array(img.convert("RGBA"), dtype=np.float32)

    rgb = rgba[:, :, :3] / 255.0
    orig_alpha = rgba[:, :, 3]
    h, s, v = _rgb_to_hsv(rgb)

    if key_color == "green":
        # Hue around 120 deg (#00FF00)
        hue_dist = np.minimum(np.abs(h - 120.0), 360.0 - np.abs(h - 120.0))
        hard_bg = (hue_dist <= 38.0) & (s >= 0.35) & (v >= 0.25)
        soft_edge = (hue_dist <= 48.0) & (s >= 0.22) & (v >= 0.18)
    elif key_color == "magenta":
        # Hue around 300 deg (#FF00FF)
        hue_dist = np.minimum(np.abs(h - 300.0), 360.0 - np.abs(h - 300.0))
        hard_bg = (hue_dist <= 36.0) & (s >= 0.35) & (v >= 0.25)
        soft_edge = (hue_dist <= 46.0) & (s >= 0.22) & (v >= 0.18)
    else:
        raise ValueError(f"Unsupported key color: {key_color}")

    # Dilate mask by 2 px so green/magenta fringe around silhouettes is removed cleanly.
    bg_mask = _dilate_mask(hard_bg, radius=dilate_px)

    alpha = orig_alpha.copy()
    # Soft feather strictly inside soft_edge outside hard core before hard cutoff
    alpha = np.where(soft_edge & ~bg_mask, alpha * 0.45, alpha)
    alpha = np.where(bg_mask, 0.0, alpha)
    # Drop any alpha below 64 completely.
    alpha = np.where(alpha < 64.0, 0.0, alpha)

    # Despill edges: clamp dominant key channel against the average of the other two channels.
    out_rgb = rgba[:, :, :3].copy()
    r, g, b = out_rgb[:, :, 0], out_rgb[:, :, 1], out_rgb[:, :, 2]
    edge_zone = _dilate_mask(bg_mask, radius=3) & (alpha > 0)
    if key_color == "green":
        avg_rb = 0.5 * (r + b)
        spilled = np.minimum(g, avg_rb)
        out_rgb[:, :, 1] = np.where(edge_zone | (g > avg_rb * 1.15), spilled, g)
    else:
        avg_g = g
        # Suppress excess magenta (both R and B above G in the edge zone)
        out_rgb[:, :, 0] = np.where(edge_zone & (r > avg_g), avg_g + 0.35 * (r - avg_g), r)
        out_rgb[:, :, 2] = np.where(edge_zone & (b > avg_g), avg_g + 0.35 * (b - avg_g), b)

    out = np.dstack([out_rgb, alpha]).clip(0, 255).astype(np.uint8)
    dst.parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(out, mode="RGBA").save(dst, format="PNG")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="HSV chroma-key #00FF00 green (or --key magenta) into a despilled RGBA PNG."
    )
    parser.add_argument("input", help="Source PNG/JPG path.")
    parser.add_argument("output", help="Destination RGBA PNG path.")
    parser.add_argument(
        "--key",
        choices=("green", "magenta"),
        default="green",
        help="Background chroma key color (default: green = #00FF00).",
    )
    parser.add_argument(
        "--dilate",
        type=int,
        default=2,
        help="Mask dilation radius in pixels (default: 2).",
    )
    args = parser.parse_args()

    src = Path(args.input)
    if not src.exists():
        raise SystemExit(f"Input file not found: {src}")
    dst = Path(args.output)
    key_image(src, dst, key_color=args.key, dilate_px=args.dilate)
    print(f"wrote {dst} (key={args.key}, dilate={args.dilate}px)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

