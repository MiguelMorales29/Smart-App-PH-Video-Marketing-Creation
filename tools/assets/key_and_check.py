#!/usr/bin/env python3
"""Chroma-key a flat green (#00FF00) or magenta (#FF00FF) background to real alpha,
then check the result. Usage: key_and_check.py IN.png OUT.png [--key green|magenta]
Prints a PASS/FAIL line with alpha stats."""
import sys
import numpy as np
from PIL import Image


def hsv(arr):
    rgb = arr[..., :3].astype(np.float32) / 255.0
    mx = rgb.max(-1); mn = rgb.min(-1); d = mx - mn
    h = np.zeros_like(mx)
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    m = d > 1e-6
    rr = m & (mx == r); gg = m & (mx == g) & ~rr; bb = m & ~rr & ~gg
    h[rr] = (60 * ((g - b)[rr] / d[rr]) + 360) % 360
    h[gg] = 60 * ((b - r)[gg] / d[gg]) + 120
    h[bb] = 60 * ((r - g)[bb] / d[bb]) + 240
    s = np.where(mx > 0, d / np.maximum(mx, 1e-6), 0)
    return h, s, mx


def dilate(mask, n):
    m = mask.copy()
    for _ in range(n):
        p = np.pad(m, 1)
        m = p[1:-1, 1:-1] | p[:-2, 1:-1] | p[2:, 1:-1] | p[1:-1, :-2] | p[1:-1, 2:]
    return m


def main():
    src, out = sys.argv[1], sys.argv[2]
    key = sys.argv[4] if len(sys.argv) > 4 and sys.argv[3] == '--key' else 'green'
    im = np.array(Image.open(src).convert('RGBA'))
    h, s, v = hsv(im)
    if key == 'green':
        bg = (h > 70) & (h < 160) & (s > 0.45) & (v > 0.35)
    else:
        bg = (h > 280) & (h < 330) & (s > 0.45) & (v > 0.35)
    # prompts ask for no key colour on subjects, so every key-coloured pixel is background
    hard = dilate(bg, 1)
    alpha = np.where(hard, 0, 255).astype(np.uint8)
    # soft edge: one-pixel ring at 50%
    ring = dilate(hard, 1) & ~hard
    alpha[ring] = np.minimum(alpha[ring], 160)
    # despill: pull the key channel down to the max of the others near edges
    rgb = im[..., :3].astype(np.int16)
    near = dilate(hard, 3) & ~hard
    if key == 'green':
        cap = np.maximum(rgb[..., 0], rgb[..., 2])
        rgb[..., 1] = np.where(near, np.minimum(rgb[..., 1], cap), rgb[..., 1])
    else:
        cap = rgb[..., 1]
        rgb[..., 0] = np.where(near, np.minimum(rgb[..., 0], np.maximum(cap, rgb[..., 0] // 2)), rgb[..., 0])
        rgb[..., 2] = np.where(near, np.minimum(rgb[..., 2], np.maximum(cap, rgb[..., 2] // 2)), rgb[..., 2])
    outarr = np.dstack([rgb.clip(0, 255).astype(np.uint8), alpha])
    Image.fromarray(outarr, 'RGBA').save(out, optimize=True)
    # checks
    a = outarr[..., 3]
    corners = [a[0, 0], a[0, -1], a[-1, 0], a[-1, -1]]
    clear = (a == 0).mean()
    ok = all(c == 0 for c in corners) and clear > 0.05
    print(f"{'PASS' if ok else 'FAIL'} {out} size={a.shape[1]}x{a.shape[0]} transparent={clear:.1%} corners={corners}")


if __name__ == '__main__':
    main()
