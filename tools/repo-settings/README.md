# Repo settings

The GitHub settings every nadludyna repo shares, and each one's About box, kept as code instead of
clicked by hand in five tabs per repo. The repos are listed in [`repos.txt`](repos.txt).

## Apply them

Needs the [GitHub CLI](https://cli.github.com), signed in as the owner (`gh auth login`), and `jq`.

```sh
tools/repo-settings/apply.sh             # every repo in repos.txt
tools/repo-settings/apply.sh --dry-run   # only print what it would call
```

A new project: add its line to `repos.txt`, run it again. Running it twice changes nothing.
`protect-main.json` can also be imported by hand: Settings → Rules → Rulesets → New ruleset →
Import a ruleset.

## What it sets

| | |
|---|---|
| About | the description and topics from `repos.txt` |
| Merging | squash only; the commit takes the pull request's title and text; branches deleted after it; the "Update branch" button on |
| `protect-main` ruleset | created from `protect-main.json` where a repo has none: `main` only through a pull request (no approvals needed), never deleted or force-pushed, no one bypasses it. Where it exists, only squash is allowed, like the button; its other rules are kept as they are |
| Security | Dependabot alerts and security fixes; CodeQL's default setup |
| Clutter | no wiki, no projects tab |

## What it only prints

The "Include in the home page" boxes (Releases, Deployments, Packages, under the gear next to
About) have no API ([cli/cli#8755](https://github.com/cli/cli/issues/8755)). The script prints
which to tick for each repo, and says where `repos.txt` and the repo disagree: releases that the
file doesn't show, deployments it promises that aren't there. Packages are not checked: none of
the projects publishes any.

Per-repo rules stay in each ruleset and are not touched here: the required checks (`check` in
typetrain; `check` and `page` in tyaga) and typetrain's code scanning rule.
