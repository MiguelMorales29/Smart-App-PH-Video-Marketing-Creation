#!/usr/bin/env bash
# Fetches the full free 3D packs into ./3d-packs (not committed). All CC0 or MIT.
set -e
mkdir -p 3d-packs && cd 3d-packs
for r in KayKit-Game-Assets/KayKit-City-Builder-Bits-1.0 KayKit-Game-Assets/KayKit-Restaurant-Bits-1.0 KayKit-Game-Assets/KayKit-Furniture-Bits-1.0 KenneyNL/Starter-Kit-Racing KenneyNL/Starter-Kit-City-Builder KenneyNL/Starter-Kit-3D-Platformer; do
  n=$(basename "$r"); [ -d "$n" ] || GIT_LFS_SKIP_SMUDGE=1 git clone --depth 1 "https://github.com/$r" "$n"
done
# Big mirror of Quaternius (CC0) and older Kenney packs, about 1.4 GB. Uncomment to fetch.
# GIT_LFS_SKIP_SMUDGE=1 git clone --depth 1 https://github.com/beep2bleep/FreeAssetsByKenneyNLandQuaternius quaternius-kenney-mirror
