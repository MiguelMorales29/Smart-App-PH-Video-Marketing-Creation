# 3D model library (all free for ads: CC0 or MIT)

Low-poly models ready for three.js reels. Picture sheets of every model are in `catalog/`.
Load them with `tools/reel3d/eng.js` (`preload` then `model`), see the `reel3d` skill.

| Folder | Pack | Licence | What is inside | Good for |
|---|---|---|---|---|
| `kaykit-city/` | KayKit City Builder Bits 1.0 (Kay Lousberg) | CC0 | 5 cars (hatchback, sedan, taxi, police, station wagon), 8 shop buildings, streetlight, 3 traffic lights, bench, bush, trash bags, dumpster, fire hydrant, water tower, boxes, road tiles | street scenes, kanto, parked cars, rooftop water tower for a water station |
| `kaykit-restaurant/` | KayKit Restaurant Bits 1.0 | CC0 | burger, buns, patties, crates of buns, lettuce, tomatoes, cheese, ketchup, mustard, stoves, oven, fridge, kitchen counters, jars, pans, pots, plates, round tables, chairs, menu stand, walls with order window | burger stall, carinderia, bakery (crate_buns = pandesal crate), coffee cart, food park |
| `kaykit-furniture/` | KayKit Furniture Bits 1.0 | CC0 | beds, couches, armchairs, lamps, shelves (plain and decorated), picture frames, rugs, cabinets, cactus plants, tables, chairs, books, pillows | buyer bedrooms, living rooms, live-selling room, shop back rooms |
| `kenney-racing/` | Kenney Starter Kit Racing | MIT (Kenney assets are CC0) | motorcycle (wheels are separate nodes: spin them), 4 pickup trucks, track pieces, tents, forest | delivery motorcycle with our sidecar, pickup for supply runs |
| `kenney-city/` | Kenney Starter Kit City Builder | MIT | small buildings, garage, road tiles, road with lampposts, grass, trees, fountain | background blocks, plaza |
| `q-animals/` | Quaternius (CC0) | CC0 | dog, cat, pug | barangay life in the background |
| `q-furniture/` | Quaternius Furniture Pack (Mar 2019) | CC0 | beds, bookcases, closets, desk, doors, office chair, sofas, tables, stool | darker wood interiors |

Not committed (too big, or white materials): Quaternius animated men and women (32 MB), junk food, cars, public transport.
Get them with `tools/reel3d/fetch-3d-packs.sh` when needed.

## Rules
- Keep each pack's licence file in its folder.
- Only add CC0 / MIT / CC-BY packs. Write the source and licence in this table.
- Characters stay ours (drawn faces, `person()` in eng.js). Packs are props, vehicles, rooms and background.
- Glb/gltf first. FBX works through three's FBXLoader, but old FBX packs may load white.
