#!/usr/bin/env bash
# The human-in-the-loop experiment loop.
#   ./loop.sh status    show best model + NEXT.md status
#   ./loop.sh brief     Gemini briefing + options (uses `gemini` CLI if installed; otherwise use Antigravity chat)
#   ./loop.sh execute   Claude runs NEXT.md once (only if Status: APPROVED)
#   ./loop.sh watch     keep going: wait for APPROVED -> Claude executes -> Gemini briefs -> wait ... until 17:15 IST
set -euo pipefail
cd "$(dirname "$0")"

LAST_START=1715            # no new experiment after this (IST, HHMM)
MAX_ITERATIONS=${MAX_ITERATIONS:-8}
CLAUDE_TOOLS="Read,Write,Edit,Glob,Grep,Bash(python:*),Bash(source:*),Bash(modal:*),Bash(hf:*),Bash(jl:*),Bash(jarvislabs/train.sh:*),Bash(ls:*),Bash(cat:*),Bash(head:*),Bash(tail:*),Bash(wc:*),Bash(mkdir:*),Bash(date:*)"

now_ist() { TZ=Asia/Kolkata date +%H%M; }
next_status() { grep -m1 '^Status:' NEXT.md | sed 's/^Status: *//'; }

status() {
  echo "== $(TZ=Asia/Kolkata date '+%a %H:%M IST')"
  sed -n '/## Best model so far/,/## Credits used/p' STATUS.md | head -20
  echo "== NEXT.md: $(next_status)"
}

brief() {
  if command -v gemini >/dev/null 2>&1; then
    gemini -p "$(cat prompts/gemini_brief.md)"
  else
    echo "Gemini CLI not installed. In Antigravity (opened on this folder), paste:"
    echo "-----"; cat prompts/gemini_brief.md; echo "-----"
  fi
}

execute() {
  case "$(next_status)" in
    APPROVED*) ;;
    *) echo "NEXT.md is '$(next_status)', not APPROVED. Nothing to do."; return 1 ;;
  esac
  if [ "$(now_ist)" -gt "$LAST_START" ]; then
    echo "It is after ${LAST_START} IST: no new experiments. Submit the best model."; return 1
  fi
  claude -p "$(cat prompts/claude_execute.md)" --permission-mode acceptEdits --allowedTools "$CLAUDE_TOOLS"
}

watch() {
  local i=0
  while [ "$i" -lt "$MAX_ITERATIONS" ] && [ "$(now_ist)" -le "$LAST_START" ]; do
    echo "Waiting for NEXT.md to be APPROVED (Arush edits it, after discussing with Gemini)..."
    until [[ "$(next_status)" == APPROVED* ]]; do sleep 30; done
    execute || break
    i=$((i + 1))
    brief
  done
  echo "Loop finished after $i iteration(s). $(status)"
}

case "${1:-status}" in
  status) status ;;
  brief) brief ;;
  execute) execute ;;
  watch) watch ;;
  *) echo "usage: $0 {status|brief|execute|watch}"; exit 2 ;;
esac
