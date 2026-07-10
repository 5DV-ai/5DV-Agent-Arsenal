#!/usr/bin/env bash
# Reverses Phase-1 migration using the undo log. Run it to roll everything back.
LOG="C:/Projects/Just_AGENTS/_5DV-MIGRATION-UNDO.log"
tac "$LOG" | grep -v '^#' | while IFS='|' read -r to from; do
  [ -z "$to" ] && continue
  if [ -e "$to" ]; then mkdir -p "$(dirname "$from")"; mv "$to" "$from" && echo "reverted: $to -> $from"; fi
done
