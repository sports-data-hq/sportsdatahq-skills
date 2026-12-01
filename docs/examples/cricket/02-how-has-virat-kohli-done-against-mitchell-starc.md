# How has Virat Kohli done against Mitchell Starc?

> Asked in Claude Code on 2026-12-01 with the YorkerAPI MCP server connected. Skill: `cricket-batter-vs-bowler`. Tool calls: `search_players`, `get_matchup`, `get_player_stats`. Credits: about 12. Answers change as games are played; run it yourself for today's numbers.

Kohli has done well against Starc overall: 514 runs from 694 balls, 8 dismissals, an average of 64.25 and a strike rate of 74.06. He's been out once every 86.8 balls. The numbers come from `get_matchup`, and I computed the comparisons with his career rates from `get_player_stats`.

| Format | Balls | Runs | Outs | Avg | SR | Kohli's career SR |
|---|---|---|---|---|---|---|
| Tests | 477 | 278 | 6 | 46.33 | 58.28 | 55.58 |
| ODIs | 168 | 162 | 2 | 81.00 | 96.43 | 94.31 |
| T20s | 49 | 74 | 0 | n/a | 151.02 | 135.14 |
| **All** | **694** | **514** | **8** | **64.25** | **74.06** | n/a |

**Tests (477 balls).** This is the only format where Starc has had real success, with 6 of the 8 dismissals, five of them caught. Kohli's average here (46.33) is almost the same as his career Test average (46.85), and his strike rate is slightly above his career rate. Starc's 6 wickets look like a slightly higher rate of dismissal than usual, but the sample is too small to call him a bogey bowler. 345 of the 477 balls were dots (72%), so Kohli scores slowly against him, as he does generally.

**ODIs (168 balls).** Kohli has been dismissed twice, once lbw in March 2023 and once caught in October 2025. His average of 81 and strike rate of 96 are at or above his career numbers (58.54 average, 94.31 strike rate).

**T20s (49 balls).** This is under the 30-ball-per-claim rule's comfortable range, so I'd treat it as a record only. He hasn't been dismissed and scored at 151, but 49 balls says little about who has the edge.

**Dismissals** (in the order the tool returned them):
- 2015-01-06, Test: caught
- 2017-02-23, Test: caught
- 2018-12-26, Test: caught
- 2023-03-17, ODI: lbw
- 2023-06-07, Test: caught
- 2024-12-06, Test: caught
- 2024-12-26, Test: caught
- 2025-10-19, ODI: caught

Starc has dismissed Kohli in three of the last four Tests, in the 2024 series and the 2023 WTC final. Eight dismissals is still a small count, so I wouldn't read it as a trend.

Data: `search_players`, `get_matchup` (all formats), `get_player_stats` (by format). Strike rates and balls per dismissal come from the tool. The "once every 86.8 balls" and dot-ball percentage are from its fields. I didn't have Starc's overall economy, so I haven't compared his figures with his career numbers.
