# How did Scottie Scheffler's strokes versus the field look this season?

> Asked in Claude Code on 2026-12-01 with the BirdieAPI MCP server connected. Skill: `golf-strokes-vs-field`. Tool calls: `search_players`, `get_player_stats`, `get_player_results`, `get_leaders`, `get_ratings`. Credits: about 18. Answers change as games are played; run it yourself for today's numbers.

Scottie Scheffler | PGA Tour, 2026 | 78 rounds, 20 starts

**Strokes vs field per round:** +2.35 raw and +3.46 field-strength adjusted. The adjusted figure ranks 1st of the players with at least 40 rounds. Rory McIlroy is 2nd at +2.64 adjusted over 54 rounds, and Matt Fitzpatrick is 3rd at +2.39 over 78. (`get_player_stats`, `get_leaders`)

**By hole type (score-based, adjusted):**
- Par 3: +0.50
- Par 4: +2.11
- Par 5: +0.84

Nearly all of his edge comes on par 4s. (`get_player_stats`)

**Season results:** 3 wins, 13 top-10s and 19 of 20 cuts made. His average finish was 6.7, and his scoring average was 67.86. (`get_player_stats`)

**Last 5 starts, newest first** (adjusted strokes vs field per round, averaged over the four rounds; `get_player_results`):

| Event | Date | Finish | Adj. per round |
|---|---|---|---|
| TOUR Championship | 2026-08-27 | 1 | +3.60 |
| BMW Championship | 2026-08-20 | T12 | +2.02 |
| FedEx St. Jude Championship | 2026-08-13 | 1 | +5.40 |
| 3M Open | 2026-07-23 | 2 | +4.19 |
| The Open | 2026-07-16 | T4 | +3.33 |

**Our rating:** +3.31, 1st overall, over 133 decay-weighted rounds. McIlroy is 2nd at +2.39. The rating was last updated after the TOUR Championship on 2026-08-30. (`get_ratings`)

**Read:**
- At +3.46 adjusted over 78 rounds, he was about 0.8 strokes a round clear of the next player. That's a stable sample, since it is well above the 40-round threshold.
- His 2026 form held up through the end of the stretch. He won the TOUR Championship and the St. Jude, and the only negative round in these five starts was a 72 in round 1 of the BMW (−2.08 adjusted).
- The hole-type splits are noisier than the total. His par-5 and par-3 numbers are modest next to par 4s, and one season of them can be luck.

Data: search_players, get_player_stats, get_player_results, get_leaders, get_ratings | PGA Tour, 2026. All figures are score-based strokes vs field, not shot-level strokes gained.
