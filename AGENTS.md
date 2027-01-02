# nadludyna

The GitHub profile, and the shared kit for every project under `nadludyna/*`: templates, repo
settings kept as code, social previews. Work in another nadludyna repo starts here whenever it
touches its README, AGENTS.md, `.github/` templates, release notes, topics, description, settings
or preview picture.

## What lives here

| | |
|---|---|
| `README.md` | the profile page; level 3 headings with the # on a green tile, no `---` dividers and no level 2 headings (GitHub draws a line under them), no badges: plain text in the page's own font |
| `templates/project-readme.md` | the README layout for a project; copy it, fill the CAPS, drop what doesn't apply |
| `templates/project-agents.md` | the AGENTS.md template; its Step 0 questions are asked first and answered by the maintainer |
| `templates/release.yml` | a project's `.github/release.yml` once it has releases: sections for generated notes |
| `templates/release-notes.md` | the shape of hand-written release notes, `.github/release-notes/vX.Y.Z.md` |
| `tools/repo-settings/` | `repos.txt` holds every repo's description, topics and home page boxes; `apply.sh` sets them with merging, the `protect-main` ruleset, security and clutter. The Repo settings workflow runs it on every merge and weekly, with `shared-rules.sh`, which compares each project's shared rules with the template |
| [nadludyna/.github](https://github.com/nadludyna/.github) | the issue forms and pull request template every repo gets by default, with nothing copied into it. A cloud session can't attach a repo whose name starts with a dot: edits there go through a local session or the maintainer |
| `tools/social-preview/` | the 1280×640 preview pictures from one template; a project adds its entry to `PROJECTS` in `build.py` |
| `assets/header.svg` | the profile's animated header |
| `assets/icons/` | the profile's SVG icons; the projects' READMEs load `heading.svg` from here, so don't move or rename it |
| `assets/gap/` | the transparent gaps that indent the profile's rows, one per screen size; `fold` is 20 px narrower because GitHub pads a floated image by 20 px |

## A new project

The maintainer creates the repo and says what it is for; the agent takes it from there.

1. **Name**: lowercase, one word, no dashes (`typetrain`). A name in another shape is asked about once: renaming later breaks links.
2. **About**: a line in `tools/repo-settings/repos.txt`, its header holds the rules: description under 50 characters with one hook, four to seven topics with the language first, home page boxes for only what exists. A new repo usually starts with `-` and gets `releases` or `deployments` with its first one.
3. **Settings**: merging that line applies it: the Repo settings workflow runs `apply.sh`. Its log says which home page boxes to tick; ticking them is the maintainer's click, there is no API.
4. **`.github/`**: nothing to copy, the issue forms and pull request template come from [nadludyna/.github](https://github.com/nadludyna/.github) as long as the project has none of its own. `release.yml` from `templates/` once there are releases.
5. **README** from `templates/project-readme.md`, in English.
6. **AGENTS.md** from `templates/project-agents.md`: Step 0 questions first, the result shown before it is committed. No `CLAUDE.md`: Claude Code reads `AGENTS.md` itself, and skips it when a `CLAUDE.md` is there.
7. **Preview**: add it to `PROJECTS` in `tools/social-preview/build.py`, render, upload in Settings → Social preview, keep a copy in the project's `docs/social-preview.png`.

A project the maintainer only keeps as it is gets the first steps it needs and nothing more. An existing project being tidied takes the same steps.

## Working in this repo

- **English is the base** of everything on GitHub: READMEs, docs, AGENTS.md, descriptions, release notes, issues, pull requests, commits, comments in code. Polish and Russian come in as inserts: a name (ТЯГА), a motto, a quote, a term from the domain, the product's own interface.
- **Ask about forks, not steps.** A clear task is done and shown, not announced. Ask only where there is a real choice (what to build, a design direction, a name for something new: a project, a feature, a mode) or before anything hard to undo (deleting, publishing, a release): once, with a recommendation. Rewording a label that is already there, so that it fits, is not a fork: do it and say so in the summary.
- The profile README is a minimal panel, readable at a glance by a recruiter and by a passer-by: rows of icon, name and a few words, no first person, no stories. The greeting, the header picture and the closing lines are centered. Everything else starts with a transparent gap from `assets/gap/`, whose width follows the screen and whose height sets the spacing. The gaps keep everything on one left edge, level with the header picture: an icon 22 px wide, then the words; no stepped indents. `heading` is for a section heading (then the # tile), `row` for a row, `fold` and `fold-icon` for a music genre, whose triangle stands in for the icon, `name` for a line of names inside it, level with the genre. A row that belongs to the one above has the arrow `part.svg` for its icon. Links are one row without icons. A line of names fits 258 px, so it stays on one line on a narrow phone. Rows of a section are one paragraph with `<br>`. Copy a neighboring row. No tables: GitHub's mobile app pins them to the left. Every row fits on one line on a phone. A project's words are its description from `repos.txt`, cut down to fit. Change what was asked, keep the rest of the wording as it is.
- A change to a template or a tool also changes what every project gets: say which projects it touches.
- **"Ask about forks" and "The agent merges its own work"** stand word for word in each project's AGENTS.md too, in a section "Shared with every nadludyna project" (from `templates/project-agents.md`): a cloud session sees only the project's repo, not this one. Change them here, in the template and in every project together; the weekly Repo settings run lists a project whose section differs in the drift issue.
- **The agent merges its own work.** Work goes through a pull request; once its checks are green and the diff, read again, does what was asked, the agent squash-merges it. Green CI shows nothing broke, not that the right thing was done: that re-read is the agent's job. Talk about the change in plain words, not by PR number.
