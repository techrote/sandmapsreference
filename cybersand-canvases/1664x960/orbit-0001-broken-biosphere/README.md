# Broken Orbital Biosphere · ORBIT-0001

A 1664 × 960 native STRATA showcase for CyberSand Workbench. Pilot the Midge from a quiet conservatory across a broken ring station or take the service route just above its flooded lower decks.

**Reference:** the supplied `orbit-0001.png`, matching decoded pixels of [the canonical artwork](https://github.com/techrote/sandmapsreference/blob/cf8b8f9e7bb4c4d22312be141555bc41250d3c6a/artwork/spacecraft_orbital_structures/batch1/broken_orbital_biosphere-orbital_ring_station-cosmic_decay.png). The open ring still surrounds a blue planet and small moon. The upper-left greenhouse, left B-3 lock, aerial crossbridge, stacked eastern labs and flooded lower deck keep their original positions. I turned both banks of ladders into roomy **flight shafts**, moved the descent turn clear of the conservatory exit lip, and tied the retaining sills into the hull rather than trusting a waterline drawn across an open bay.

## Play it

1. Reuse the [Strata 004 Windows evaluator](https://github.com/techrote/cybersand/actions/runs/47543238216/artifacts/15942259278) at CyberSand `3af38ea9635445c4e415fef8acd688859fd26649`.
2. Extract the entire map ZIP, close any open Workbench, run **Open Broken Biosphere.cmd**, and paste the evaluator folder containing **Open Workbench.cmd**. The launcher performs first-run Godot import and does not overwrite a different saved map.
3. Press **P** to run the simulation with the supplied Midge. Follow amber survey rails for the **Crown Bridge**, or cyan chevrons into the west shaft and out through the east shaft for **Floodline Return**. Both rejoin at the east signal lab. Neither requires digging, entering the water, or changing vehicle. Decorative ladders do not provide locomotion. The submerged cistern is optional, not a through route.

To load manually, copy `setup-orbit-0001-broken-biosphere.json` to the evaluator's `userdata\roaming\Godot\app_userdata\Cyber Sand Reference Sandbox\workbench\`. In ordinary Workbench, enter **orbit-0001-broken-biosphere** and choose **Load start**. The extension follows the named-save convention; the file contains binary CYSSTRAT v2. This is not a plain v2 JSON save for an older non-STRATA build.

## The four planes

- **Play**: physical reinforced-concrete hull and deck slabs, a steel crossbridge, closed retaining sills and the actual flooded basin. Bright deck lips are solid.
- **Scripted**: conservatory tree, incubators, conductor runs, door facings, route lamps and bridge rails. All are scenic.
- **Effects**: the broken steel ring, framing behind the rooms, and ladders. The damaged ribs cross the sightline but not the flight corridor.
- **Background**: the ocean planet, frozen cloud bands, rock moon and starfield. All are authored native cells on the frozen rear plane, not a baked concept image.

`build.py` and `biosphere-source.json` are editable authoring files. The JSON is not a Workbench save. To rebuild the cell data, run `python build.py <CyberSand>/materials/catalogue/catalogue.json` with NumPy, SciPy and Pillow. To recreate the native save, run `verify-in-cybersand.gd` externally against the pinned CyberSand project with `O1_MODE=create` and `O1_SOURCE` pointing to the authored JSON. Use isolated user data. The engine uses its own normal save path.

The preview diagrams use material indices for route review; the shader captures use Workbench itself. Material selection is based on the supplied named atlas, never on assumed Sandmappers colour matching.

## Verification

- Reference provenance: the 1672 × 941 upload and repo PNG have identical decoded RGB pixels. The uploaded material atlas informed the named material selections.
- Blockout review caught a turn too close to the conservatory deck lip; the final descent starts farther past it. Minimum authored dry centreline clearance is **36.06 cells** for Crown and **34 cells** for the Floodline Return, against an actual **4 × 3** Midge hull (2.5-cell radius in any attitude).
- The waterline initially had an open side. Steel sills now reach down into the structural basin. A below-waterline connectivity check found no side outlet. After **360 native simulation ticks** with this save, readback found **97,966 wet cells**, all inside the lateral retaining walls.
- A direct Rapier contact test rested the Midge on the conservatory deck. Hiding the Scripted plane kept the same physical actor and Play world. The graphical capture also toggles that layer in a fixed camera.
- Native checks use CyberSand `3af38ea9635445c4e415fef8acd688859fd26649`, Godot 4.7.2 on Linux and Rapier 0.35.2. The portable Windows kit at the same CyberSand revision uses Godot 4.7 stable. The map's external launcher script passed real Linux startup; the Windows CMD wrapper was not run here.
- Final analogue Midge flight checks passed **11/11 Crown Bridge** and **16/16 Floodline Return** checkpoints, both reaching the same east lab. Actual native/Rapier ticks and sampled positions are in the receipts; the trace overlay is a diagram, not a human playthrough video.
- Fresh-process Workbench Save/Load reproduced the material-cell hashes of all four planes. In the [graphical replay](https://github.com/techrote/sandmapsreference/actions/runs/47580259839), Godot's Compatibility renderer under X11/Mesa passed **352 checks**; toggling the Scripted plane changed **18,697 map viewport pixels**. The four player-scale crops and the full-map render are actual paused Workbench captures. PNGs are in the ZIP; the branch includes JPEG copies and verified test receipts.

No CyberSand engine changes or main-branch merge.
