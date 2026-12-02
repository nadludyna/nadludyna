#!/usr/bin/env bash
# The GitHub settings every project shares, applied with one command. Running it again changes
# nothing that is already right. `--dry-run` prints the calls instead of making them.
set -euo pipefail

OWNER=nadludyna
RULESET="$(dirname "$0")/protect-main.json"
REPOS=(nadludyna typeTrain tyaga top10gier)

# One topic, one pull request, one commit on main, carrying the pull request's own title and text.
REPO_SETTINGS=(
  -F allow_squash_merge=true
  -F allow_merge_commit=false
  -F allow_rebase_merge=false
  -f squash_merge_commit_title=PR_TITLE
  -f squash_merge_commit_message=PR_BODY
  -F allow_update_branch=true
  -F delete_branch_on_merge=true
  -F has_wiki=false
  -F has_projects=false
)

dry=false
[[ ${1:-} == --dry-run ]] && dry=true
failed=0

# One failed call (CodeQL finding no language it reads, say) is reported and the rest still run.
call() {
  if $dry; then echo "gh api $*"; return; fi
  if ! out=$(gh api "$@" 2>&1); then
    echo "   failed: gh api $1 $2 ${3:-}: $out" >&2
    failed=1
  fi
}

for repo in "${REPOS[@]}"; do
  echo "== $repo"
  r="repos/$OWNER/$repo"

  call -X PATCH "$r" "${REPO_SETTINGS[@]}"

  # Dependabot's security fixes need its alerts on first.
  call -X PUT "$r/vulnerability-alerts"
  call -X PUT "$r/automated-security-fixes"

  call -X PATCH "$r/code-scanning/default-setup" -f state=configured

  # The ruleset on main allows only squash too, so the button and the rule agree.
  id=$(gh api "$r/rulesets" --jq '.[] | select(.name == "protect-main") | .id')
  # A repo without one gets the ruleset every project starts with.
  if [[ -z $id ]]; then
    call -X POST "$r/rulesets" --input "$RULESET"
    continue
  fi
  ruleset=$(gh api "$r/rulesets/$id" --jq '{name, target, enforcement, conditions, bypass_actors,
    rules: [.rules[] | if .type == "pull_request" then .parameters.allowed_merge_methods = ["squash"] else . end]}')
  if $dry; then
    echo "gh api -X PUT $r/rulesets/$id --input - <<< $ruleset"
  elif ! out=$(gh api -X PUT "$r/rulesets/$id" --input - <<< "$ruleset" 2>&1); then
    echo "   failed: the ruleset: $out" >&2
    failed=1
  fi
done
exit $failed
