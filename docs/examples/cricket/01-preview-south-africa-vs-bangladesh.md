# Preview South Africa vs Bangladesh

> Asked in Claude Code on 2026-12-01 with the YorkerAPI MCP server connected. Skill: `cricket-match-preview`. Tool calls: `list_teams`, `get_schedule`, `get_matches`, `get_ratings`, `get_venue`, `get_odds`. Credits: about 24. Answers change as games are played; run it yourself for today's numbers.

Preview of the 1st ODI is below. I skipped the optional player phase and matchup calls, and I flag that where it matters.

**South Africa vs Bangladesh | 1st ODI, Bangladesh tour of South Africa | Buffalo Park, KuGompo City | Dec 1, 2026, 10:00 local | XI not announced**

**Ratings (men's ODI):** South Africa 1685 (5th), Bangladesh 1570 (8th). Our pregame win probability is 63.8% South Africa and 36.2% Bangladesh.

**Market (no-margin, 6 books at the close):** South Africa about 83.9%, Bangladesh about 16.1%. The market opened at about 77.7% South Africa. The books are Pinnacle, DraftKings, Paddy Power, Sportsbet and the two Betfair exchanges, which carry identical prices. The gap to our model is about -20 points, with the market much higher on South Africa. That is well past the 8-point flag. It is information only.

**Venue (Buffalo Park, ODI, 15 matches since 2003):**
- Average first innings is 239 and average second innings is 178. The second-innings figure is dragged down by chases that ended in heavy defeats.
- The side batting first won 9 of 15 (64.3%, standard error about 12 points). That is inside the noise band, so it is not an edge.
- Toss winners also won 64.3%, and only 5 of 15 captains chose to field. The toss is not a proven factor.
- The venue lookup returned two ground ids (East London and KuGompo City, the same ground). The 15 matches may combine both.
- Our model expects about 293 if South Africa bat first and about 257 if Bangladesh bat first.

**Form (newest first):**
- **South Africa:**
  - L Sep 30 vs Australia (D/L, by 45 runs)
  - W Sep 27 vs Australia (by 32 runs)
  - W Sep 24 vs Australia (by 67 runs)
  - W Sep 13 vs Namibia (9 wickets)
  - W Sep 11 vs Namibia (by 157 runs)
- **Bangladesh:**
  - L Oct 17 vs Zimbabwe (by 99 runs)
  - W Jul 11 vs Zimbabwe (7 wickets)
  - L Jul 9 vs Zimbabwe (by 13 runs)
  - L Jul 6 vs Zimbabwe (by 25 runs)
  - L Jun 14 vs Australia (1 wicket)

**Head to head in ODIs (newest first):**
- South Africa won on Oct 24, 2023, at the World Cup in Mumbai, by 149 runs.
- Bangladesh won on Mar 23, 2022, in Centurion, by 9 wickets.
- South Africa won on Mar 20, 2022, in Johannesburg, by 7 wickets.
- Bangladesh won on Mar 18, 2022, in Centurion, by 38 runs.
- Bangladesh won on Jun 2, 2019, at The Oval, by 21 runs.

In Tests on this tour, South Africa won both, in Johannesburg by 9 wickets (Nov 15–19) and in Centurion by an innings and 219 runs (Nov 23–25).

**What to watch:**
- **Model against market:** both favour South Africa, but the market is far more confident. Bangladesh's ODI form is poor, with one win in their last five. Our rating gap is 115 points.
- **Toss and batting first:** the 15-match sample is too small to call either one an edge. Expect chasing to be the habit, since most captains elect to bat.
- **Bangladesh's record in South Africa:** they beat South Africa twice in 2022, in Centurion, so an upset isn't unprecedented. South Africa's run against Australia (two wins and a D/L loss) is the stronger recent form.

**Missing sections:** the player phase strengths and matchups. I didn't make those calls, because the XIs aren't announced and the preview didn't need them.

Data: get_schedule, get_ratings, get_venue, get_matches, get_odds | ODI, 2026/27. The other fixtures on this tour are the 2nd ODI (Dec 4), the 3rd ODI (Dec 7) and three T20Is (Dec 10–13). I can preview any of them.
