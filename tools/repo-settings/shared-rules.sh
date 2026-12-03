#!/usr/bin/env bash
# The rules every project shares word for word: the section "Shared with every nadludyna project"
# of templates/project-agents.md is the source. Each project's AGENTS.md has the same section, and
# this repo's AGENTS.md the same rules; what differs is reported as drift. It only reads.
set -euo pipefail

OWNER=nadludyna
HERE="$(dirname "$0")"
ROOT="$HERE/../.."
TITLE="Shared with every nadludyna project"

# section prints what stands under the heading that names TITLE, at any level, up to the next
# heading, without blank lines at either end.
section() {
  tr -d '\r' | awk -v t="$TITLE" '
    /^#+ / { if (on) exit; if (index($0, t)) { on = 1; next } }
    on { lines[n++] = $0 }
    END {
      s = 0; while (s < n && lines[s] == "") s++
      e = n - 1; while (e >= s && lines[e] == "") e--
      for (i = s; i <= e; i++) print lines[i]
    }'
}

failed=0
shared=$(section < "$ROOT/templates/project-agents.md")
if [[ -z $shared ]]; then
  echo "   failed: templates/project-agents.md has no section \"$TITLE\"" >&2
  exit 1
fi

echo "== nadludyna (AGENTS.md here)"
while IFS= read -r rule; do
  [[ $rule == "- **"* ]] || continue
  grep -qxF -- "$rule" "$ROOT/AGENTS.md" ||
    echo "   drift: this repo's AGENTS.md words the rule \"$(sed -E 's/^- \*\*([^*]+)\*\*.*/\1/' <<< "$rule")\" differently from templates/project-agents.md"
done <<< "$shared"

while IFS='|' read -r -u 3 repo _; do
  repo=$(tr -d '[:space:]' <<< "$repo")
  [[ -z $repo || $repo == \#* || $repo == "$OWNER" || $repo == .* ]] && continue
  echo "== $repo"
  if ! agents=$(gh api "repos/$OWNER/$repo/contents/AGENTS.md" -H "Accept: application/vnd.github.raw" 2>&1); then
    if [[ $agents == *"Not Found"* ]]; then
      echo "   note: $repo has no AGENTS.md"
    else
      echo "   failed: reading $repo's AGENTS.md: $agents" >&2
      failed=1
    fi
    continue
  fi
  theirs=$(section <<< "$agents")
  if [[ -z $theirs ]]; then
    echo "   drift: $repo's AGENTS.md has no section \"$TITLE\": copy it from templates/project-agents.md"
  elif [[ $theirs != "$shared" ]]; then
    echo "   drift: $repo's AGENTS.md has the section \"$TITLE\" worded differently from templates/project-agents.md"
    diff <(echo "$shared") <(echo "$theirs") | sed 's/^/     /' || true
  fi
done 3< "$HERE/repos.txt"
exit $failed
