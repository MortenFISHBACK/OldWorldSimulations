# Fights priced by scoring steps: 288 games

**Verdict: no clear gain over step 3, but the big charges now come true more often.**

- **Against simple pricing:** the new turn with fights priced by scoring steps won by **+175 ±49 VP a game**.
- **Against step 3, game for game:** **+19 ±54**, which is within the noise.
- **Charges the new turn priced above 150 VP:**
  - the target was gone within three rounds in 181 cases, against 154 in step 3;
  - the chargers gave up 9,692 VP, against 16,847 in step 3.

The two standing counts did not move. Thinking time is unchanged.

## Set-up

- **Build:** a3edf444 (branch claude/project-thread-tyfg7x) = step 3 + his answer by points + this change.
- **His answer by points is switched off on both sides**, so the comparison with step 3 measures only the scoring-steps change. The scoring-steps thread agreed to this.
- **Off list:** 137 rules (step 3's 136 + his-answer-by-points).
- **Games:** the same 144 pairs, seats and seeds as step 3.
- **Sides:** the new turn plays on side A; both sides use simple pricing.
- **Result:** all 288 games ended at turn 6. Side A won 167 and lost 121.
- **Run time:** 14:41 to 15:13 UTC.

## Margin

| | VP a game |
|---|---|
| Scoring steps over simple pricing | **+175 ±49** |
| Step 3 over simple pricing (earlier batch) | +156 ±50 |
| Scoring steps v step 3, game for game | +19 ±54 (75 pairs better, 63 worse; 39 games identical) |

## Charges priced above 150 VP (side A's CHARGE NOW JOB)

| | Step 3 | Scoring steps |
|---|---|---|
| Charges priced above 150 VP | 253 | 249 |
| Made contact that turn | 196 | 193 |
| Target gone (destroyed or fled off) by the end of the third round | 154 | **181** |
| Sum of the prices | 73,308 | 69,107 |
| VP the targets gave up by game end | 49,158 | 52,515 |
| VP the chargers gave up by game end | 16,847 | **9,692** |
| Targets gave up minus chargers gave up | 32,311 | **42,823** |

Read this as follows: about the same number of big charges, but more of them broke their target, and the chargers lost far fewer points. The price is still well above what came true (69,107 priced against 42,823 net).

## Counts (whole batch, side A v side B)

| | A | B | Step 3's A |
|---|---|---|---|
| Charges declared | 1,430 | 1,417 | 1,479 |
| Made contact | 964 | 1,008 | 1,045 |
| Fell short | 137 | 117 | 144 |
| Baggage trains destroyed | 33 | 1 | 28 |
| FIGHT BY SCORING STEPS rows (CHANGED) | 2,716 (288) | | |
| HUNT rows / charged that target next turn | 1,873 / 339 | | 1,887 / 368 |
| HIS ANSWER rows (CHANGED) | 721 (441) | | 714 (432) |
| **Standing:** set up twice running without charging | 284 (0.99 a game) | 339 (1.18) | 267 (0.93) |
| **Standing:** picks priced above twice the unit's own points | 776 (2.69 a game) | 648 (2.25) | 767 (2.66) |

## Thinking time (cloud seconds)

| | A | B |
|---|---|---|
| Median plan | 1.1 | 1.1 |
| Slowest plan in a game, median | 2.3 | 2.2 |
| Slowest plan in the batch | 5.9 | 6.3 |

## What is not checked

- **The VP given up is for the whole game, from any cause.** It is not only the VP from that one fight, so the "came true" figures are a rough check, not a fight-by-fight one.
- **A joint charge is listed once for each charger**, so its price can appear twice in the sum.
- **5 charges in this batch (8 in step 3) were left out** of the VP sums, because the target's name could not be matched.
- **How often a later job would have paid more** cannot be counted from the rows; this is the same as for step 3.
- **4 sim findings were filed.** I have not read them.
- **No game was looked at by eye.**

## Where things are

- **Folder:** /mnt/project-files/fight-steps-288-2026-12-02/. It holds merge-output.txt, extra-output.txt, fights150-output.txt, plan-times-per-game.tsv and scripts/ (extra.py, fights150.py).
- **Replays:** branch claude/project-thread-jn1klg, commit 89a16d36 (fs-* folders). This batch is now the one on the site list.
- **Archive:** OldWorldSimulations, the same branch.
