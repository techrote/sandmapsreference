# Broken Orbital Biosphere · ORBIT-0001 / Last Light

A 1664 × 960 native STRATA showcase for CyberSand Workbench. Pilot the Midge from a quiet conservatory across a broken ring station or take the service route just above its flooded lower decks.

**Reference:** the supplied `orbit-0001.png`, matching decoded pixels of [the canonical artwork](https://github.com/techrote/sandmapsreference/blob/cf8b8f9e7bb4c4d22312be141555bc41250d3c6a/artwork/spacecraft_orbital_structures/batch1/broken_orbital_biosphere-orbital_ring_station-cosmic_decay.png). The open ring still surrounds a blue planet and small moon. The upper-left greenhouse, left B-3 lock, aerial crossbridge, stacked eastern labs and flooded lower deck keep their original positions. I turned both banks of ladders into roomy **flight shafts**, moved the descent turn clear of the conservatory exit lip, and tied the retaining sills into the hull rather than trusting a waterline drawn across an open bay.

## Play it

1. Reuse the [Strata 004 Windows evaluator](https://github.com/techrote/cybersand/actions/runs/47543238216/artifacts/15942259278) at CyberSand `3af38ea9635445c4e415fef8acd688859fd26649`.
2. Extract the entire map ZIP, close any open Workbench, run **Open Last Light.cmd**, and paste the evaluator folder containing **Open Workbench.cmd**. The launcher performs first-run Godot import and does not overwrite a different saved map.
3. Press **P** to run the simulation with the supplied Midge. Follow amber survey rails for the **Crown Bridge**, or cyan chevrons into the west shaft and out through the east shaft for **Floodline Return**. Both rejoin at the east signal lab. Neither requires digging, entering the water, or changing vehicle. Decorative ladders do not provide locomotion. The submerged cistern is optional, not a through route.

To load manually, copy `setup-orbit-0001-biosphere-last-light.json` to the evaluator's `userdata\roaming\Godot\app_userdata\Cyber Sand Reference Sandbox\workbench\`. In ordinary Workbench, enter **orbit-0001-biosphere-last-light** and choose **Load start**. The extension follows the named-save convention; the file contains binary CYSSTRAT v3. This is not a plain v2 JSON save for an older non-STRATA build.

## The four planes

- **Play**: physical reinforced-concrete hull and deck slabs, a steel crossbridge, closed retaining sills and the actual flooded basin. Bright deck lips are solid.
- **Scripted**: conservatory tree, incubators, conductor runs, door facings, route lamps and bridge rails. All are scenic.
- **Effects**: the broken steel ring, framing behind the rooms, and ladders. The damaged ribs cross the sightline but not the flight corridor.
- **Background**: the ocean planet, frozen cloud bands, rock moon and starfield. All are authored native cells on the frozen rear plane, not a baked concept image.

`build.py` and `biosphere-source.json` are editable authoring files. The JSON is not a Workbench save. To rebuild the cell data, run `python build.py <CyberSand>/materials/catalogue/catalogue.json` with NumPy, SciPy and Pillow. To recreate the native save, run `verify-in-cybersand.gd` externally against the pinned CyberSand project with `O1_MODE=create` and `O1_SOURCE` pointing to the authored JSON. Use isolated user data. The engine uses its own normal save path.

The preview diagrams use material indices for route review; the shader captures use Workbench itself. Material selection is based on the supplied named atlas, never on assumed Sandmappers colour matching.







## Why “Last Light”

The earlier pass treated the reference’s cohesion as a materials problem. In the reference the eye is led between small sheltered rooms, with a continuous heavy station frame around the cold void. Last Light rebuilds those connections: rear service spines tie the greenhouse and lower decks together, below-deck braces link the crown bridge to its piers, and a recessed cistern wall unites the two banks. These supports are decorative, not new collision or false playable bridges.

Three places get distinct roles: the green conservatory, an amber maintenance nook with a bench and shelves, and the cooler east seed archive. Recurring brass lamp housings, planting troughs and dark inset room frames make them feel like the same facility. Cyan wayfinding stays smaller than the main fixtures. There is no global colour-filter image or new engine change.

The lamps use twelve **native authored STRATA atmosphere regions**, with clipped local light pools and a skylight shaft tagged to the fixtures. Scene version 3 retains a custom native optical profile to warm nearby scenery and cool the distant ring. These are existing presentation effects behind Play, not new dynamic light transport. If the older evaluator lacks STRATA optics, use the exact linked kit.

The Play material field, initial water, route points and Midge spawn are identical to the Ten Years Abandoned save. The tank still uses real Water; its underwater detail is limited by the native Play shader. This is a separately named variant, not an overwrite.

## Retest

- Both exact Midge routes passed again: 11/11 Crown Bridge and 16/16 Floodline Return. The conservatory deck still catches a real Midge and the basin retains its water after 360 native ticks. The only change after those replays was bypassing the optical grade on Background to preserve the planet’s blue; all material planes, initial setup, and authored fixture regions compare exactly. See preservation.json.
- Workbench writes and reopens all four planes with exact authored material fingerprints. The [graphical replay](https://github.com/techrote/sandmapsreference/actions/runs/47583723732) verifies rendered fixture and layer toggles. The before/after and fixtures-on/off sheets use actual captures from matching native Workbench builds, not painted overlays.
- Windows target is the existing evaluator at CyberSand source `3af38ea9635445c4e415fef8acd688859fd26649`. Tests and screenshot capture use that source with Godot 4.7.2 on Linux; the Windows batch wrapper was not executed here.
