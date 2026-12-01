# Which Premier League teams are over- or under-performing their xG this season?

> Asked in Claude Code on 2026-12-01 with the StrikerAPI MCP server connected. Skill: `soccer-xg-breakdown`. Tool calls: `get_team_stats`, `get_standings`. Credits: about 7. Answers change as games are played; run it yourself for today's numbers.

Through 12 matches each in the 2026-27 Premier League, Brentford, Brighton and Hull City are scoring and conceding better than their xG suggests. Manchester United, Nottingham Forest and Sunderland are doing worse.

I compared each club's actual goals with our xG per match, scaled to season totals. Our xG is a location-only model. It doesn't see defenders, the pass or the keeper. Net is (goals for − xG for) + (xG against − goals against), so positive means better results than the chances warrant.

**Overperforming (net, over 12 matches)**

| Club | Goals vs xG | Goals against vs xGA | Net |
|---|---|---|---|
| Brentford | 24 vs 19.1 | 11 vs 17.6 | about +11.5 |
| Brighton | 26 vs 24.1 | 10 vs 16.7 | about +8.6 |
| Hull City | 16 vs 12.8 | 13 vs 17.5 | about +7.7 |
| Newcastle | 16 vs 15.5 | 18 vs 21.5 | about +4 |
| Leeds | 17 vs 19.4 | 9 vs 14.4 | about +3 |
| Arsenal | 19 vs 19.9 | 9 vs 12.7 | about +2.8 |

- **Brentford:** both ends are running hot. They score more than their chances warrant and concede about 6.6 fewer than expected.
- **Brighton:** the finishing is only slightly ahead of xG. Almost all of the gap is defensive, with about 6.7 fewer goals conceded than expected.
- **Hull:** they have 0.9 xG per game fewer than they concede (1.07 for, 1.46 against), but they sit 9th on points.
- **Arsenal:** the gap is mostly in defence. They are essentially on xG in attack.
- **Chelsea:** they are the biggest attacking overperformers at about +6 goals (22 from 15.8 xG), but they concede 4.3 more than expected, so the net is only about +2.

**Underperforming (net)**

| Club | Goals vs xG | Goals against vs xGA | Net |
|---|---|---|---|
| Manchester United | 14 vs 20.9 | 27 vs 21.8 | about −12 |
| Nottingham Forest | 12 vs 20.3 | 17 vs 14.5 | about −11 |
| Sunderland | 8 vs 16.4 | 19 vs 17.2 | about −10 |
| Crystal Palace | 14 vs 16.4 | 30 vs 26.9 | about −5.5 |
| Fulham | 12 vs 18.6 | 15 vs 17.2 | about −4 |
| Tottenham | 14 vs 18.4 | 11 vs 14.3 | about −1 |

- **Manchester United:** they take the most shots in the league (19 per game), yet they are 19th and have scored 6.9 fewer than expected. They also concede about 5 more than expected.
- **Nottingham Forest:** the finishing gap is the biggest in the league. They are about 8 goals under xG and have failed to score in 6 of 12.
- **Sunderland:** also about 8 goals short on attack, and failed to score in 6 of 12.
- **Tottenham:** they are about 4 goals short on attack, which a better defence offsets.

**Caveats**
- Twelve matches is a small sample. A club's goals total has a standard deviation of roughly 4 over this span. Only the largest gaps (Brentford, Brighton, United, Forest, Sunderland) are around 2 SD or beyond, and even those could be luck.
- The numbers include penalties, which I didn't separate. I'd treat anything under about ±5 as noise.
- Overperformance in defence, like Brentford's and Brighton's, often comes from goalkeeper or shot-quality effects that a location model can't see. Those gaps tend to shrink over a season.

Data: `get_team_stats` and `get_standings`, Premier League 2026-27.

I can break down any one club's finishing, such as Forest or United, by shot location and player.
