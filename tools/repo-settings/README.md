# Repo settings

The GitHub settings every nadludyna repo shares, and each one's About box, kept as code instead of
clicked by hand in five tabs per repo. The repos are listed in [`repos.txt`](repos.txt).

## How they are applied

By themselves. The [Repo settings](../../.github/workflows/repo-settings.yml) workflow runs
`apply.sh` on every change merged here, and every Monday to undo what was changed by hand. What
it can't set itself (a repo with no line in `repos.txt`, a home page box that no longer matches,
a failed call) goes into one issue, "Repo settings drift", which the next clean run closes.

A new project: add its line to `repos.txt` in a pull request. Merged, it is applied.

The same run checks the rules every project shares word for word: `shared-rules.sh` compares the
section "Shared with every nadludyna project" of each project's AGENTS.md, and the same rules in
this repo's AGENTS.md, with `templates/project-agents.md`. It changes nothing: a project whose
section differs, or has none, is listed in the drift issue (with the difference in the run's log),
and the fix is a pull request in that project. A repo without an AGENTS.md is only noted.

The workflow acts with the owner's token, the `REPO_SETTINGS_TOKEN` secret of this repo: a
fine-grained token (Settings → Developer settings → Fine-grained tokens), owner `nadludyna`,
**All repositories**, repository permissions **Administration: read and write**, **Contents:
read**, **Deployments: read**. It lasts up to a year; when it runs out, the drift issue says
so, and a new one goes into the same secret.

By hand, with the [GitHub CLI](https://cli.github.com) signed in as the owner and `jq`:

```sh
tools/repo-settings/apply.sh             # every repo in repos.txt
tools/repo-settings/apply.sh --dry-run   # only print what it would call
tools/repo-settings/shared-rules.sh      # compare every project's shared rules with the template
```

Running it twice changes nothing.
`protect-main.json` can also be imported by hand: Settings → Rules → Rulesets → New ruleset →
Import a ruleset.

## What it sets

| | |
|---|---|
| About | the description and topics from `repos.txt` |
| Merging | squash only; the commit takes the pull request's title and text; branches deleted after it; the "Update branch" button on |
| `protect-main` ruleset | created from `protect-main.json` where a repo has none: `main` only through a pull request (no approvals needed), never deleted or force-pushed, no one bypasses it. Where it exists, only squash is allowed, like the button; its other rules are kept as they are |
| Security | Dependabot alerts and security fixes; CodeQL's default setup where the repo has a language it reads |
| Clutter | no wiki, no projects tab |

## What it only prints

The "Include in the home page" boxes (Releases, Deployments, Packages, under the gear next to
About) have no API ([cli/cli#8755](https://github.com/cli/cli/issues/8755)). The script prints
which to tick for each repo, and reports as drift where `repos.txt` and the repo disagree:
releases that the file doesn't show, deployments it promises that aren't there. Packages are not checked: none of
the projects publishes any.

Per-repo rules stay in each ruleset and are not touched here: the required checks (`check` in
typetrain; `check` and `page` in tyaga) and typetrain's code scanning rule.
