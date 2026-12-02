# nadludyna

The GitHub profile, and the shared kit for every project under `nadludyna/*`: templates, repo
settings kept as code, social previews. Work in another nadludyna repo starts here whenever it
touches its README, AGENTS.md, `.github/` templates, release notes, topics, description, settings
or preview picture.

## What lives here

| | |
|---|---|
| `README.md` | the profile page; "### // Name" headings, sections split by `---`, badges flat-square on `#101510` |
| `templates/project-readme.md` | the README layout for a project; copy it, fill the CAPS, drop what doesn't apply |
| `templates/project-agents.md` | the AGENTS.md template; its Step 0 questions are asked first and answered by the maintainer |
| `templates/github/` | the project's `.github/`: issue forms, the pull request template, `release.yml` for generated notes |
| `templates/release-notes.md` | the shape of hand-written release notes, `.github/release-notes/vX.Y.Z.md` |
| `tools/repo-settings/` | `repos.txt` holds every repo's description, topics and home page boxes; `apply.sh` sets them with merging, the `protect-main` ruleset, security and clutter |
| `tools/social-preview/` | the 1280×640 preview pictures from one template; a project adds its entry to `PROJECTS` in `build.py` |
| `assets/icons/` | the profile's SVG icons |

## A new project

The maintainer creates the repo and says what it is for; the agent takes it from there.

1. **Name**: lowercase, one word, no dashes (`typetrain`). A name in another shape is asked about once: renaming later breaks links.
2. **About**: a line in `tools/repo-settings/repos.txt`, its header holds the rules: description under 50 characters with one hook, four to seven topics with the language first, home page boxes for only what exists. A new repo usually starts with `-` and gets `releases` or `deployments` with its first one.
3. **Settings**: `tools/repo-settings/apply.sh --dry-run`, then for real. It runs from the maintainer's machine (this session's proxy refuses settings writes): hand over the command and the home page boxes it prints.
4. **`.github/`** from `templates/github/`: the issue forms and pull request template always; `release.yml` once there are releases. The labels they use (`bug`, `enhancement`, `dependencies`) are GitHub's defaults.
5. **README** from `templates/project-readme.md`, in English.
6. **AGENTS.md** from `templates/project-agents.md`: Step 0 questions first, the result shown before it is committed. `CLAUDE.md` is one line, `@AGENTS.md`.
7. **Preview**: add it to `PROJECTS` in `tools/social-preview/build.py`, render, upload in Settings → Social preview, keep a copy in the project's `docs/social-preview.png`.

A project the maintainer only keeps as it is gets the first steps it needs and nothing more. An existing project being tidied takes the same steps.

## Working in this repo

- **English is the base** of everything on GitHub: READMEs, docs, AGENTS.md, descriptions, release notes, issues, pull requests, commits, comments in code. Polish and Russian come in as inserts: a name (ТЯГА), a motto, a quote, a term from the domain, the product's own interface.
- **Ask about forks, not steps.** A clear task is done and shown, not announced. Ask only where there is a real choice (what to build, a name, a design direction) or before anything hard to undo (deleting, publishing, a release): once, with a recommendation.
- The profile README is written in the maintainer's own voice. Change what was asked, keep the rest of the wording as it is.
- A change to a template or a tool also changes what every project gets: say which projects it touches.
- **The agent merges its own work.** Work goes through a pull request; once its checks are green and the diff, read again, does what was asked, the agent squash-merges it. Green CI shows nothing broke, not that the right thing was done: that re-read is the agent's job. Talk about the change in plain words, not by PR number.
