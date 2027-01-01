# Which Premier League teams are over- or under-performing their xG this season?

> Asked in Claude Code on 2027-01-01 with the StrikerAPI MCP server connected. Skill: `soccer-xg-breakdown`. Tool calls: `get_team_stats`, `get_standings`. Credits: about 7. Answers change as games are played; run it yourself for today's numbers.

**Brentford, Hull, Brighton and Newcastle are running furthest ahead of their xG. Nottingham Forest and Manchester United are furthest behind.** This covers 2026-27 after 18 matches each, using our xG, which is based only on shot location and type.

"Attack" is goals scored minus xG. "Defence" is xG conceded minus goals conceded. Plus is good in both, and "Net" adds them together.

| Team | Pos | Goals (xG) | Conceded (xG) | Attack | Defence | Net |
|---|---|---|---|---|---|---|
| Brentford | 6 | 32 (31.5) | 18 (30.6) | +0.5 | +12.6 | **+13.1** |
| Hull | 11 | 23 (18.7) | 22 (28.8) | +4.3 | +6.8 | **+11.1** |
| Brighton | 3 | 37 (37.6) | 12 (22.9) | -0.6 | +10.9 | **+10.3** |
| Newcastle | 9 | 28 (23.9) | 25 (30.4) | +4.1 | +5.4 | **+9.5** |
| Chelsea | 7 | 37 (27.2) | 30 (26.1) | +9.8 | -3.9 | +5.9 |
| Arsenal | 1 | 31 (31.9) | 16 (22.1) | -0.9 | +6.1 | +5.2 |
| Leeds | 5 | 27 (28.6) | 14 (20.7) | -1.6 | +6.7 | +5.1 |
| Aston Villa | 8 | 33 (29.9) | 28 (29.7) | +3.1 | +1.7 | +4.8 |
| Liverpool | 4 | 29 (34.9) | 19 (25.4) | -5.9 | +6.4 | +0.5 |
| Man City | 2 | 34 (32.6) | 22 (20.3) | +1.4 | -1.7 | -0.3 |
| Crystal Palace | 19 | 23 (22.0) | 41 (37.8) | +1.0 | -3.2 | -2.2 |
| Tottenham | 12 | 19 (27.2) | 18 (23.6) | -8.2 | +5.6 | -2.6 |
| Bournemouth | 10 | 24 (29.9) | 23 (25.9) | -5.9 | +2.9 | -3.0 |
| Everton | 14 | 18 (25.6) | 25 (28.8) | -7.6 | +3.8 | -3.8 |
| Sunderland | 16 | 16 (23.6) | 27 (28.1) | -7.6 | +1.1 | -6.5 |
| Fulham | 18 | 16 (26.1) | 29 (32.2) | -10.1 | +3.2 | -6.9 |
| Coventry | 17 | 19 (20.3) | 40 (34.4) | -1.3 | -5.6 | -6.9 |
| Ipswich | 20 | 18 (18.7) | 39 (32.8) | -0.7 | -6.2 | -6.9 |
| Man United | 15 | 25 (31.9) | 35 (29.0) | -6.9 | -6.0 | **-12.9** |
| Nottingham Forest | 13 | 19 (30.2) | 25 (23.0) | -11.2 | -2.0 | **-13.2** |

**What stands out**
- **Chelsea's attack** is the biggest overperformance in front of goal: 37 goals from 27.2 xG.
- **Forest and Fulham** have the biggest finishing shortfalls. Forest's chances are better than their 13th place suggests.
- **Brentford and Brighton** are ahead mainly because they concede far fewer than expected. Their scoring is about level with xG.
- **Man United** are behind at both ends.

**How much is luck**
- **League-wide shortfall:** teams have scored about 44 fewer goals than xG in total, roughly 2 per team. That makes the attack numbers look a bit worse, and the defence numbers a bit better, than they are relative to the rest of the league. Net isn't affected.
- **Noise:** one standard deviation is roughly 5 goals for attack or defence, and about 7 for net. Even the biggest net gaps are just under two standard deviations. With 20 teams, some gaps that size can happen by chance, so I wouldn't call any of them a proven skill or weakness yet.
- **Penalties and own goals:** these figures don't separate out penalties, and own goals may affect the gap for some teams.

I can break down Chelsea's or Forest's shots to see where the gap comes from, with penalties separated out.

Data: `get_team_stats` and `get_standings` (table as of 31 December). The xG totals are per-match averages × 18, so they may be off by about 0.1.
