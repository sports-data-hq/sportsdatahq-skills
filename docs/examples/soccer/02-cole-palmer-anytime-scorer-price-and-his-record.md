# Cole Palmer anytime scorer price and his record

> Asked in Claude Code on 2026-12-01 with the StrikerAPI MCP server connected. Skill: `soccer-player-props-research`. Tool calls: `search_players`, `get_schedule`, `get_availability`, `get_player_games`, `get_player_props`, `get_prop_probabilities`, `get_prop_history`. Credits: about 33. Answers change as games are played; run it yourself for today's numbers.

**Cole Palmer (Chelsea) | anytime goalscorer | Chelsea v Crystal Palace, Wed 2 Dec 2026, 19:30 UTC (game 401879222)**

**Prices now:** none posted yet. `get_player_props` and `get_prop_probabilities` both came back empty for this match. Lines are captured from about 30 hours before kick-off, so call again closer to the game. I haven't borrowed a price from another match, and there's no no-margin probability yet.

**Availability** (`get_availability`): `in_squad`. He started all of Chelsea's last 5 league matches (450 minutes). His last appearance was 27 Nov, 4 days ago. He has 2 yellow cards and 1 red this season. The red was on 24 Oct, and he played in every match after it. The data can't say whether he starts on Wednesday. Lineups aren't out yet.

**Record, anytime scorer** (`get_prop_history`, closing price from the median across books)

| Window | Scored / graded matches | Rate |
|---|---|---|
| 2026-27 (24 Aug to 27 Nov) | 3/12 | 25% |
| 2025-26 (17 Aug 2025 to 24 May 2026) | 8/26 | 31% |
| Combined | 11/38 | 29% |

- **Voids:** 2 matches in 2025-26 had no result because he wasn't in the squad or on the pitch. Those were 22 Aug and 30 Nov 2025.
- **Starts:** all 12 of his 2026-27 appearances were starts, so there's no split between starts and sub appearances.
- **Goals this season** (`get_player_games`): 3 goals in 1,071 minutes, or 0.25 per 90. The goals came against Fulham (24 Aug), Brighton (30 Aug) and Man United (31 Oct). The data doesn't show whether he takes penalties, so I can't give a non-penalty figure.
- **Recent run, newest first:** 27 Nov NFO, 0 goals. 21 Nov LEE, 0. 8 Nov SUN, 0. 31 Oct MAN, 1. 24 Oct TOT, 0. 17 Oct EVE, 0. 10 Oct BOU, 0. So he has scored in 1 of his last 7.
- **Closing prices this season:** they ranged from -105 (v Hull, 12 Sep) to +310 (v Arsenal, 6 Sep). The latest was +250 before Forest on 27 Nov, and he didn't score.
- **Sample size:** 12 matches this season is thin. A past hit rate isn't a forecast, and a price isn't a prediction from our side.

**Context for the match** (`get_schedule`): our model gives Chelsea a 58.5% chance to win, with expected goals of 1.95 for Chelsea and 1.20 for Palace. The book line has Chelsea at -175.

**Data:** search_players, get_schedule, get_availability, get_player_games, get_player_props (empty), get_prop_probabilities (empty), get_prop_history | season 2026
