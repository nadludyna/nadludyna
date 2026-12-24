# Social previews

The pictures GitHub shows when a repo is linked (Settings → Social preview), for
[typeTrain](https://github.com/nadludyna/typetrain), [ТЯГА](https://github.com/nadludyna/tyaga)
and [TOP 10 GIER](https://github.com/nadludyna/top10gier). Each repo keeps its copy in
`docs/social-preview.png`.

typeTrain's is a drawing of its own, `typetrain.html`: ten fingers are ten trains, each pulling
the keys that finger types on the site, in the finger's colour there. The caret stands before
the "t" of "train", so the train with the T has its lights on. The colours and the keys are
written in the page: change them there when the site's change.

ТЯГА's is a drawing of its own too, `tyaga.html`: an alfonsino hooked by the lip, with a play button
for a pupil, drawn pixel by pixel on a canvas. Its colours, sizes and curves are constants at the
top of the file, and nothing is fetched.

TOP 10 GIER's comes from the template, `build.py`: a grid with fixed sizes and slots. A project
brings only its colour, its mark, its name font and its own ornament (here, the gamer graveyard).
What the project drew itself, the "10" and the ground pieces, is fetched from its repo on every
build, so a changed icon shows up in the next picture with nothing copied by hand.

## Make them

Needs Python 3, Node with [Playwright](https://playwright.dev) (`npm i playwright`, then
`npx playwright install chromium`) and, for the template, access to GitHub. If a fetched
file has moved in its project, `build.py` stops and names the address that failed.

```sh
python3 build.py     # out/top10gier.html
node render.js       # out/<name>.png, 1280×640
```

`node render.js tyaga` renders only the ones named; typeTrain's and ТЯГА's need no `build.py`. Open
a picture's page in a browser to look at it while changing it (ТЯГА's takes a few seconds to
draw). `out/` is not kept in git.

## What's where

| | |
|---|---|
| `typetrain.html` | typeTrain's picture, drawn in SVG by a script on the page |
| `tyaga.html` | ТЯГА's picture, drawn on a canvas by a script on the page |
| `build.py` | the template, TOP 10 GIER's texts, colours and ornament (`PROJECTS` at the end), and what it fetches from the project's repo |
| `render.js` | the screenshots |
| `fonts/` | Onest, Space Grotesk, Geist Mono, Rajdhani, each with its licence (SIL OFL 1.1) |
