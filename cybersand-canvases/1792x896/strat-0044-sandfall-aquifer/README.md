# Sandfall Aquifer · STRAT-0044

Draft showcase, 1792 × 896 cells. A wet west aquifer feeds the visual stair of falls under a broken crown, opposite the dry eastern sandstone hourglass. Ledges above the water table make sheltered recovery spaces. The compact Midge is supplied at the west lip.

Reference: the supplied `strat-0044.png`, corresponding to [sandfall_aquifer-sand_waterways-layered_tension.png](https://github.com/techrote/sandmapsreference/blob/cf8b8f9e7bb4c4d22312be141555bc41250d3c6a/artwork/rock_ice_caverns/batch1/sandfall_aquifer-sand_waterways-layered_tension.png). Retained: high western pool, central crossing and open chamber, stepped left cascades, golden high east funnel, low right lake, basal floodline, roots and crystal alcoves. Changed: two obvious breaks in the crown to make a real loop, shallower bevels at junctions, and a dry survey line above the floodwater. This is an authored material layout, not an image conversion.

## Open it

1. Use the [CyberSand Strata 004 Windows evaluator](https://github.com/techrote/cybersand/actions/runs/47543238216/artifacts/15942259278) at `3af38ea9635445c4e415fef8acd688859fd26649`. Extract the entire evaluator if you do not already have it.
2. Extract this showcase. With Workbench closed, run **Open Sandfall Aquifer.cmd** and provide the evaluator directory containing `Open Workbench.cmd`. It installs without overwriting different saves, performs the first-run Godot import, then opens the map.
3. To open later from ordinary Workbench, use the named setup **strat-0044-sandfall-aquifer** and press **Load**. Manual install: place `setup-strat-0044-sandfall-aquifer.json` into the evaluator’s `userdata\roaming\Godot\app_userdata\Cyber Sand Reference Sandbox\workbench`. The .json extension is the existing named-save convention; inside it is native CYSSTRAT v2, not plain JSON and not an importable flat map.

## Read the caverns

- **Crown Traverse (amber):** follow the broken high crossing toward the Sand Throat lookout. Fly cleanly over the gaps, not through the rear roots.
- **Undertow Loop (cyan):** at West Breach, descend past the falls to Floodline Alcove. Circle up around the broad central shelf and rejoin the Crown via East Breach. The basin and lower side pockets are optional. No digging, swimming or equipment changes on the two verified routes; **both require piloting the supplied Midge**. Follow the existing Workbench pilot/Play controls.
- **Play** alone owns simulation, collision, stable geology and the three actual water pools. **Scripted** is the nearer static rear plane: roots, crystalline seams, drip details and survey markers. **Effects** is the middle plane: side-chamber arches and scenic cascade ribbons. **Background** is the far vault silhouette. No static cascade ribbon emits water and the sandstone funnel is stable; neither blocks the Midge. Material selection follows the Godot 4.7 named material gallery, not single-colour matching.

`build.py` and `sandfall-source.json` are editable source; the latter is **not** a save. Rebuild with Python 3, Pillow, NumPy and SciPy against CyberSand’s `materials/catalogue/catalogue.json`. To regenerate the native file, run external `verify-in-cybersand.gd` with `S44_MODE=create`, `S44_SOURCE` pointing to the authored JSON, and separate user data. The script goes through the original Workbench save path. No engine file is changed. `material-diagram.png` and crops are cell diagrams, not shader captures; the route overlay uses the same authored coordinates.
