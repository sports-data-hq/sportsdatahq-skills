# Which goalies are saving the most goals above expected this season?

> Asked in Claude Code on 2026-12-01 with the PuckAPI MCP server connected. Skill: `nhl-goalie-gsax-report`. Tool calls: `get_goalie_stats`. Credits: about 5. Answers change as games are played; run it yourself for today's numbers.

NHL goalies by goals saved above expected (GSAX), 2026-27 season, through Nov 30. I used a 10-game minimum and sorted by GSAX.

| # | Goalie | GP | GSAX | Sv% | HD Sv% | Last 10 Sv% |
|---|---|---|---|---|---|---|
| 1 | Jesper Wallstedt, MIN | 24 | 17.7 | .919 | .912 | .947 |
| 2 | Linus Ullmark, OTT | 15 | 13.1 | .933 | .891 | .949 |
| 3 | Ilya Sorokin, NYI | 18 | 12.7 | .919 | .886 | .947 |
| 4 | Daniil Tarasov, DET | 11 | 11.7 | .930 | .943 | .955 |
| 5 | Jake Oettinger, DAL | 20 | 10.7 | .910 | .898 | .935 |
| 6 | Joel Hofer, STL | 19 | 10.5 | .919 | .877 | .944 |
| 7 | Juuse Saros, NSH | 19 | 10.2 | .914 | .890 | .948 |
| 8 | Jacob Fowler, MTL | 16 | 9.6 | .911 | .880 | .936 |
| 9 | Pyotr Kochetkov, CAR | 16 | 7.6 | .911 | .924 | .946 |
| 10 | Mackenzie Blackwood, COL | 19 | 6.6 | .908 | .886 | .948 |

- **Wallstedt leads.** He also has the most games of anyone in the top four, so his total rests on the largest sample. Ullmark and Sorokin are next.
- **Tarasov's sample is small.** He has 11 games and 4-4-2, so his GSAX could shift a lot. The same goes for Ullmark at 15 games. GSAX settles slowly, and below about 25 games the gaps between goalies are small.
- **Save% and GSAX can disagree.** Oettinger (.910) and Kochetkov (.911) have modest save percentages but clearly positive GSAX, so they faced tougher shots. Ullmark's .933 is the best save percentage here, but his GSAX is second.
- **Form.** Every goalie on the list shows a "stable" trend, and all have last-10 save percentages above their season marks.

I read these numbers straight from the leaderboard and didn't recompute them. GSAX counts all strengths and doesn't see screens or rebounds.

Data: get_goalie_stats | season 2026-27, league NHL, min games 10.
