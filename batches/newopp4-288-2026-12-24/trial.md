Trial n4-trial-de45 on de452207 (L0508, L0533, L0520 seed 1, new opponent on Mine), 24 Dec 00:46-00:53 UTC (6.5 min with the build): all 3 ended.
Game minutes 3.0 / 3.2 / 3.1 (the same trial on 00a8f649: 4.0 / 5.4 / 3.9).
Thinking per game round, new opponent v Baseline: L0508 4.8 s (slowest 10.0) v 11.5 s; L0520 4.1 (7.1) v 12.8; L0533 2.8 (6.5) v 14.2.
Switches (code defaults, no switch set by run-part.sh; seen in the log): deployment drop order ON (69 DEPLOY BY FIGURES drop rows, 36 "deployment drop" thinking rows);
dispels ON (31 dispel thinking rows); move spells that lend Fly ON (MoveSpellsOn = true). OFF: Khsar's Incantation (ReserveSpellsOn), equal spots order (OWWT_Q625 not set),
set-ups (SetUpsOn, MoveSpellSetUpsOn), restrain (OWWT_RESTRAIN_PRICE not set; aftermath rows come from the Baseline's AFTERMATH BAND), after-fight choice (OWWT_RESTRAIN_AFTERMATH not set),
spells cast in a fight (Assailments off, NewOpponentBrain.cs line 108: Baseline's).
One finding in L0508: 3 OPPONENT ERROR lines on the new opponent (challenge answer and weapon: "the game refused: a challenge stands with no answer given"; Stand & Shoot: "wounds in more than one batch"); the computer played on.
