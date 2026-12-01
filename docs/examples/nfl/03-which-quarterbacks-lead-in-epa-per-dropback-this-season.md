# Which quarterbacks lead in EPA per dropback this season?

> Asked in Claude Code on 2026-12-01 with the EndzoneAPI MCP server connected. Skill: `nfl-epa-leaderboards`. Tool calls: `get_player_leaders`. Credits: about 15. Answers change as games are played; run it yourself for today's numbers.

Brock Purdy leads at about 0.33 EPA per dropback, ahead of Joe Burrow at 0.24. The data has no per-dropback column, so I computed the rate myself.

**QB EPA per dropback | 2026 regular season | QBs with at least 8 games | unadjusted for opponent**

| # | QB | EPA per dropback | Total EPA | Dropbacks | Games |
|---|---|---|---|---|---|
| 1 | Brock Purdy, SF | 0.33 | 100.1 | 304 | 10 |
| 2 | Joe Burrow, CIN | 0.24 | 102.3 | 420 | 11 |
| 3 | Trevor Lawrence, JAX | 0.21 | 75.0 | 355 | 11 |
| 4 | Jared Goff, DET | 0.19 | 75.8 | 391 | 11 |
| 5 | Dak Prescott, DAL | 0.19 | 88.7 | 466 | 12 |
| 6 | Patrick Mahomes, KC | 0.17 | 65.4 | 380 | 11 |
| 7 | Caleb Williams, CHI | 0.14 | 39.4 | 282 | 8 |
| 8 | Drake Maye, NE | 0.13 | 39.3 | 297 | 10 |
| 9 | C.J. Stroud, HOU | 0.125 | 51.9 | 415 | 11 |
| 10 | Kirk Cousins, MIN | 0.12 | 51.3 | 429 | 12 |
| 11 | Jordan Love, GB | 0.11 | 47.3 | 423 | 11 |
| 12 | Matthew Stafford, LA | 0.11 | 45.1 | 411 | 11 |
| 13 | Josh Allen, BUF | 0.11 | 37.9 | 346 | 11 |

**How I built the rate**
- **EPA:** this is the summed `passing_epa` column.
- **Dropbacks:** I used pass attempts plus sacks taken. Scrambles aren't in that count.
- **Why it's an approximation:** the sacks column didn't say whether sack plays are in `passing_epa`. If they aren't, the rate is slightly overstated, most for QBs who take many sacks.

**Caveats**
- **Close calls:** Goff and Prescott are essentially tied. Stroud through Allen sit within about 0.02 of each other, which is too close to rank over 300 to 400 dropbacks.
- **Smaller samples:** Purdy's lead rests on 304 dropbacks, and Williams' on 282 over 8 games. The gap between Purdy and Burrow is large enough to be meaningful. Williams' place is shakier.
- **Cutoff:** QBs with fewer than 8 games are excluded. Jayden Daniels, Sam Darnold and others with weaker totals didn't reach the top 13.
- **Nothing is opponent-adjusted.**

Data: `get_player_leaders` with stats `passing_epa`, `attempts` and `sacks_suffered`, season 2026, QB, min_games 8.
