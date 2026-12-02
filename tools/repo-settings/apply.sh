#!/usr/bin/env bash
# The GitHub settings every project shares, applied with one command. Running it again changes
# nothing that is already right. `--dry-run` prints the calls instead of making them.
# The repos, their descriptions, topics and home page boxes come from repos.txt.
set -euo pipefail

OWNER=nadludyna
HERE="$(dirname "$0")"
RULESET="$HERE/protect-main.json"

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

# One failed call is reported and the rest still run.
call() {
  if $dry; then echo "gh api $*"; return; fi
  if ! out=$(gh api "$@" 2>&1); then
    echo "   failed: gh api $1 $2 ${3:-}: $out" >&2
    failed=1
  fi
}

# CodeQL's default setup refuses a repo with no language it reads (.github, say): a note, not a failure.
call_codeql() {
  if $dry; then echo "gh api $*"; return; fi
  out=$(gh api "$@" 2>&1) || echo "   note: no CodeQL default setup: $out"
}

trim() { local v="${1#"${1%%[![:space:]]*}"}"; echo "${v%"${v##*[![:space:]]}"}"; }

while IFS='|' read -r -u 3 repo home topics description; do
  repo=$(trim "$repo"); home=$(trim "$home"); topics=$(trim "$topics"); description=$(trim "$description")
  [[ -z $repo || $repo == \#* ]] && continue
  echo "== $repo"
  r="repos/$OWNER/$repo"
  if ! gh api "$r" --silent 2>/dev/null; then
    echo "   failed: $repo doesn't exist, or the token can't see it" >&2
    failed=1
    continue
  fi

  call -X PATCH "$r" "${REPO_SETTINGS[@]}" -f description="$description"
  call -X PUT "$r/topics" --input <(jq -n --arg t "$topics" '{names: ($t | split(","))}')

  # The home page boxes have no API: say what to tick, and where the file and the repo disagree.
  echo "   home page: tick ${home/-/nothing} (Settings → About → Include in the home page)"
  has_releases=$(gh api "$r/releases?per_page=1" --jq 'length > 0')
  has_deployments=$(gh api "$r/deployments?per_page=1" --jq 'length > 0')
  [[ $has_releases == true && $home != *releases* ]] && echo "   drift: $repo has releases; add them to its home page in repos.txt and tick the box"
  [[ $has_releases == false && $home == *releases* ]] && echo "   drift: $repo has no releases, but repos.txt shows them on its home page"
  [[ $has_deployments == true && $home != *deployments* ]] && echo "   drift: $repo has deployments; add them to its home page in repos.txt and tick the box"
  [[ $has_deployments == false && $home == *deployments* ]] && echo "   drift: $repo has no deployments, but repos.txt shows them on its home page"

  # Dependabot's security fixes need its alerts on first.
  call -X PUT "$r/vulnerability-alerts"
  call -X PUT "$r/automated-security-fixes"

  call_codeql -X PATCH "$r/code-scanning/default-setup" -f state=configured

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
done 3< "$HERE/repos.txt"

# Every repo of the owner has its line in repos.txt; forks and archived ones don't need one.
listed=$(grep -vE '^[[:space:]]*(#|$)' "$HERE/repos.txt" | cut -d'|' -f1 | tr -d ' ')
if owned=$(gh api "users/$OWNER/repos?per_page=100&type=owner" --jq '.[] | select((.fork or .archived) | not) | .name' 2>/dev/null); then
  for name in $owned; do
    grep -qx -- "$name" <<< "$listed" || echo "   drift: $name has no line in repos.txt"
  done
fi
exit $failed
