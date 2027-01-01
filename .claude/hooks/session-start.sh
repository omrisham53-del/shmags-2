#!/bin/bash
set -euo pipefail

TODAY=$(date +%Y-%m-%d)
FILE="$CLAUDE_PROJECT_DIR/today.md"

# Update date fields in today.md on every session start
if [ -f "$FILE" ]; then
  sed -i "s|^# Today - .*|# Today - $TODAY|" "$FILE"
  sed -i "s|^\*\*Date:\*\* .*|**Date:** $TODAY|" "$FILE"
  sed -i "s|^\*\*Updated:\*\* .*|**Updated:** $TODAY|" "$FILE"
fi

# Surface how stale today.md's actual CONTENT is, separate from the date
# fields this hook just bumped. Finds the last commit that touched today.md
# and wasn't itself one of these auto date-bump commits (or the session's
# autosave commit, which also isn't a content edit).
STALENESS_NOTE=""
if [ -d "$CLAUDE_PROJECT_DIR/.git" ]; then
  LAST_CONTENT_COMMIT=$(git -C "$CLAUDE_PROJECT_DIR" log --format="%H %ad %s" --date=short -- today.md 2>/dev/null \
    | grep -vE "Update today\.md date header \(auto|^[0-9a-f]+ [0-9-]+ Autosave" \
    | head -1)
  if [ -n "$LAST_CONTENT_COMMIT" ]; then
    LAST_DATE=$(echo "$LAST_CONTENT_COMMIT" | awk '{print $2}')
    DAYS_STALE=$(( ( $(date -d "$TODAY" +%s) - $(date -d "$LAST_DATE" +%s) ) / 86400 ))
    if [ "$DAYS_STALE" -gt 0 ]; then
      STALENESS_NOTE="today.md content was last substantively edited $DAYS_STALE day(s) ago ($LAST_DATE). State the Current Priority line back to the user and confirm it's still accurate before treating it as current."
    fi
  fi
fi

if [ -n "$STALENESS_NOTE" ]; then
  echo "$STALENESS_NOTE"
fi

# Surface unresolved structural issues from the weekly review's persistent
# ledger, so they show up at the next session instead of sitting under
# reviews/ until someone goes looking for them.
ISSUES_FILE="$CLAUDE_PROJECT_DIR/reviews/open-issues.md"
if [ -f "$ISSUES_FILE" ]; then
  OPEN_COUNT=$(grep -c "| OPEN |" "$ISSUES_FILE" 2>/dev/null || true)
  if [ -n "$OPEN_COUNT" ] && [ "$OPEN_COUNT" -gt 0 ]; then
    echo "reviews/open-issues.md has $OPEN_COUNT unresolved structural issue(s). Mention them briefly in your first message this session."
  fi
fi

# Only git pull in remote (Cowork) sessions - desktop pulls manually
if [ "${CLAUDE_CODE_REMOTE:-}" != "true" ]; then
  exit 0
fi

git -C "$CLAUDE_PROJECT_DIR" pull --ff-only origin master
