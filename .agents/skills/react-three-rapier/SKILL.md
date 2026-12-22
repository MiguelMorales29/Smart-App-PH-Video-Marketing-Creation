---
name: react-three-rapier
description: 3D physics scenes (coins, receipts, boxes dropping/stacking) wired into Remotion via @remotion/three, @react-three/fiber, and @react-three/rapier.
---

# React Three Rapier — 3D Physics Drops in Remotion

Project dependencies are installed in `remotion/package.json` (MIT license):
- `@remotion/three@4.0.551`
- `@react-three/rapier`
- `@dimforge/rapier3d-compat` (WASM)
- `three` + `@react-three/fiber` + `@types/three`

## What it's for & when to use it

- **3D physics drops & story hooks:** peso coins tumbling onto a shop counter, receipts stacking up, or product boxes bouncing into frame.
- **When to use it:** Only when a short 3D physics hook adds real stopping power (first 2–5 seconds of a reel). Use standard 2D Remotion/Remocn/ShotCraft recipes for everything else.

## How to call it in our pipeline

1. Wrap your 3D scene in `<ThreeCanvas width={width} height={height}>` from `@remotion/three` (see working example: `remotion/src/CoinDrop3D.tsx`).
2. Inside, wrap rigid bodies in `<Physics gravity={[0, -9.81, 0]} timeStep={1 / fps}>`.
3. Register the composition in `remotion/src/Root.tsx` (e.g., `CoinDrop3D`, `1080×1920`, `30fps`, `150` frames = 5s).
4. **Preview on this Mac (macOS 12.7.6):** Run `cd remotion && npm run preview` and inspect `CoinDrop3D` in your browser at 720p.
5. **Render in Linux cloud / Modal:** Headless Chrome v158 fails on macOS 12.7.6, so run final renders in the cloud:
   ```bash
   cd remotion && npx remotion render CoinDrop3D ../renders/coin-drop-3d.mp4 --gl=angle
   ```

## Notes

- Keep scenes small (5–15 rigid bodies) so software WebGL renders fast on cloud CPUs.
- Keep brand colors aligned with `STYLE_GUIDE.md` (`#0F766E` primary, `#F59E0B` accent, `#0B1315` background).

