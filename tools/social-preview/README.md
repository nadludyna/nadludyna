# Social previews

The pictures GitHub shows when a repo is linked (Settings → Social preview), for
[typeTrain](https://github.com/nadludyna/typeTrain), [ТЯГА](https://github.com/nadludyna/tyaga)
and [TOP 10 GIER](https://github.com/nadludyna/top10gier). Each repo keeps its copy in
`docs/social-preview.png`.

All three come from one template: the same grid, sizes and slots. A project brings only its
colour, its mark, its name font and its own ornament (typeTrain's night scene, ТЯГА's sky and
water, TOP 10 GIER's gamer graveyard). What a project drew itself, ТЯГА's icon, TOP 10 GIER's
"10" and its ground pieces, is fetched from that project's repo on every build, so a changed
icon shows up in the next picture with nothing copied by hand.

## Make them

Needs Python 3, Node with [Playwright](https://playwright.dev) (`npm i playwright`, then
`npx playwright install chromium`) and access to GitHub. If a fetched file has moved in its
project, `build.py` stops and names the address that failed.

```sh
python3 build.py     # out/<name>.html
node render.js       # out/<name>.png, 1280×640
```

`node render.js tyaga` renders only the ones named. Open `out/<name>.html` in a browser to look
at a picture while changing it. `out/` is not kept in git.

## What's where

| | |
|---|---|
| `build.py` | the template, each project's texts, colours and ornament (`PROJECTS` at the end), and what it fetches from the projects' repos |
| `render.js` | the screenshots |
| `fonts/` | Onest, Space Grotesk, Geist Mono, Rajdhani, each with its licence (SIL OFL 1.1) |
