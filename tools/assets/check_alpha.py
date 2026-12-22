#!/usr/bin/env python3
"""Validate RGBA PNG cutouts for real transparency and reject fake checkerboards.

Requires Pillow and numpy (install inside a venv or run on Linux cloud):
    pip install pillow numpy

Checks per PNG:
  1. Has real alpha channel (RGBA / LA / palette with transparency -> checked as RGBA).
  2. All 4 corners are transparent (alpha <= 16).
  3. At least 5% of all pixels are fully transparent (alpha == 0).
  4. No baked-in transparency checkerboard (alternating light-gray/white tiles of 8-32 px).
  5. Warns if file size exceeds 2 MB (shared library rule: put >2 MB files on Google Drive).
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import List, Tuple

try:
    import numpy as np
    from PIL import Image
except ImportError as exc:  # pragma: no cover
    print(
        f"Missing dependency ({exc}). Install in a venv: pip install pillow numpy",
        file=sys.stderr,
    )
    raise SystemExit(2)


def _has_real_alpha(img: Image.Image) -> bool:
    if img.mode in ("RGBA", "LA", "PA"):
        return True
    if img.mode == "P" and "transparency" in img.info:
        return True
    return False


def _detect_checkerboard(rgb: np.ndarray, alpha: np.ndarray) -> Tuple[bool, str]:
    """Detect alternating light-gray/white square tiles (8-32 px) in opaque background regions."""
    h, w, _ = rgb.shape
    if h < 32 or w < 32:
        return False, ""

    # Inspect up to four 128x128 corner patches where fake checkerboards normally show.
    patch_size = min(128, h, w)
    coords = [
        (0, 0),
        (0, w - patch_size),
        (h - patch_size, 0),
        (h - patch_size, w - patch_size),
    ]

    for y0, x0 in coords:
        p_rgb = rgb[y0 : y0 + patch_size, x0 : x0 + patch_size].astype(np.float32)
        p_a = alpha[y0 : y0 + patch_size, x0 : x0 + patch_size]
        # Skip patches that are already mostly transparent.
        if (p_a > 200).mean() < 0.7:
            continue

        # Light neutral colors only (low saturation, bright luminance).
        mx = p_rgb.max(axis=2)
        mn = p_rgb.min(axis=2)
        sat = mx - mn
        lum = p_rgb.mean(axis=2)
        neutral_frac = ((sat < 22.0) & (lum > 160.0)).mean()
        if neutral_frac < 0.85:
            continue

        # Binarize luminance into light vs slightly darker neutral tones.
        med = float(np.median(lum))
        spread = float(np.percentile(lum, 90) - np.percentile(lum, 10))
        if spread < 18.0 or spread > 110.0:
            continue
        b = (lum > med).astype(np.int8)

        # Look for periodic sign flips in both X and Y matching tile sizes 8..32 px.
        best_score = 0.0
        best_tile = 0
        for tile in (8, 10, 12, 16, 20, 24, 32):
            if tile * 2 >= patch_size:
                continue
            dx = (b[:, tile:] != b[:, :-tile]).mean()
            dy = (b[tile:, :] != b[:-tile, :]).mean()
            same_x2 = (b[:, 2 * tile :] == b[:, :-2 * tile]).mean()
            same_y2 = (b[2 * tile :, :] == b[:-2 * tile, :]).mean()
            score = (dx + dy + same_x2 + same_y2) / 4.0
            if score > best_score:
                best_score = score
                best_tile = tile
        if best_score >= 0.82:
            return True, f"checkerboard pattern (~{best_tile}px tiles, score={best_score:.2f})"
    return False, ""


def check_png(path: Path) -> Tuple[bool, List[str]]:
    issues: List[str] = []
    warnings: List[str] = []

    if path.stat().st_size > 2 * 1024 * 1024:
        warnings.append(
            f"WARN size={path.stat().st_size / (1024 * 1024):.2f} MB (>2 MB; move to Google Drive & link in INDEX.md)"
        )

    with Image.open(path) as img:
        if not _has_real_alpha(img):
            issues.append(f"no real alpha channel (mode={img.mode})")
        rgba = img.convert("RGBA")
        arr = np.array(rgba)

    rgb = arr[:, :, :3]
    alpha = arr[:, :, 3]
    h, w = alpha.shape

    # Corner transparency check (1x1 exact corner, <=16 tolerance for slight feather)
    corners = {
        "TL": int(alpha[0, 0]),
        "TR": int(alpha[0, w - 1]),
        "BL": int(alpha[h - 1, 0]),
        "BR": int(alpha[h - 1, w - 1]),
    }
    opaque_corners = [f"{k}={v}" for k, v in corners.items() if v > 16]
    if opaque_corners:
        issues.append(f"corners not transparent ({', '.join(opaque_corners)})")

    fully_trans_pct = float((alpha == 0).mean() * 100.0)
    if fully_trans_pct < 5.0:
        issues.append(f"only {fully_trans_pct:.1f}% fully transparent pixels (need >=5.0%)")

    has_cb, cb_msg = _detect_checkerboard(rgb, alpha)
    if has_cb:
        issues.append(cb_msg)

    ok = len(issues) == 0
    msgs = issues + warnings
    return ok, msgs


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Check RGBA cutout PNGs for real alpha, transparent corners, >=5% transparency, and no fake checkerboard."
    )
    parser.add_argument("paths", nargs="+", help="PNG files or directories to scan.")
    args = parser.parse_args()

    files: List[Path] = []
    for raw in args.paths:
        p = Path(raw)
        if p.is_dir():
            files.extend(sorted(p.rglob("*.png")))
        elif p.suffix.lower() == ".png" and p.exists():
            files.append(p)
        else:
            print(f"SKIP {raw} (not an existing PNG/dir)", file=sys.stderr)

    if not files:
        print("No PNG files found to check.", file=sys.stderr)
        return 1

    failed = 0
    for f in files:
        ok, msgs = check_png(f)
        status = "PASS" if ok else "FAIL"
        suffix = f" — {'; '.join(msgs)}" if msgs else ""
        print(f"{status} {f}{suffix}")
        if not ok:
            failed += 1
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())

