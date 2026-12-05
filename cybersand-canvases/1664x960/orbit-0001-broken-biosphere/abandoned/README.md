# Broken Orbital Biosphere · ORBIT-0001 / Ten Years Abandoned

A 1664 × 960 native STRATA showcase for CyberSand Workbench. Pilot the Midge from a quiet conservatory across a broken ring station or take the service route just above its flooded lower decks.

**Reference:** the supplied `orbit-0001.png`, matching decoded pixels of [the canonical artwork](https://github.com/techrote/sandmapsreference/blob/cf8b8f9e7bb4c4d22312be141555bc41250d3c6a/artwork/spacecraft_orbital_structures/batch1/broken_orbital_biosphere-orbital_ring_station-cosmic_decay.png). The open ring still surrounds a blue planet and small moon. The upper-left greenhouse, left B-3 lock, aerial crossbridge, stacked eastern labs and flooded lower deck keep their original positions. I turned both banks of ladders into roomy **flight shafts**, moved the descent turn clear of the conservatory exit lip, and tied the retaining sills into the hull rather than trusting a waterline drawn across an open bay.

## Play it

1. Reuse the [Strata 004 Windows evaluator](https://github.com/techrote/cybersand/actions/runs/47543238216/artifacts/15942259278) at CyberSand `3af38ea9635445c4e415fef8acd688859fd26649`.
2. Extract the entire map ZIP, close any open Workbench, run **Open Abandoned Biosphere.cmd**, and paste the evaluator folder containing **Open Workbench.cmd**. The launcher performs first-run Godot import and does not overwrite a different saved map.
3. Press **P** to run the simulation with the supplied Midge. Follow amber survey rails for the **Crown Bridge**, or cyan chevrons into the west shaft and out through the east shaft for **Floodline Return**. Both rejoin at the east signal lab. Neither requires digging, entering the water, or changing vehicle. Decorative ladders do not provide locomotion. The submerged cistern is optional, not a through route.

To load manually, copy `setup-orbit-0001-biosphere-abandoned.json` to the evaluator's `userdata\roaming\Godot\app_userdata\Cyber Sand Reference Sandbox\workbench\`. In ordinary Workbench, enter **orbit-0001-biosphere-abandoned** and choose **Load start**. The extension follows the named-save convention; the file contains binary CYSSTRAT v2. This is not a plain v2 JSON save for an older non-STRATA build.

## The four planes

- **Play**: physical reinforced-concrete hull and deck slabs, a steel crossbridge, closed retaining sills and the actual flooded basin. Bright deck lips are solid.
- **Scripted**: conservatory tree, incubators, conductor runs, door facings, route lamps and bridge rails. All are scenic.
- **Effects**: the broken steel ring, framing behind the rooms, and ladders. The damaged ribs cross the sightline but not the flight corridor.
- **Background**: the ocean planet, frozen cloud bands, rock moon and starfield. All are authored native cells on the frozen rear plane, not a baked concept image.

`build.py` and `biosphere-source.json` are editable authoring files. The JSON is not a Workbench save. To rebuild the cell data, run `python build.py <CyberSand>/materials/catalogue/catalogue.json` with NumPy, SciPy and Pillow. To recreate the native save, run `verify-in-cybersand.gd` externally against the pinned CyberSand project with `O1_MODE=create` and `O1_SOURCE` pointing to the authored JSON. Use isolated user data. The engine uses its own normal save path.

The preview diagrams use material indices for route review; the shader captures use Workbench itself. Material selection is based on the supplied named atlas, never on assumed Sandmappers colour matching.





## Abandonment and depth

The second reference is the user’s 1672 × 941 “ten years abandoned” image, attached December 5, 2026. I used the same semantic four-plane depth breakdown but redrew the aging in native materials rather than sampling its pixels into the map.

- **Background:** darker cobalt water world, more restrained ice and clouds, a lit right limb, and the small moon.
- **Effects:** dirty ring ribs and warm metal scars, dark far trusses, old cable loops and oxidized room backing. These mark depth and never take collision.
- **Scripted:** roof and bridge creepers, ferns crowding the glasshouse, damp seams around the cistern, oxidized ladder trim, pitted B-3 panels with one working amber light, and a dark C-7 lock. The decorative layer is static.
- **Play:** reface existing hard hull cells with corrosion and damp masonry; retain exactly the prior solid footprint, initial water cells, Midge spawn, and route points. The basin still uses real simulated stock Water, not opaque scenic glass. Its underwater optics are less detailed than the reference.

The third variant installs under a separate name. It does not overwrite either earlier save or change the CyberSand engine.

## Retest

- Both exact Midge routes passed again: 11/11 Crown Bridge, 16/16 Floodline Return. The conservatory deck still catches a real Midge and the basin retains the water after 360 native ticks.
- Workbench writes and reopens all four planes with exact authored material fingerprints. The [graphical replay](https://github.com/techrote/sandmapsreference/actions/runs/47582522215) passed 352 checks; hiding the near decorative plane altered map-viewport pixels and did not change the physical Play world. The before/after sheet uses actual captures from matching native Workbench builds. The separate reference comparison labels the original artwork explicitly.
- Windows target is the existing evaluator at CyberSand source `3af38ea9635445c4e415fef8acd688859fd26649`. Tests and screenshot capture use that source with Godot 4.7.2 on Linux; the Windows batch wrapper was not executed here.
