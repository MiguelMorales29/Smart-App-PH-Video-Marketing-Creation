"""Redraw only the last scene of a finished video, then join it to the untouched start.

    python patch_ending.py my_scenes demo video.mp4     (module that calls V(...), video id, finished file)

Use it after a small change to the closing card. It keeps the sound and the first part as they are,
so a 20 second video takes about a quarter of the time of a full render.
Only for changes inside the last scene, with the same length."""
import sys, os, subprocess, importlib, tempfile
import numpy as np
from mk import *

def probe(f, *a):
    return subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v', *a, '-of', 'csv=p=0', f], text=True)

def patch(id, src):
    v = VID[id]; tmp = tempfile.mkdtemp(); start = v.sc[-1][0] - v.TR - 1 / FPS
    keys = [float(x) for x in probe(src, '-skip_frame', 'nokey', '-show_entries', 'frame=pts_time').replace(',', '').split()]
    cut = max(k for k in keys if k <= start); f0, n = round(cut * FPS), int(round(v.dur * FPS))
    before = int(probe(src, '-count_packets', '-show_entries', 'stream=nb_read_packets').strip().strip(','))
    rate = int(min(9e6, 6.7 * 8e6 / v.dur - 200e3)) if v.dur < 100 else 5000000
    if f0:
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-map', '0:v', '-c', 'copy', '-f', 'segment', '-segment_times', f'{cut - .001:.4f}', '-reset_timestamps', '1', f'{tmp}/p%d.mp4'], check=True)
    p = subprocess.Popen(['ffmpeg', '-nostdin', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{W}x{v.h}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-maxrate', str(rate), '-bufsize', str(rate * 2), '-pix_fmt', 'yuv420p', '-threads', '2', '-video_track_timescale', '15360', f'{tmp}/end.mp4'], stdin=subprocess.PIPE)
    z = skia.Surface(W, v.h); c = z.getCanvas(); kill(); b = np.zeros((v.h, W, 4), np.uint8); info = skia.ImageInfo.Make(W, v.h, skia.kRGBA_8888_ColorType, skia.kOpaque_AlphaType)
    for i in range(f0, n):
        c.clear(0xFF000000); v.draw(c, i / FPS); z.readPixels(info, b, W * 4); p.stdin.write(b.tobytes())
    p.stdin.close(); p.wait(); kill()
    open(f'{tmp}/list.txt', 'w').write((f"file 'p0.mp4'\n" if f0 else '') + "file 'end.mp4'\n")
    out = f'{tmp}/out.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{tmp}/list.txt', '-i', src, '-map', '0:v', '-map', '1:a', '-c', 'copy', '-movflags', '+faststart', out], check=True)
    after = int(probe(out, '-count_frames', '-show_entries', 'stream=nb_read_frames').strip().strip(','))
    if abs(after - before) > 1: raise SystemExit(f'{id}: frame count changed from {before} to {after}, the old file is untouched')
    import shutil; shutil.move(out, src); print(id, 'ending redrawn from', round(cut, 2), 'seconds,', after, 'frames')

if __name__ == '__main__':
    importlib.import_module(sys.argv[1]); patch(sys.argv[2], sys.argv[3])
