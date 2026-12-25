#!/bin/bash
# One part of the 288-game HEAD-TO-HEAD of 2026-12-22: NEW OPPONENT design B (side A, OWWT_NEW_OPPONENT on side A's side) v BASELINE (side B), new turn and simple pricing on BOTH sides (the 64-name off list),
# static-static, branch claude/project-thread-o2wh81 at build.txt. The 144 pairs of danger-h2h-2026-11-20, seed 1, scenario mix, both ways = 96 rounds of 3.
# Part N (1-48) plays its two rounds one after another: N (side A is Mine) and N+48 (the same pairs, side A is Opponent).
# Usage, DETACHED:  setsid nohup bash /mnt/project-files/newopp8-288-2026-12-24/run-part.sh <N> >> ~/n8-part.log 2>&1 < /dev/null &
# Resumable: run the same line again after a stop or container restart (finished rounds and games are skipped).
set -uo pipefail
net() { local i; for i in 1 2 3 4 5; do "$@" && return 0; echo "network step failed (try $i): $*"; sleep $((i*20)); done; return 1; }
N="$1"
D=/mnt/project-files/newopp8-288-2026-12-24
[ -f "$D/STOP" ] && { cat "$D/STOP"; exit 7; }
[ -f "$D/go" ] || { echo "no go file yet: wait"; exit 4; }
case "$N" in ''|*[!0-9]*) echo "N must be 1-48"; exit 2 ;; esac
[ "$N" -ge 1 ] && [ "$N" -le 48 ] || { echo "N must be 1-48"; exit 2; }
SHA=$(awk '{print $1; exit}' "$D/build.txt"); S8=${SHA:0:8}; S7=${SHA:0:7}
REPO="${REPO:-$HOME/WarhammerOldWorldSimulator}"; [ -d "$REPO" ] || REPO=/home/user/WarhammerOldWorldSimulator
P="$D/part-$N"; mkdir -p "$P"; rm -f "$P/error.txt"
[ -f "$P/local" ] && [ -z "${OWWT_LOCAL_PART:-}" ] && { echo "part $N is played in the owner's container: nothing to do here"; touch "$P/skipped-here"; exit 0; }
/usr/local/share/dotnet/dotnet --list-sdks 2>/dev/null | grep -q '^10\.' || { net curl -sSL https://dot.net/v1/dotnet-install.sh -o /tmp/di.sh && net bash /tmp/di.sh --version 10.0.100 --install-dir /usr/local/share/dotnet > /tmp/di.log 2>&1; }
export DOTNET_ROOT=/usr/local/share/dotnet PATH=/usr/local/share/dotnet:$PATH
export OWWT_Q625=on   # newopp8 (Q656): his order for equal spots on for the new opponent (NearestObjectiveOrEnemy); read only by the new opponent
dotnet --list-sdks | grep -q '^10\.' || { echo ".NET 10 SDK not installed (see /tmp/di.log)" | tee "$P/error.txt"; exit 1; }
if [ "$(git -C "$REPO" rev-parse --short=8 HEAD)" != "$S8" ]; then
  git -C "$REPO" cat-file -e "$SHA^{commit}" 2>/dev/null || net git -C "$REPO" fetch -q origin claude/project-thread-o2wh81
  git -C "$REPO" checkout -q -- . 2>/dev/null; git -C "$REPO" checkout -q -f --detach "$SHA" || { echo "cannot check out $SHA" | tee "$P/error.txt"; exit 3; }
fi
[ "$(git -C "$REPO" rev-parse --short=8 HEAD)" = "$S8" ] || { echo "repo is not at $S8" | tee "$P/error.txt"; exit 3; }

MISSING=""
for R in $N $((N+48)); do
  [ -f "$D/STOP" ] && { echo "STOP file: stopping before round $R"; exit 7; }
  OUT="$D/round-$R"; [ -f "$OUT/done" ] && { echo "round $R already done; skipped."; continue; }
  SEED=1; ARM=$(awk -v r="$R" '$1==r {print $2; exit}' "$D/rounds.txt"); PAIRS=$(awk -v r="$R" '$1==r {print $3; exit}' "$D/rounds.txt"); OFF=$(awk -v r="$R" '$1==r {print $4; exit}' "$D/rounds.txt")
  [ -n "$PAIRS" ] && [ -n "$OFF" ] || { echo "round $R not in rounds.txt" | tee "$P/error.txt"; exit 2; }
  B="n8-$ARM-$S7-r$R"; case "$ARM" in mine) NEWTURN=both; NEWOPP=mine ;; opp) NEWTURN=both; NEWOPP=opponent ;; *) echo "round $R: side $ARM unknown" | tee "$P/error.txt"; exit 2 ;; esac; W="$HOME/owwt-sim/$B"; BD="$W/data/measurements/$B"
  mkdir -p "$OUT" "$W"
  echo "$(date -u +%H:%M) part $N: round $R ($ARM, new turn $NEWTURN, $PAIRS, off: $OFF) begins"
  if [ ! -d "$W/data/.git" ]; then
    net sh -c 'rm -rf "$1"; git clone -q --filter=blob:none --no-checkout --depth 1 --branch simulation-data "$2" "$1"' _ "$W/data" "$(git -C "$REPO" remote get-url origin)" || { echo "clone of simulation-data failed 5 times (network/proxy): say so in your thread" | tee "$P/error.txt"; exit 5; }
    git -C "$W/data" sparse-checkout set --no-cone '/README.md' '/batches/*/lessons.jsonl' '/batches/*/units.jsonl' "/measurements/$B/"
    net git -C "$W/data" checkout -q simulation-data || { echo "simulation-data checkout failed 5 times (network/proxy): say so in your thread" | tee "$P/error.txt"; exit 5; }
  fi
  pack() { [ -d "$BD" ] || return; tar czf "$W/batch.tgz.tmp" -C "$W/data/measurements" "$B" 2>/dev/null && cp "$W/batch.tgz.tmp" "$OUT/batch.tgz.tmp" && mv -f "$OUT/batch.tgz.tmp" "$OUT/batch.tgz"
    n=$(ls -d "$BD"/parts/*/done 2>/dev/null | wc -l); echo "$(date -u +%H:%M) round $R $n/3" > "$OUT/count.txt"; }
  ( while sleep 180; do pack; done ) &
  COPIER=$!
  if pgrep -f "[s]imulate-local.sh --opponent" >/dev/null; then
    echo "$(date -u +%H:%M) simulate-local already running: packing only until it ends"
    while pgrep -f "[s]imulate-local.sh --opponent" >/dev/null; do sleep 30; done
  else
    ( cd "$REPO" && export OWWT_NEW_TURN="$NEWTURN" OWWT_NEW_OPPONENT="$NEWOPP" OWWT_Q625=on && scripts/simulate-local.sh --opponent static-static --pairs "$PAIRS" --seeds "$SEED" --scenarios mix \
        --rules-off "$OFF" --keep-as measurement --batch "$B" --look-for "$D/look-for.md" )
  fi
  kill $COPIER 2>/dev/null
  pack
  n=$(ls -d "$BD"/parts/*/done 2>/dev/null | wc -l)
  echo "$(date -u +%H:%M) part $N round $R $n/3" >> "$D/counts.log"
  if [ "$n" -ge 3 ] && tar tzf "$OUT/batch.tgz" | grep -c 'game-.*\.log\.jsonl' | grep -qx 3 && [ "$(tar tzf "$OUT/batch.tgz" | grep -c 'records\.db$')" -ge 3 ]; then
    touch "$OUT/done"; echo "ROUND $R DONE"
  else echo "ROUND $R NOT COMPLETE ($n/3)"; MISSING="$MISSING $R"; fi
done
if [ -z "$MISSING" ]; then touch "$P/done"; echo "PART DONE"; else echo "PART NOT COMPLETE (rounds$MISSING): run the same line again"; fi
