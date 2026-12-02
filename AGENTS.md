# nadludyna

The GitHub profile, and the shared kit for every project under `nadludyna/*`: templates, repo
settings kept as code, social previews. Work in another nadludyna repo starts here whenever it
touches its README, AGENTS.md, topics, description, settings or preview picture.

## What lives here

| | |
|---|---|
| `README.md` | the profile page; "### // Name" headings, sections split by `---`, badges flat-square on `#101510` |
| `templates/project-readme.md` | the README layout for a project; copy it, fill the CAPS, drop what doesn't apply |
| `templates/project-agents.md` | the AGENTS.md template; its Step 0 questions are asked first and answered by the maintainer |
| `tools/repo-settings/` | `apply.sh` sets merging, the `protect-main` ruleset, security and clutter for every repo in `REPOS` |
| `tools/social-preview/` | the 1280×640 preview pictures from one template; a project adds its entry to `PROJECTS` in `build.py` |
| `assets/icons/` | the profile's SVG icons |

## A project, new or tidied

1. **README** from `templates/project-readme.md`, in English.
2. **AGENTS.md** from `templates/project-agents.md`: Step 0 questions first, the result shown before it is committed. `CLAUDE.md` is one line, `@AGENTS.md`.
3. **Description** in one shape: `Name: what it does, in one line. A second sentence.`
4. **Topics**: four to seven, the main language first (`go`), then only what the project really is. No piles of synonyms.
5. **Settings**: add the repo to `REPOS` in `tools/repo-settings/apply.sh`, run it (`--dry-run` first).
6. **Preview**: add it to `PROJECTS` in `tools/social-preview/build.py`, render, upload in Settings → Social preview, keep a copy in the project's `docs/social-preview.png`.

A project the maintainer only keeps as it is gets the first steps it needs and nothing more.

## Working in this repo

- **Ask about forks, not steps.** A clear task is done and shown, not announced. Ask only where there is a real choice (what to build, a name, a design direction) or before anything hard to undo (deleting, publishing, a release): once, with a recommendation.
- The profile README is written in the maintainer's own voice. Change what was asked, keep the rest of the wording as it is.
- A change to a template or a tool also changes what every project gets: say which projects it touches.
- **The agent merges its own work.** Work goes through a pull request; once its checks are green and the diff, read again, does what was asked, the agent squash-merges it. Green CI shows nothing broke, not that the right thing was done: that re-read is the agent's job. Talk about the change in plain words, not by PR number.
