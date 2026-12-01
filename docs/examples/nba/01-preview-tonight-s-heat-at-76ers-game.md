# Preview tonight's Heat at 76ers game

> Asked in Claude Code on 2026-12-01 with the DunkAPI MCP server connected. Skill: `nba-game-preview`. Tool calls: `get_schedule`, `get_team_stats`, `get_ratings`, `get_standings`, `get_injuries`. Credits: about 22. Answers change as games are played; run it yourself for today's numbers.

**Heat vs. 76ers isn't on the schedule tonight, or at any point in the next 30 days.** Miami hosts Atlanta tonight, and Philadelphia hosts Memphis. Below is the Heat–76ers matchup on ratings only, which is hypothetical. It isn't a game preview.

**MIA (12-7) vs PHI (16-5), hypothetical matchup, 2026-27 season**

| | MIA | PHI |
|---|---|---|
| Elo | 1566.9 (11th) | 1563.2 (12th) |
| Pace | 104.3 | 100.9 |
| Off / Def / Net rating | 114.4 / 113.3 / +1.1 | 112.8 / 111.5 / +1.3 |
| eFG% | .554 | .535 |
| TOV% | 13.8 | 12.0 |
| OREB% | 25.0 | 22.2 |
| FT rate | .326 | .290 |
| 3-point rate | .451 | .392 |
| Games played | 19 | 21 |

- **Even matchup:** Elo is 3.7 points apart, and net rating is +1.1 for Miami and +1.3 for Philadelphia. Both samples are past the early-season noise window.
- **Heat style:** They play faster, shoot better, crash the offensive glass and get to the line more. They also allow a .560 opponent eFG%, the worse mark of the two teams.
- **76ers style:** They take better care of the ball and hold opponents to a .539 eFG%.
- **Records vs. ratings:** Philadelphia's 16-5 record is well ahead of its +1.2 average margin. Miami is 9-1 over its last 10.
- **Injuries (get_injuries, report dated 2026-11-30):**
  - **Heat:** None listed.
  - **76ers:** Joel Embiid (plantar fasciitis), Jaylen Brown (hamstring), LeBron James (back), Dean Wade (hamstring) and Dominick Barlow (back) are all day-to-day with a return date of 2026-12-01. Ariel Hukporti is out after Achilles surgery until 2027-10-01.
  - **Report oddity:** The report lists James and Brown under PHI. I'm showing it as the tool returned it.

**What's on tonight and next:**
- **Tonight:** ATL at MIA, 7:30 PM ET. The Heat are -2.5 with a total of 235.5 (8 books), and our model gives Miami 52.5%.
- **Tonight:** MEM at PHI. The 76ers are -5.5 with a total of 226.5.
- **Next for Miami:** vs. WSH on Dec 3.
- **Next for Philadelphia:** vs. DEN on Dec 2.

I can run the full Heat–Hawks preview, which needs Atlanta's stats and injuries and the market probabilities.

Data: get_schedule, get_team_stats, get_ratings, get_standings, get_injuries | season 2027. I didn't call get_game_probabilities, because there is no Heat–76ers game to price.
