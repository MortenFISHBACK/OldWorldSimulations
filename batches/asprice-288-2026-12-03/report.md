# Move made as priced (step back and turn first), on against off: 288 games

**Verdict: the fix does what it is for, and the score does not change beyond the noise.** With the fix on, side A scored **-34 ±36 VP a game** against the same build with it off. That is under 1 standard error.

- **Moves not made as priced fell by about 330:** 516 NOT AS PRICED lines on side A against 848 on side B.
- **It works where it was aimed.** Step backs not made fell from 112 to 22. Turn-then-move to a side not made fell from 232 to 76. Straight moves and wheels hardly changed (see the table).
- **Hunts that led to the charge they were for:** 469 on side A against 412 on side B.
- Side A won 138 games and lost 150. Pairs better / worse / even: 62 / 62 / 20.

## Set-up

- **Build:** 3d856ca6 (branch claude/project-thread-9mi26b-jobs) = main 8fee9c33 + the fix + a sim-only switch (job-manoeuvres). The full suite on this head passed: 18,345 passed, 0 failed (fix thread).
- **Both sides:** the new turn, simple pricing (the 64-name list), as main.
- **Side B:** job-manoeuvres off, so its hunt and set-up step backs and turns go over as plain moves, as on main. This is the only difference between the sides.
- **Rules off:** 130 a round: 129 for both sides plus JOB MANOEUVRES for side B only (@Opponent in rounds 1-48, @Mine in rounds 49-96).
- **Checked for every round by script:** all 96 passed (check_rounds.py: commit 3d856ca6, 3 games, the switch on side B only, new-turn rows from both sides in every game). A second script (manoeuvre_sides.py) found 151 hunt or set-up moves made as the game's own step back or turn first on side A and **none on side B**.
- **Games:** the same 144 pairs, seats and seeds as earlier batches. All 288 games ended at turn 6.
- **Run time:** 04:05 to 04:21 UTC on 12-06 for rounds 1-95; round 96 played in my container 08:49 to about 09:05 after it restarted.

## Margin

| | VP a game |
|---|---|
| Fix on (A) against off (B) | **-34 ±36** |
| Pairs better / worse / even | 62 / 62 / 20 |
| Games won by A / lost | 138 / 150 |

| VP a game, by kind | A (on) | B (off) | A - B |
|---|---|---|---|
| Kills | 689 | 704 | -15 |
| Objectives | 571 | 590 | -19 |
| General and Battle Standard | 39 | 38 | +1 |

## Moves not made as priced, by kind

The kind is read from where the unit stood and the spot and facing its job priced (the fix thread's own method).

| Job | Move as priced | A priced | A not made | B priced | B not made |
|---|---|---|---|---|---|
| Hunt | straight ahead | 738 | 170 | 729 | 178 |
| Hunt | wheel | 661 | 145 | 686 | 187 |
| Hunt | **turn then move to a side** | 337 | **76** | 373 | **232** |
| Hunt | **step back** | 152 | **22** | 147 | **112** |
| Hunt | behind, facing changed | 107 | 21 | 101 | 41 |
| Set up | straight ahead | 110 | 17 | 106 | 13 |
| Set up | wheel | 51 | 11 | 48 | 11 |
| Set up | step back | 20 | 8 | 20 | 11 |
| Set up | turn then move to a side | 18 | 2 | 17 | 7 |
| All (including stays and start not found) | | 2,305 | 487 | 2,345 | 824 |

All NOT AS PRICED lines, any job: A 516, B 848.

## Why a move ended short (MOVE SHORT WHY rows)

A row may name two causes.

| Cause | A | B |
|---|---|---|
| Something in its way, with move to spare | 288 | 406 |
| Wheel cost over its budget | 49 | 294 |
| Difficult terrain | 199 | 243 |
| Skirmisher, model by model | 47 | 45 |
| No march made, or march test failed | 43 | 41 |
| No cause found (52 on A and 24 on B have no row at all) | 128 | 98 |

What is left on side A is mostly **something in its way** and **difficult terrain**: the move list prices a path through a wood at full rate (the fix thread's finding).

## Counts (whole batch)

| | A | B |
|---|---|---|
| Charges declared | 1,513 | 1,474 |
| Made contact | 1,064 | 1,033 |
| Hunts that came off (charged that target the next turn) | 469 | 412 |
| **Standing count:** set up twice running without charging | 266 (0.92 a game) | 267 (0.93) |
| **Standing count:** picks priced above twice the unit's own points | 641 (2.23 a game) | 605 (2.10) |
| **Standing count:** a later job would have paid more | not countable | |

## Thinking time (cloud seconds)

| | A | B |
|---|---|---|
| Median plan | 1.2 | 1.2 |
| Slowest plan in a game, median | 2.6 | 2.6 |
| Plan seconds a game, median | 8.4 | 8.3 |

## What is not checked

- **Why more charges and contacts do not show in the score.** Side A charged 39 more times and made 31 more contacts, but scored 34 VP a game less, which is within the noise. No game was looked at by eye.
- **The "no cause found" rows** were not opened.
- **Copies:** the fix thread lists what it reused (the move list, the page's step back, Turn first, NotAsPricedLine, NormalMoveCost); no new copy was looked for here.
- **The sim findings were not read.**

## Where things are

- **Folder:** /mnt/project-files/asprice-288-2026-12-03/. It holds merge-output.txt, extra-output.txt, check-rounds-output.txt, notmade-by-kind-output.txt, move-short-why-output.txt, trial.md, start-message.txt and scripts/.
- **Replays:** branch claude/project-thread-jn1klg (ap-* folders), commit to follow.
- **Archive:** OldWorldSimulations, the same branch, commit to follow.
