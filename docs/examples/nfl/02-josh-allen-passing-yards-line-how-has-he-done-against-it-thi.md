# Josh Allen passing yards line: how has he done against it this season?

> Asked in Claude Code on 2026-12-01 with the EndzoneAPI MCP server connected. Skill: `nfl-player-props-research`. Tool calls: `search_players`, `get_prop_history`. Credits: about 12. Answers change as games are played; run it yourself for today's numbers.

Josh Allen (BUF, QB) has gone over his passing yards line in 6 of 11 games this season (55%), with 5 unders and no pushes. That's from the median closing line across 7 books. Eleven games is too few to read much into, and a past hit rate isn't a forecast.

| Wk | Date | Opponent | Line | Actual | Result |
|---|---|---|---|---|---|
| 1 | 9/13 | @HOU | 221.5 | 334 | Over |
| 2 | 9/17 | DET | 253.5 | 248 | Under |
| 3 | 9/27 | LAC | 239.5 | 204 | Under |
| 4 | 10/4 | NE | 242.5 | 253 | Over |
| 5 | 10/12 | @LA | 248.5 | 210 | Under |
| 6 | 10/18 | @LV | 242.5 | 255 | Over |
| 8 | 11/1 | BAL | 248.5 | 289 | Over |
| 9 | 11/9 | @MIN | 230.5 | 234 | Over |
| 10 | 11/15 | @NYJ | 235.5 | 196 | Under |
| 11 | 11/22 | MIA | 227.5 | 304 | Over |
| 12 | 11/26 | KC | 215.5 | 81 | Under |

- **Line versus output:** The average closing line was 236.9 and his average output was 237.1, so the market has been close on average. The individual misses were large, though. He beat the line by 112.5 in Week 1 and missed it by 134.5 against KC.
- **Line trend:** The line has drifted down. It was above 240 in most early games and has been 215.5–235.5 in the last four.
- **Last five:** Over (Nov 1), Over (Nov 9), Under (Nov 15), Over (Nov 22), Under (Nov 26).
- **Week 7:** There's no row for Week 7. That's probably a bye, but the tool doesn't say.
- **Week 12:** The 81 yards against KC is the lowest of the year by far, and the line dropped from 223.5 to 215.5 before kickoff. I haven't pulled snap or injury data, so I can't say why.
- **Upcoming line:** I haven't pulled the line for his next game. I can get current prices by book, the no-margin implied probability, or line movement if you want them.

Data: `search_players` and `get_prop_history` (`player_pass_yds`), 2026 season.
