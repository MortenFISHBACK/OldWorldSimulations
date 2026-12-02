# New opponent turn, step 3 (hunt and the baggage): 288 games

**Verdict: step 3 plays better.** The new turn with hunts beat simple pricing by **+156 ±50 VP a game** (about 3 SE), and step 2 beat it by +77 ±43. Played game for game against the same pairs, step 3 is **+79 ±61** better than step 2 and **+41 ±66** better than step 1. Neither of those last two gaps is larger than the noise on its own. Thinking time did not change.

Set-up: build 3ec1f42f (branch claude/project-thread-dkte66), 144 WTC pairs played from both seats. Simple pricing is on both sides (the same 136 rules off as in steps 1 and 2), and the new turn is on for side A only. All 288 games ended at turn 6. Side A won 169 games and lost 119. The batch ran from 12:05 to about 12:35 UTC.

## Against simple pricing, and against steps 1 and 2

| | Step 1 | Step 2 | Step 3 |
|---|---|---|---|
| A over simple pricing, VP a game | +115 ±46 | +77 ±43 | **+156 ±50** |
| Step 3 game for game against this step | +41 ±66 | +79 ±61 | |
| Games identical to step 3's | 8 | 14 | |

## Counts (whole batch, side A v side B)

| | A (new turn) | B (simple) | Step 2's A |
|---|---|---|---|
| Charges declared | 1,479 | 1,344 | 1,342 |
| Made contact | 1,045 | 956 | 939 |
| Fell short | 144 | 116 | 135 |
| **Baggage trains destroyed** | **28** | 2 | 5 (B also 5) |
| HUNT rows | 1,887 | 0 | |
| Hunt came off: charged that target the next turn | 368 | | |
| Hunter charged something else the next turn | 252 | | |
| Hunt rows on the baggage | 96 | | |
| HUNT STRUCK FIRST rows | 1,061 | | |
| HIS ANSWER rows (CHANGED) | 714 (432) | | 678 (408) |
| MARKER LEFT rows | 30 | | 17 |
| Standing count: set up twice running without charging | 267 (0.93 a game) | 360 (1.25) | 275 (0.95) |
| Standing count: picks priced above twice the unit's own points | 767 (2.66 a game) | 740 (2.57) | 714 (2.48) |

The baggage is the clearest change. Side A destroyed 28 baggage trains, against 5 in step 2 and 3 in step 1. At 250 VP each, that is about 24 VP a game of the +156.

## Thinking time (cloud seconds)

| | A | B |
|---|---|---|
| Median plan | 1.1 | 1.1 |
| Slowest plan in a game, median | 2.3 | 2.2 |
| Plan seconds a game, median | 7.6 | 7.3 |
| Slowest plan in the batch | 7.7 | 6.3 |

The speed flag in the hand-over (the step-0 set-up spot probe, up to 28 s a turn) did not show in this batch. The slowest plan of all 288 games was 7.7 s.

## What is not checked

- **Hunt rows count turns, not hunters.** A unit that hunts the same target for two turns writes two rows. So "368 of 1,887 came off" undercounts the share of hunters that end up charging.
- **"Came off" means a charge was declared, not that it reached.** It does not say whether the charge made contact or what the fight paid.
- **Raid credit is not proven.** I did not check that each of the 28 trains destroyed came from a baggage HUNT, rather than from the older objective moves.
- **One count cannot be made.** I could not count how often a later job would have paid more than the job taken. A unit that charges is never priced for a hunt, so the rows do not hold that figure.
- **One sim finding was filed.** I have not read it.
- **No game was looked at by eye.**

## Where things are

- Folder: /mnt/project-files/new-turn-step3-288-2026-12-02/. It holds merge-output.txt, extra-output.txt, extra-per-game.json, plan-times-per-game.tsv, play-check.txt and scripts/extra.py.
- Replays: branch claude/project-thread-jn1klg, commit bf70ac2a, folders nt3-*. This batch is now the one on the site list, and step 2's logs left the tip.
- Archive: OldWorldSimulations, the same branch, commit 4f08357 (96 rounds, checksums in SHA256SUMS).
