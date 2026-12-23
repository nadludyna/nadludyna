# Social previews

The pictures GitHub shows when a repo is linked (Settings → Social preview), for
[typeTrain](https://github.com/nadludyna/typetrain), [ТЯГА](https://github.com/nadludyna/tyaga)
and [TOP 10 GIER](https://github.com/nadludyna/top10gier). Each repo keeps its copy in
`docs/social-preview.png`.

typeTrain's is a drawing of its own, `typetrain.html`: ten fingers are ten trains, each pulling
the keys that finger types on the site, in the finger's colour there. The caret stands before
the "t" of "train", so the train with the T has its lights on. The colours and the keys are
written in the page: change them there when the site's change.

ТЯГА's and TOP 10 GIER's come from one template: the same grid, sizes and slots. A project brings
only its colour, its mark, its name font and its own ornament (ТЯГА's sky and water, TOP 10
GIER's gamer graveyard). What a project drew itself, ТЯГА's icon, TOP 10 GIER's
"10" and its ground pieces, is fetched from that project's repo on every build, so a changed
icon shows up in the next picture with nothing copied by hand.

## Make them

Needs Python 3, Node with [Playwright](https://playwright.dev) (`npm i playwright`, then
`npx playwright install chromium`) and, for the template's two, access to GitHub. If a fetched
file has moved in its project, `build.py` stops and names the address that failed.

```sh
python3 build.py     # out/tyaga.html, out/top10gier.html
node render.js       # out/<name>.png, 1280×640
```

`node render.js typetrain` renders only the ones named, and typeTrain's needs no `build.py`. Open
a picture's page in a browser to look at it while changing it. `out/` is not kept in git.

## What's where

| | |
|---|---|
| `typetrain.html` | typeTrain's picture, drawn in SVG by a script on the page |
| `build.py` | the template, ТЯГА's and TOP 10 GIER's texts, colours and ornament (`PROJECTS` at the end), and what it fetches from the projects' repos |
| `render.js` | the screenshots |
| `fonts/` | Onest, Space Grotesk, Geist Mono, Rajdhani, each with its licence (SIL OFL 1.1) |
