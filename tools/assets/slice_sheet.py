#!/usr/bin/env python3
"""Slice a keyed RGBA sheet into separate PNGs by connected alpha regions.
Usage: slice_sheet.py KEYED.png OUTDIR PREFIX [--merge PX] [--min FRAC]
Pieces are numbered in reading order (row by row, left to right)."""
import sys, os
from collections import deque
import numpy as np
from PIL import Image

def main():
    src, outdir, prefix = sys.argv[1:4]
    merge = int(sys.argv[sys.argv.index('--merge')+1]) if '--merge' in sys.argv else 24
    minf = float(sys.argv[sys.argv.index('--min')+1]) if '--min' in sys.argv else 0.0015
    im = Image.open(src).convert('RGBA'); a = np.array(im)[..., 3]
    f = 4; H, W = a.shape; h, w = H//f, W//f
    m = a[:h*f, :w*f].reshape(h, f, w, f).max(axis=(1, 3)) > 128
    lab = np.zeros((h, w), np.int32); boxes = []
    for y in range(h):
        for x in range(w):
            if m[y, x] and not lab[y, x]:
                n = len(boxes)+1; q = deque([(y, x)]); lab[y, x] = n
                y0 = y1 = y; x0 = x1 = x; cnt = 0
                while q:
                    cy, cx = q.popleft(); cnt += 1
                    y0 = min(y0, cy); y1 = max(y1, cy); x0 = min(x0, cx); x1 = max(x1, cx)
                    for ny, nx in ((cy+1, cx), (cy-1, cx), (cy, cx+1), (cy, cx-1)):
                        if 0 <= ny < h and 0 <= nx < w and m[ny, nx] and not lab[ny, nx]:
                            lab[ny, nx] = n; q.append((ny, nx))
                boxes.append([x0*f, y0*f, (x1+1)*f, (y1+1)*f, cnt*f*f])
    # merge boxes that are close
    changed = True
    while changed:
        changed = False
        for i in range(len(boxes)):
            for j in range(i+1, len(boxes)):
                A, B = boxes[i], boxes[j]
                if A[0]-merge < B[2] and B[0]-merge < A[2] and A[1]-merge < B[3] and B[1]-merge < A[3]:
                    boxes[i] = [min(A[0], B[0]), min(A[1], B[1]), max(A[2], B[2]), max(A[3], B[3]), A[4]+B[4]]
                    boxes.pop(j); changed = True; break
            if changed: break
    boxes = [b for b in boxes if b[4] > minf*H*W]
    # reading order: group into rows by vertical centre
    boxes.sort(key=lambda b: (b[1]+b[3])/2)
    rows = []
    for b in boxes:
        cy = (b[1]+b[3])/2
        if rows and abs(cy - rows[-1][0]) < (b[3]-b[1])*0.5: rows[-1][1].append(b)
        else: rows.append([cy, [b]])
    os.makedirs(outdir, exist_ok=True); k = 0
    for r, (_, bs) in enumerate(rows, 1):
        for c, b in enumerate(sorted(bs, key=lambda b: b[0]), 1):
            pad = 8
            box = (max(0, b[0]-pad), max(0, b[1]-pad), min(W, b[2]+pad), min(H, b[3]+pad))
            out = os.path.join(outdir, f"{prefix}_r{r}c{c}.png")
            im.crop(box).save(out, optimize=True); k += 1
            print(out, box[2]-box[0], 'x', box[3]-box[1])
    print(k, 'pieces')

if __name__ == '__main__':
    main()
