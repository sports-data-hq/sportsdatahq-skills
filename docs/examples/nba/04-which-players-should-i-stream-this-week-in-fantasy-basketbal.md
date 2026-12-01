# Which players should I stream this week in fantasy basketball? I need guards

> Asked in Claude Code on 2026-12-01 with the DunkAPI MCP server connected. Skill: `nba-fantasy-streaming`. Tool calls: `get_schedule`, `get_injuries`, `get_team_stats`, `get_leaders`, `get_player_games`. Credits: about 49. Answers change as games are played; run it yourself for today's numbers.

Quick status: I pulled the 7-day schedule, injuries, team pace and defense, and game logs for several guard candidates. I've now got what I need to rank them.

**Week of Dec 1–7, 2026 (2026-27 season)**

No team plays 4 games, so 3 games is the ceiling. Fourteen teams play 3: ATL, CHI, CLE, IND, LAC, MEM, MIA, MIN, NY, PHI, PHX, POR, TOR and UTAH. The Dec 8 all-star entries in the schedule are excluded. Nine of those teams play back-to-backs on Dec 1–2: ATL, IND, LAC, MEM, MIN, NY, PHI, PHX and TOR. Rest-day risk is higher for them, and the data can't predict it.

**Guard candidates, all on 3-game teams (last 10 games, 2027 season)**

| Player | Games | Min/gm | Per game | Weekly (3 × per game) |
|---|---|---|---|---|
| Ayo Dosunmu (MIN) | 3 | 33.5 | 20.5 pts, 3.7 reb, 3.7 ast, 1.5 stl, 3.0 3PM, 2.5 TO | 61.5 pts, 11.1 reb, 11.1 ast, 4.5 stl, 9.0 3PM |
| Tre Jones (CHI) | 3 | 22.6 (36 in the latest game) | 12.5 pts, 1.9 reb, 5.8 ast, 1.0 stl, 0.3 3PM, 1.6 TO | 37.5 pts, 5.7 reb, 17.4 ast, 3.0 stl, 0.9 3PM |
| Javon Small (MEM) | 3 | 20.3 | 9.2 pts, 2.8 reb, 4.8 ast, 0.6 stl, 1.3 3PM | 27.6 pts, 8.4 reb, 14.4 ast, 1.8 stl, 3.9 3PM |
| Kris Dunn (LAC) | 3 | 21.0 | 5.5 pts, 3.9 reb, 3.7 ast, 1.2 stl, 0.4 blk | 16.5 pts, 11.7 reb, 11.1 ast, 3.6 stl |

**My ranking**
1. **Dosunmu** is the best raw production. He started all 10 games and scored 34 and 27 in his last two. He plays for MIN, with Edwards out (return Dec 21), DiVincenzo out (Jan 3) and Clark out (Dec 10). He has played 21 games and is a starter, so he's probably already rostered. Check your wire.
2. **Tre Jones** is the best assist-and-steal stream. CHI has the league's fastest pace (105.4) and a 115.5 defensive rating. His opponents are NY, CLE and BKN, and BKN is 117.2 on defense. The minutes risk is Powell (due back Dec 1) and Giddey (day-to-day). Jones started only the latest game, so his role is unconfirmed (n = 1 start).
3. **Javon Small** is a reasonable assists and threes stream. He's a bench player on a 3-game team, with Pippen out until Dec 12. His minutes range from 15 to 30 (last 5 average 18.6), so expect volatility.
4. **Kris Dunn** is a deep-league category play for rebounds and steals only. He gives almost no scoring.

**Skip:** McConnell (IND) averages 13.5 min over 8 played games. Collier (UTAH) sat out 5 of his last 10 games on coach's decisions. Kolek (NY) averages about 12 min.

**Opponent pace and defense:** CHI 105.4 pace / 115.5 DRtg, MIA 104.3 / 113.3, LAC 101.3 / 114.5, PHI 100.9 / 111.5. These are small plus factors, and I didn't adjust the numbers for them.

**Caveats**
- **Availability is unchecked.** I don't have roster percentages. Paste your free-agent list and I'll narrow it down.
- **Your scoring format matters.** I didn't know whether you play categories or points, so these are per-game counting stats and not a category-specific ranking.
- **Not every 3-game guard was checked.** I only pulled logs for the candidates above. Others on 3-game teams, such as Cam Spencer (MEM), Jamal Shead (TOR) and Kingston Flemings (ATL), I haven't evaluated.

Data: get_schedule, get_team_stats, get_injuries, get_leaders, get_player_games | season 2027 (2026-27)
