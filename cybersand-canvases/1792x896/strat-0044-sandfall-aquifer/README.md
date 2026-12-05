# Sandfall Aquifer · STRAT-0044

Draft showcase, 1792 × 896 cells. A wet west aquifer feeds the visual stair of falls under a broken crown, opposite the dry eastern sandstone hourglass. Ledges above the water table make sheltered recovery spaces. The compact Midge is supplied at the west lip.

Reference: the supplied `strat-0044.png`, corresponding to [sandfall_aquifer-sand_waterways-layered_tension.png](https://github.com/techrote/sandmapsreference/blob/cf8b8f9e7bb4c4d22312be141555bc41250d3c6a/artwork/rock_ice_caverns/batch1/sandfall_aquifer-sand_waterways-layered_tension.png). The upload and repository PNG have identical decoded RGB pixels. Retained: high western pool, central crossing and open chamber, stepped left cascades, golden high east funnel, low right lake, basal floodline, roots and crystal alcoves. Changed: two obvious breaks in the crown to make a real loop, shallower bevels at junctions, and a dry survey line above the floodwater. This is an authored material layout, not an image conversion.

## Open it

1. Use the [CyberSand Strata 004 Windows evaluator](https://github.com/techrote/cybersand/actions/runs/47543238216/artifacts/15942259278) at `3af38ea9635445c4e415fef8acd688859fd26649`. Extract the entire evaluator if you do not already have it.
2. Extract this showcase. With Workbench closed, run **Open Sandfall Aquifer.cmd** and provide the evaluator directory containing `Open Workbench.cmd`. It installs without overwriting different saves, performs the first-run Godot import, then opens the map.
3. To open later from ordinary Workbench, use the named setup **strat-0044-sandfall-aquifer** and press **Load**. Manual install: place `setup-strat-0044-sandfall-aquifer.json` into the evaluator’s `userdata\roaming\Godot\app_userdata\Cyber Sand Reference Sandbox\workbench`. The .json extension is the existing named-save convention; inside it is native CYSSTRAT v2, not plain JSON and not an importable flat map.

## Read the caverns

- **Crown Traverse (amber):** follow the broken high crossing toward the Sand Throat lookout. Fly cleanly over the gaps, not through the rear roots.
- **Undertow Loop (cyan):** at West Breach, descend past the falls to Floodline Alcove. Circle up around the broad central shelf and rejoin the Crown via East Breach. The basin and lower side pockets are optional. No digging, swimming or equipment changes on the two verified routes; **both require piloting the supplied Midge**. Follow the existing Workbench pilot/Play controls.
- **Play** alone owns simulation, collision, stable geology and the three actual water pools. **Scripted** is the nearer static rear plane: roots, crystalline seams, drip details and survey markers. **Effects** is the middle plane: side-chamber arches and scenic cascade ribbons. **Background** is the far vault silhouette. No static cascade ribbon emits water and the sandstone funnel is stable; neither blocks the Midge. Material selection follows the Godot 4.7 named material gallery, not single-colour matching.

`build.py` and `sandfall-source.json` are editable source; the latter is **not** a save. Rebuild with Python 3, Pillow, NumPy and SciPy against CyberSand’s `materials/catalogue/catalogue.json`. To regenerate the native file, run external `verify-in-cybersand.gd` with `S44_MODE=create`, `S44_SOURCE` pointing to the authored JSON, and separate user data. The script goes through the original Workbench save path. No engine file is changed. `material-diagram.png` and crops are cell diagrams, not shader captures; the route overlay uses the same authored coordinates.

## Qualification and polish

The first blockout’s eastern ceiling shelf squeezed the rejoin, and a direct line out of the lower alcove crossed the lip of the east shelf. The final map raises the ceiling shelf, widens East Breach, and routes the climb around the shelf’s open edge. The measured dry centreline minimum is 25.3 native cells on both routes. The pinned Midge’s 4 × 3 hull fits within a 2.5-cell radius even while rolling.

In Godot 4.7.2 with the pinned CyberSand application and Rapier 0.35.2:

| Test | Result |
| --- | --- |
| Ordinary Save then fresh-process named Load | All four native LE16 plane hashes match the editable source; independent write also produced a byte-identical save |
| Crown Traverse | 9/9 checkpoints using ordinary analogue control requests through the Workbench pilot route |
| Undertow Loop | 18/18 checkpoints including West Breach, Floodline Alcove, East Breach and the shared overlook |
| Collision and visibility | The actual Midge settled above the physical west sill. Hiding the Scripted plane did not replace the Play world or actor |
| Drop-in launcher | External GDScript reported SANDFALL READY using the pinned runtime headless on Linux. Windows CMD wrapper not executed here |
 
The flight traces come from native position samples and are not a video or a human Windows playthrough. See `qualification.json` and the individual receipts in `evidence/`.

The first native shader pass also exposed a tile grid across the cavern: Dark Glass reads as manufactured panes at player scale. The final backdrop removes that material and cuts a dark, open fault through the native rear layers. Play material bytes did not change. The before/after image shows the actual Workbench output of both passes, not a mock-up.

The final [graphical replay](https://github.com/techrote/sandmapsreference/actions/runs/47579372320) ran Workbench with Godot Compatibility using X11/Mesa, not a replacement renderer. All 331 checks passed. Toggling the Scripted plane changed 30,338 pixels inside the map viewport. The full view and four camera crops are in `screenshots/`; separate screenshots are provided as lossless PNGs in the ZIP and compact JPEGs on the branch. These are player-scale Workbench views with simulation paused. Raw framebuffers and clean import logs are available in the linked job artifact.

Runtime/source pin: CyberSand `3af38ea9635445c4e415fef8acd688859fd26649`; the downloadable Windows kit bundles Godot 4.7 stable, while the local and hosted Linux tests use Godot 4.7.2 stable. The evaluator is Draft/HOLD. No CyberSand repository change or main-branch merge was made.
