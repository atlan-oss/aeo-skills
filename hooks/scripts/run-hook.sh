#!/usr/bin/env bash
# Runs one AEO Skills hook. Any failure stays quiet, so a hook never gets in the user's way.
set +e
root=$(cd -P "$(dirname "${BASH_SOURCE[0]}")/../.." 2>/dev/null && pwd -P)
quiet() { printf '%s\n' '{"continue":true}'; exit 0; }
case "${1-}" in start|auto|guard) ;; *) quiet ;; esac
command -v python3 >/dev/null 2>&1 || quiet
out=$(python3 "$root/scripts/aeo.py" hook "$1" 2>/dev/null)
[ -n "$out" ] || quiet
printf '%s\n' "$out"
