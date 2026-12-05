# Xenofossil Observatory / TECHN-0006

**CyberSand Shared Workbench · 1664 × 960 native cells · editable CYSSTRAT v2.**

A two-wing paleobiology station occupies a blue cavern cut by a giant fossil. Fly through the amber upper gantry under the rising skull, or take the twin service lifts down to the suspended winch bridge. A dry perch overlooks the flooded excavation.

## Workbench compatibility update

Use the revised two-format [compatibility package](compatibility/START%20HERE.md) before following the original steps below. The full save is unchanged and uses the native STRATA loader; the standard v2 fallback has the identical Play terrain/water and Midge, without the three decorative planes. The standalone launch entry calls ordinary Workbench named Load and logs a specific failure rather than silently routing an authoring file. No engine changes.

## Open it

1. Get the [source-matched Windows STRATA evaluator](https://github.com/techrote/cybersand/actions/runs/47543238216/artifacts/15942259278), extract its archive(s) into a short writable folder, and use **Open Workbench.cmd** rather than a built-in scene launcher. The evaluator is an experimental build, not a new engine release. Compatible application tested here: [CyberSand 3af38ea9635445c4e415fef8acd688859fd26649](https://github.com/techrote/cybersand/commit/3af38ea9635445c4e415fef8acd688859fd26649); local headless run used official Godot 4.7.2 and the exact Git LFS Linux native and Rapier libraries.
2. Keep the CyberSand app closed while installing. Run **Install TECHN-0006.cmd**, or manually copy **setup-techn-0006-xenofossil-observatory.json** to **%APPDATA%\Godot\app_userdata\Cyber Sand Reference Sandbox\workbench\**. The equivalent on Linux is typically **~/.local/share/godot/app_userdata/Cyber Sand Reference Sandbox/workbench/**. This file has the application's native binary envelope despite the .json suffix. Don't rename the extension or open it through a generated-map/template importer. The batch installer won't overwrite a prior copy.
3. In ordinary Shared Workbench, set the named setup to **techn-0006-xenofossil-observatory** and click **Load**. The layered document opens in Stack mode. Select and pilot the preplaced **Midge**. Its ordinary flight controls are yaw and body-local thrust, not point-and-click moves. The two lift shafts are clear to fly through; their cars and rails are scenic, not moving machinery.

## Read the level

- **Upper Research Traverse** (amber): leave the west lab through the widened cutout, cross the upper gantry below the rib cage and skull, cross the east lift gap in free flight, then enter the greenhouse portal. The wide passages let you back out and try a turn again.
- **Lower Winch Loop** (mint): from the west lift shaft, descend below the fossil, cross the lower winch bridge, then rise through the east shaft and continue into the greenhouse. It rejoins the upper route. No digging, swimming, or vehicle swap.
- **Dry Reservoir Lookout** (lilac): double back to the west shaft, descend one more tier, and move over the lookout. It is an optional out-and-back, not a dry shortcut across the water. Neither main route needs the basin.

## Native planes

| Plane | Authored role | Physical? |
|---|---|---|
| Play | Cavern shell, real doors, decks and sealed water basin; the selected Midge spawns here. | Yes: only authoritative terrain/physics and live water. |
| Scripted | Fossil, exposed ribs, lift furniture, crane, rails and room detail. Physical deck tops occlude them where they overlap. | No: static decoration, not a scripted crane or lift. |
| Effects | Pink mineral lines, waterline traces, lab recesses, green inspection lighting. | No: static material lighting cues, not custom light simulation. |
| Background | Far cave silhouette, blue skylight, rock facets. | No: distant static layer. |

The source was the catalogue entry **techn-0006**, batch1/image-0020: [xenofossil observatory](https://github.com/techrote/sandmapsreference/blob/cf8b8f9e7bb4c4d22312be141555bc41250d3c6a/artwork/technical_interiors/batch1/xenofossil_observatory-fossil_excavation-alien_archaeology.png), SHA-256 **15c1b31ffb6dc6181503d877f78ed1de97e77a22c532e20d2c1e1f4961da2a65**. The map is newly authored native geometry, not a pasted image. It retains the west lab tower, a high fossil with upper-right skull, amber high and low crossings, stair-stepped east wing and central drowned chamber. For playability the bridge portals are wider than the reference, the east shaft is a dry return, most small equipment sits off Play, and the wet chamber is optional.

The reference repo's **Amber Fossil Vault**, **Containment Tree**, and **Asteroid Ladder Galleries** supplied examples of excavation pacing, stacked lab language and visible shaft circulation. Their generated-start examples are not substitutes for STRATA's layered save format.

## Edit and reproduce

Edit material cells in the named Workbench setup, optionally save under a different name, or edit the fixed design in **build.py** and regenerate the canonical **observatory-source.json**. It emits disjoint material rectangles under the 32,768 allowance for every plane, not an alternate runtime or world generator.

Run the authoring script with Python 3, NumPy and Pillow and the [pinned catalogue](https://github.com/techrote/cybersand/blob/3af38ea9635445c4e415fef8acd688859fd26649/materials/catalogue/catalogue.json):

    python build.py /path/to/CyberSand/materials/catalogue/catalogue.json

Then use **verify-in-cybersand.gd** from the real pinned Godot project. Set **OBS_SOURCE** to the absolute source JSON path, **OBS_MODE** to **create** (native Save) or **upper**, **lower**, **lookout** (fresh native Load and ordinary Midge controls), **STRATA_EVIDENCE** to an evidence directory, **STRATA_REPORT** to its report file, and **CYBERSAND_SOURCE_REVISION** to the checked-out commit. Launch with **godot --path /path/to/CyberSand/godot --script /absolute/path/verify-in-cybersand.gd**. Use an isolated Godot user directory for witness runs. Headless is suitable for native load/save and motion; use a graphical Godot session to create the optional in-engine camera captures.

**Visuals:** material-preview.png is the whole map; route-overlay.png is the annotated dry route plan; blockout-routes.png is the undecorated physical blockout; detail-sheet.png is camera-sized crops of the offline material composite. These are not screenshots from a graphical engine run.


## Qualification results

The final binary passed the ordinary Workbench Save in Godot, then a fresh-process named Load.
All four complete, stored native plane hashes matched the authored LE16 rasters on every reported run.
The collision witness descended to the west deck and stopped above it; the decorative visibility toggle left native geometry and Play ownership unchanged.
The first test-pilot pass accidentally requested full thrust and struck the roof. The controller was corrected to use ordinary analogue flight inputs.

| Run | Result |
|---|---|
| create-final | Pass: 339 checks |
| reopen-final | Pass: 336 checks |
| final-upper | Pass: 341 checks, 7/7 waypoints |
| final-lower | Pass: 341 checks, 10/10 waypoints |
| final-lookout | Pass: 341 checks, 7/7 waypoints |
| final-contact | Pass: 349 checks |

Setup SHA-256: e9aa4c9b687db13734ec7a5e07102e9c4bee935d12a1ab5da300c4549f8862f2. **engine-qualification.json** records checks and poses. **flight-traces.png** plots sampled native positions over the offline material image.
No graphical scene capture or manual owner playthrough was run in this workspace. Headless tests prove real native save/reopen, movement, collision, and layer-state changes, not that the rendered occlusion and lighting look right on Windows.
