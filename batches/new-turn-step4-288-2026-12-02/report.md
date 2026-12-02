# New opponent turn, steps 1 to 4 with his answer by points: 288 games

**Verdict: as good as step 3, not better.** The new turn with set-up and his answer by points beat simple pricing by **+149 ±54 VP a game**. Against step 3 game for game, it is **-6 ±50**: no difference that can be seen. Set-up seldom fires: 237 times in 288 games, about 0.8 a game, and only 54 of those set-ups led to a charge the next turn. Thinking time did not change.

Set-up:

- Build 65713637 (branch claude/project-thread-dkte66): steps 1 to 4 and his answer by points. This is the build the test site will play.
- Both sides on simple pricing (the 64-name list, 136 rules once its groups are opened up). The new turn plays on side A only.
- The same 144 pairs, seats and seeds as steps 1 to 3.
- All 288 games ended at turn 6. Side A won 162 and lost 126.
- The run went from 15:22 to 16:17 UTC. 45 parts started at 15:40, because I hit the thread message limit.

## Margin

| | VP a game |
|---|---|
| Steps 1 to 4 over simple pricing | **+149 ±54** |
| Step 3 over simple pricing (earlier batch) | +156 ±50 |
| Steps 1 to 4 against step 3, game for game | -6 ±50 (73 of 288 games identical) |
| Steps 1 to 4 against the scoring-steps batch, game for game | -26 ±66 |

The game-for-game gap to step 3 measures two changes together: set-up and his answer by points.

## Set-up (job 4)

| | Side A |
|---|---|
| SET UP rows | 237 (0.82 a game) |
| The unit charged the next turn | 54 |
| It charged the unit it set up against | 33 |

## Counts (whole batch, side A against side B)

| | A | B | Step 3's A |
|---|---|---|---|
| Charges declared | 1,546 | 1,413 | 1,479 |
| Made contact | 1,094 | 967 | 1,045 |
| Fell short | 159 | 126 | 144 |
| Baggage trains destroyed | 25 | 3 | 28 |
| HUNT rows / charged that target next turn | 2,061 / 427 | | 1,887 / 368 |
| HIS ANSWER rows (CHANGED) | 607 (362) | | 714 (432) |
| HIS ANSWER BY POINTS rows (CHANGED) | 607 (97) | | |
| Charges priced above 150 VP: target gone within 3 rounds | 170 of 281 | | 154 of 253 |
| Charges priced above 150 VP: VP the chargers gave up | 16,713 | | 16,847 |
| **Standing count:** set up twice running without charging | 280 (0.97 a game) | 350 (1.22) | 267 (0.93) |
| **Standing count:** picks priced above twice the unit's own points | 741 (2.57 a game) | 665 (2.31) | 767 (2.66) |
| Standing count: a later job would have paid more | not countable (see below) | | |
| Charge reactions: holds / flees / stands and shoots | 685 / 102 / 127 | 908 / 116 / 182 | |

## Thinking time (cloud seconds)

| | A | B |
|---|---|---|
| Median plan | 1.1 | 1.1 |
| Slowest plan in a game, median | 2.3 | 2.3 |
| Slowest plan in the batch | 6.2 | 6.4 |

The step-0 speed flag (the set-up probe at up to 28 s a turn) did not show. The slowest plan in all 288 games was 6.2 s.

## What is not checked

- **"A later job would have paid more" cannot be counted from the rows.** A unit that takes a charge or a hunt is never priced for set-up, so the rows do not hold the figure for the jobs it skipped.
- **"Led to a charge" means a charge was declared the next turn, not that it reached.**
- **The "came true" sums for charges above 150 VP use VP given up over the whole game, from any cause.** 10 targets could not be matched by name.
- **I have not read the sim findings.** No game was looked at by eye.

## Where things are

- **Folder:** /mnt/project-files/new-turn-step4-288-2026-12-02/. It holds merge-output.txt, extra-output.txt, fights150-output.txt, hold-flee-output.txt and plan-times-per-game.tsv.
- **Replays and archive:** these follow on branch claude/project-thread-jn1klg; the hand-off message names the commits.
