# Who has the best course history at Augusta among active players?

> Asked in Claude Code on 2027-01-01 with the BirdieAPI MCP server connected. Skill: `golf-course-history`. Tool calls: `list_tournaments`, `get_ratings`, `search_players`, `get_course_history`. Credits: about 86. Answers change as games are played; run it yourself for today's numbers.

**Scottie Scheffler** has the best Augusta record of the 13 active players I checked.

In 7 Masters starts from 2020 to 2026 he has **2 wins (2022, 2024), 5 top 10s and 7 of 7 cuts made**. His finishes, oldest first (2020 was played in November), are T19, T18, 1, T10, 1, 4, 2. He has averaged **2.78 strokes better than the field per round** over 28 rounds.

| Player | Strokes better than field per round | Rounds at Augusta |
|---|---|---|
| **Scheffler** | **+2.78** | 28 |
| Ludvig Åberg | +2.35 | 12 (small sample) |
| Jordan Spieth | +2.00 | 48 |
| Collin Morikawa | +1.85 | 28 |
| Will Zalatoris | +1.78 | 14 (small sample) |
| Jon Rahm | +1.73 | 40 |
| Rory McIlroy | +1.70 | 66 |
| Justin Rose | +1.64 | 78 |
| Xander Schauffele | +1.59 | 34 |
| Patrick Reed | +1.38 | 48 |
| Hideki Matsuyama | +1.33 | 58 |
| Cameron Smith | +1.09 | 36 |
| Bryson DeChambeau | +0.39 | 34 |

**Other cases you could make**
- **McIlroy:** he has won the last two Masters (2025, 2026) and has 9 top 10s in 18 starts. His per-round average is lower because it includes weaker earlier years and 3 missed cuts.
- **Spieth:** he has the best long record after Scheffler, with 1 win and 6 top 10s in 13 starts. His last two finishes were T14 and T12.

**Current form:** Scheffler also has the top rating on the PGA Tour, 3.32 strokes per round, with McIlroy next at 2.39 (as of December 13, 2026). So his Augusta record mostly reflects how good he is everywhere, not a special fit with the course. The rating adjusts for field strength and the table doesn't, so don't subtract one from the other.

**Limits:** I picked these players by hand rather than screening the whole field, so someone could be missing. I didn't check Phil Mickelson, for one, if you count him as active. The records here only go back to 2001.

Data: SportsDataHQ course history (by course and by Masters tournament) and player ratings, PGA Tour.
