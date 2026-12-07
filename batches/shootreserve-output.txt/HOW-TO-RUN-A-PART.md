# How to run a part: head-to-head, 288 games, SHOOT THEN RESERVE MOVE on (side A) v off (side B); best-priced move on and hunt on the list off for BOTH sides; new turn and simple pricing on BOTH sides, his answer by points ON both (2026-12-02)

Owner: the thread "Test the planner against simple pricing" (Opus). 48 parts, numbers 1 to 48. The batch is 96 rounds of 3 games (`rounds.txt`: round,
new side, three pairs, the switches). **Your part plays TWO rounds, one after another: N and N+48** (part 7: rounds 7 and 55): the same
three pairs, first with side A (shoot then Reserve Move on) as Mine, then as Opponent. In each round the three games play side by side in your container.
Build: the commit in `build.txt` on branch `claude/project-thread-nx347l` (NOT main; the run script fetches it and exports OWWT_NEW_TURN itself). Touch only your own `part-<N>` folder and your own two
`round-<R>` folders. No commits, no add-sim-replays: the owner does that.

In YOUR container run only this batch. If your container ran another batch before, that is fine: the run script discards changed tracked
files, checks out this build itself (detached) and plays in its own folders `~/owwt-sim/sr-<side>-<build>-r<R>`; do not reuse or delete
another batch's folder. Make sure nothing else is running first (`pgrep -af "[s]imulate-local.sh --opponent"` empty; if one is, wait until it ends).

## GATE: wait for the file `go`

Do the set-up now; start the games only when `/mnt/project-files/shootreserve-288-2026-12-07/go` exists. If `STOP` exists
instead, read it. A Bash `run_in_background` waiter (timeout 7200000) is fine:

    while [ ! -f /mnt/project-files/shootreserve-288-2026-12-07/go ]; do [ -f /mnt/project-files/shootreserve-288-2026-12-07/STOP ] && { echo STOP; exit 1; }; sleep 30; done; echo GO

## Set-up (now)

If a git or download step fails with a proxy error (403/407, connection reset), wait a minute and try again; the run script
retries its own network steps 5 times. If it still fails, say so in your thread and stop.

    cd /home/user && [ -d WarhammerOldWorldSimulator ] || git clone https://github.com/MortenFISHBACK/WarhammerOldWorldSimulator.git
    cd /home/user/WarhammerOldWorldSimulator && git fetch -q origin claude/project-thread-nx347l

## Run (after `go`) - DETACHED, so it survives your shell

    setsid nohup bash /mnt/project-files/shootreserve-288-2026-12-07/run-part.sh <N> >> ~/sr-part.log 2>&1 < /dev/null &

`<N>` is your part number only (part 7: `run-part.sh 7`). The script installs .NET 10 if needed, checks out the build, builds, and for
each of your two rounds plays the 3 games side by side, and every 3 minutes writes `round-<R>/batch.tgz` here (plus `round-<R>/count.txt`).
When a round has all 3 games it creates `round-<R>/done` and goes on to the next. After the second it creates `part-<N>/done` and prints
PART DONE (or PART NOT COMPLETE with the rounds missing: run the line again). On a set-up fault it writes `part-<N>/error.txt`: say so
and stop, fix nothing.

## KEEP YOUR CONTAINER AWAKE

Right after starting (or restarting) the run, ALSO start this waiter with the Bash tool's `run_in_background` (timeout 7200000).
Put your number in BOTH places (part 7: `part-7` and `run-part.sh 7`); the square brackets stay as written:

    P=/mnt/project-files/shootreserve-288-2026-12-07/part-<N>; while [ ! -f $P/done ]; do [ -f $P/error.txt ] && { cat $P/error.txt; exit 2; }; pgrep -f "[r]un-part.sh <N>\$" >/dev/null || pgrep -f "[s]imulate-local.sh --opponent" >/dev/null || { echo DIED; exit 1; }; sleep 60; done; echo DONE

When it ends: DIED = run the run line again (it resumes; finished rounds and games are skipped) and a new waiter; DONE = report;
timeout = start the waiter again. "Another simulation is running in this container" with nothing running:
`dotnet build-server shutdown; pkill -f MSBuild.dll`, run again. Check it is alive with `pgrep -af "[s]imulate-local.sh --opponent"`
and `tail ~/sr-part.log`.

## Check after the first game

The round's `rules-off.txt` (`~/owwt-sim/sr-<side>-<build>-r<R>/data/measurements/sr-<side>-<build>-r<R>/`, or the `out` folder's)
names 131 rules: 129 plus hunt-on-the-list for both sides, plus shoot-then-reserve-move for side B only (@opponent in rounds 1-48, @mine in rounds 49-96). The first log line of the round in `~/sr-part.log` says "new turn both"
in both rounds. Put one line in your thread: the count of names and the new-turn side you saw.

## Report

The owner goes by the `done` files. When `part-<N>/done` exists: reply in your thread with the last line of `~/sr-part.log`, then stop.
Do not delete ~/owwt-sim. A game that crashed or hit the time limit: name it in your reply.
