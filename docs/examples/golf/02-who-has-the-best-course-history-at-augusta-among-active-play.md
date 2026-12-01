# Who has the best course history at Augusta among active players?

> Asked in Claude Code on 2026-12-01 with the BirdieAPI MCP server connected. Skill: `golf-course-history`. Tool calls: `list_tournaments`, `get_ratings`, `get_course_history`, `search_players`. Credits: about 54. Answers change as games are played; run it yourself for today's numbers.

I'm wrapping up the Augusta comparison. I pulled Masters records for 10 players, and Scheffler has the best one.

**Scottie Scheffler** (Masters, 2020 to 2026)
- **Starts and finishes:** 7 starts, 28 rounds. He made every cut and won twice (2022, 2024). He has 5 top 10s and an average finish of 7.9. His 2026 finish was 2nd.
- **Strokes versus the field:** +2.78 per round here, from `get_course_history`.
- **Current form:** his rating is +3.31 per round over 133 weighted rounds (`get_ratings`). His Augusta number is a bit below his general level, so the course isn't making him better than usual. He's just very good everywhere.

**The others I checked** (all from `get_course_history`):

| Player | Starts | Wins | Top 10s | Cuts made | Avg finish | vs field per round |
|---|---|---|---|---|---|---|
| Scheffler | 7 | 2 | 5 | 7/7 | 7.9 | +2.78 |
| Spieth | 13 | 1 | 6 | 11/13 | 10.8 | +1.73 |
| Rahm | 10 | 1 | 5 | 10/10 | 17.7 | +1.73 |
| Schauffele | 9 | 0 | 6 | 8/9 | 13.4 | +1.43 |
| McIlroy | 18 | 2 | 9 | 15/18 | 12.4 | +1.42 |
| Matsuyama | 15 | 1 | 3 | 14/15 | 19.3 | +1.25 |
| Reed | 13 | 1 | 5 | 11/13 | 17.5 | +1.14 |
| Cantlay | 10 | 0 | 1 | 8/10 | 24.5 | +0.42 |
| Conners | 9 | 0 | 4 | 7/9 | 23.6 | +0.32 |
| DeChambeau | 10 | 0 | 2 | 7/10 | 25.6 | +0.02 |

- **Spieth** has the best long-run record behind Scheffler. He won in 2015 (+4.82), was runner-up in 2014 and 2016, and finished 3rd in 2018 and T3 in 2021. His recent results are weaker (T12 in 2026, a cut in 2024), and his general rating isn't in the top 40.
- **McIlroy** has won the last two Masters (2025 and 2026), but he has also missed 3 cuts and his overall rate is lower. Most of his best Augusta rounds are recent.
- **Schauffele** is the most consistent of the rest, with 6 top 10s in 9 starts. He has never won.

**Caveats**
- I only checked 10 players, not the whole field. I didn't pull Morikawa, Fleetwood, Åberg, Fitzpatrick, Hovland, Scott or others, so someone outside this list could rank higher.
- Seven starts is a small sample, but he was strong in the editions that carry the most weight (two wins and a runner-up in the last five). Course fit is a small effect next to current form, and Scheffler leads on form too.

Data: `get_course_history` (Masters, tournament 401811941, 2009 to 2026), `get_ratings` (as of 2026-11-23), `list_tournaments` | PGA Tour.
