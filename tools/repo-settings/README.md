# Repo settings

The GitHub settings that [typeTrain](https://github.com/nadludyna/typeTrain),
[ТЯГА](https://github.com/nadludyna/tyaga), [TOP 10 GIER](https://github.com/nadludyna/top10gier)
and this profile share, kept as code instead of clicked by hand in five tabs per repo.

## Apply them

Needs the [GitHub CLI](https://cli.github.com), signed in as the owner (`gh auth login`).

```sh
tools/repo-settings/apply.sh             # every repo in REPOS
tools/repo-settings/apply.sh --dry-run   # only print what it would call
```

A new project: add its name to `REPOS`, run it again. Running it twice changes nothing.

## What it sets

| | |
|---|---|
| Merging | squash only; the commit takes the pull request's title and text; branches deleted after it; the "Update branch" button on |
| `protect-main` ruleset | allows squash only, like the button; its other rules are kept as they are |
| Security | Dependabot alerts and security fixes; CodeQL's default setup |
| Clutter | no wiki, no projects tab |

Per-repo rules stay in each ruleset and are not touched here: the required checks (`check` in
typeTrain; `check` and `page` in ТЯГА) and typeTrain's code scanning rule.
