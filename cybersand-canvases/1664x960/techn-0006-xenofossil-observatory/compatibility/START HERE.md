# TECHN-0006 / Xenofossil Observatory — Workbench loading

If you saw **Refused · Unsupported starting setup format**, don't load the original package's observatory-source.json. That is editable authoring data, not a saved start. This replacement ZIP contains only the supported saved-start files under **workbench-saves/**.

## Full map, with all four visual planes

Use the [matching Windows STRATA evaluator](https://github.com/techrote/cybersand/actions/runs/47543238216/artifacts/15942259278). Extract until you can see **Open Workbench.cmd**, **Godot_v4.7-stable_win64_console.exe**, and **godot/** in the same folder. Extract this replacement ZIP too. With CyberSand closed, run **Open Full STRATA.cmd** from the replacement ZIP and paste the extracted evaluator folder. This installs the saves without overwriting a different file and opens Xenofossil through Workbench's normal named Load. No game source is changed.

Alternatively, run **Install Xenofossil maps.cmd**, open ordinary Shared Workbench in the matching build, type **techn-0006-strata** in the named setup field, and click **Load**. Type the name without setup- and without .json. Do not use a map import or generated-template action.

## Plain v2 fallback, for the same loader as your other standard saves

Run **Install Xenofossil maps.cmd**, start your usual Workbench, type **techn-0006-compatible**, and click **Load**. The terrain, flight routes, basin, and starting Midge are identical to the layered map. The background/effects/decorative planes are absent in this fallback; they were not flattened into solid obstructions.

## Manual install

Copy the files inside **workbench-saves/** into **%APPDATA%\Godot\app_userdata\Cyber Sand Reference Sandbox\workbench\\**. The filenames begin with setup-. If your build uses a different data directory, use the same folder as your known working setup files, or use the matching evaluator and its default location. The all-layer save has a native CYSSTRAT binary header despite the .json extension used by the named-save system. The compatible save is actual plain JSON v2.

These saves don't add actors beyond the originally verified Midge. The new names are distinct from the original Xenofossil save, so there's no need to replace your previous file.
