# 58 proven corrections on v off - safety 288 (30 Nov 2026)

Build: main cb7242801. New side: the 58 proven corrections on (as main plays in sims and on the test site). Old side: the 58 switched off.
144 pairs of danger-h2h-2026-11-20, seed 1, scenario mix, both ways = 288 games in 96 rounds of 3. Static v static.

**Verdict: no VP loss. Margin new - old +11 ±49 VP a game (1 SE) = noise. Plans are slower with the 58 on (sim settings).**

| | 58 on | 58 off |
|---|---|---|
| VP margin (new - old, a game) | +11 ±49 | |
| Pairs better / worse | 65 | 79 |
| Games won by margin | 143 | 145 |
| Plan median (s) | 17.1 | 10.6 |
| Slowest plan, median a game (s) | 40.5 | 32.5 |
| Plan seconds a game, median | 123.5 | 82.8 |
| Charges declared / contact / fell short | 1,179 / 828 / 71 | 1,263 / 908 / 96 |

- All 288 games are here: 96 rounds, 3 games each, every game ended (merge.py printed no "not ended"). Rounds 47, 48, 95 and 96
  were played on a second try (the first could not start: too many sessions); their games are in round-47/48/95/96/batch.tgz.
- Sim findings: 255 lines, 251 known, 4 new: S-076893, S-a7e8ad, S-b3a9d8, S-f174dd.
- Replays: deploy/sim-replays/cr-mine-cb72428-r1..48 and cr-opp-cb72428-r49..96 on branch claude/project-thread-y71rdv.
- Limit: this is the SIM setting (the developments on). On live, 253 of 255 switches are off; see hand-over.md for the live timing.
