# Whose shot quality is best this season, by expected points per shot?

> Asked in Claude Code on 2026-12-01 with the DunkAPI MCP server connected. Skill: `nba-shot-quality`. Tool calls: `list_teams`, `get_shot_chart`. Credits: about 301. Answers change as games are played; run it yourself for today's numbers.

**Chicago has the best shot quality this season, at about 1.15 expected points per field-goal attempt.** That's the 2026-27 regular season to date. I pulled every team's offensive shot profile with `get_shot_chart` (30 calls, about 300 credits).

| Rank | Team | xPts/shot | FGA |
|---|---|---|---|
| 1 | Chicago | 1.152 | 1,707 |
| 2 | Cleveland | 1.133 | 1,779 |
| 3 | Minnesota | 1.126 | 1,845 |
| 3 | San Antonio | 1.126 | 1,905 |
| 5 | New Orleans | 1.111 | 1,847 |
| 6 | Atlanta | 1.109 | 1,806 |
| 6 | Miami | 1.109 | 1,677 |
| 8 | Portland | 1.108 | 1,735 |
| 9 | New York | 1.106 | 1,758 |
| 10 | Brooklyn | 1.105 | 1,582 |

**What drives Chicago's number**
- **Restricted area:** 583 attempts, 34% of their shots, the highest share I saw. These are worth 1.391 each.
- **Corner threes:** 232 attempts, 13.6% of their shots, also the highest share I saw.
- **Midrange:** only 6.4% of their shots.

**Caveats**
- **Shot quality isn't results.** Chicago has scored only about 1.07 points per shot on those looks, roughly 0.08 below expectation. It's making its shots at a poor rate, especially at the rim (65.9% on 583 attempts) and from the corner (34.9% on 232). So it's the best at getting good shots, not at scoring.
- **Early sample.** Each team has only about 1,600 to 1,900 field-goal attempts, so the gap between Cleveland and Chicago (0.02) is small. The top four are fairly close.
- **Hand-computed.** I couldn't run a script here, so I computed these by hand from the zone tables. Only the leaders and several other teams were calculated, and the rest were not fully ranked. Treat the order within a few thousandths (Minnesota vs. San Antonio, Atlanta vs. Miami) as a tie.
- **What I excluded.** Free throws carry no expected points in the model, so they're left out. The model also doesn't see defenders, the shot clock or who made the pass.
- **Model version.** I used the season-fitted `expected_points`, not the point-in-time version.

I read "whose" as teams. I can run the same ranking for individual players, or for the shots each defense allows, if you want that instead.

Data: `list_teams`, `get_shot_chart` (team, season 2027).
