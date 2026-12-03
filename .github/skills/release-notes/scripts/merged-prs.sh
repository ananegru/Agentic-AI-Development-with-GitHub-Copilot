#!/usr/bin/env bash
# Lists merged PRs as "#<num> <title> (@author) [labels]" for the release-notes skill.
# Usage: merged-prs.sh [YYYY-MM-DD]   (defaults to 14 days ago)
set -euo pipefail
since="${1:-}"
if [ -z "$since" ]; then
  since="$(date -u -v-14d +%Y-%m-%d 2>/dev/null || date -u -d '14 days ago' +%Y-%m-%d)"
fi
gh pr list --state merged --search "merged:>=$since" --limit 100 \
  --json number,title,author,labels \
  --jq '.[] | "#\(.number) \(.title) (@\(.author.login)) [\([.labels[].name] | join(", "))]"'
