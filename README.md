# Last Minute

A phone-first transfer deadline day game. You are a director of football: scout, negotiate and beat the clock, then build a career across clubs.

## Play / build

- `index.html` is the complete game. Open it through a web server (the shirt colours need it; `python3 -m http.server` works) with `faces/` and `fonts/` next to it.
- `bash build.sh` rebuilds `index.html` from `src/`.
- `node test/test.js` runs the engine simulation test (whole careers, no UI).

## Layout

| Folder | What |
|---|---|
| `src/` | `game.js` (engine + all data tables), `ui.js` (screens), `head.html` (CSS and page shell) |
| `faces/` | Sprite sheets: player faces (`am`, `y`, `p`, `v`), shirt masks (`kam`, `ky`, `kp`, `kv`), crests (`crestA`, `crestB`), staff portraits |
| `fonts/` | Self-hosted web fonts |
| `data/` | Club register (`clubs.csv`, `clubreg.js`), written club histories (`hist/`), face-to-source map (`facemap.json`) and face backgrounds (`ethmap.json`) |
| `tools/` | Python scripts used to build the data: club register and crest prompts, crest slicing, shirt masks, history generation |
| `prompts/` | The image prompts used for faces and crests |
| `test/` | Engine test and browser playthrough scripts (Playwright; paths point at the original workspace) |

## Sources

The original image sheets (ChatGPT generations for faces, crests and shirts) are in the GitHub release `originals`, not in the repo itself.

The tool scripts were written for the original working folders and use absolute paths; adjust them before running.
