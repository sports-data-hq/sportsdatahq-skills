# Fantasy: should I start Bijan Robinson or Jahmyr Gibbs this week in PPR?

> Asked in Claude Code on 2026-12-01 with the EndzoneAPI MCP server connected. Skill: `nfl-fantasy-start-sit`. Tool calls: `search_players`, `get_schedule`, `get_player_props`, `get_injuries`, `get_player_stats`, `get_prop_probabilities`, `get_snap_counts`. Credits: about 26. Answers change as games are played; run it yourself for today's numbers.

**Start Gibbs.** It isn't close.

The week 13 prop lines aren't posted yet (they appear about 30 hours before kickoff). This ranking comes from usage and recent production, not the market's projection. Check again closer to kickoff.

**Week 13 start/sit (full PPR, my default since you didn't say)**
Both play in the same game: DET at ATL, Sunday 12/6, 1:00 PM ET. Detroit is favored by 4.5 and the total is 51.5 (`get_schedule`).

| | Gibbs (DET) | Bijan (ATL) |
|---|---|---|
| 2026 PPR points per game | 329.4 / 11 = **29.9** | 224 / 11 = **20.4** |
| Last 3 games (PPR) | 44.2, 27.8, 48.2 (wks 10–12) → **40.1** avg | 26.7, 17.7, 26.3 (wks 9, 10, 12) → **23.6** avg |
| Last 5 games floor–ceiling | 13.4–48.2 (wks 8–12) | 7.6–26.7 (wks 7–10, 12) |
| Touchdowns this season | 16 rush, 2 rec | 7 rush, 1 rec |
| Receptions / targets | 50 / 63 | 37 / 47 |
| Offensive snap share, last 3 games | 75%, 74%, 69% | 82%, 71%, 82% |

- **Margin:** Gibbs leads by about 9.5 PPR points per game over the season and about 16 over the last three games. That is a clear gap.
- **Floor:** Even Gibbs's worst recent game (13.4) is above Bijan's 5-game average. Bijan's last five games run from 7.6 to 26.7, and Gibbs's from 13.4 to 48.2.
- **Role:** Bijan's snap share is slightly higher, so he isn't being squeezed. Gibbs just scores more per touch, with most of the gap coming from touchdowns (16 vs. 8).
- **Game script:** Detroit is the favorite in a high-total game, which helps Gibbs more than Bijan.

**Caveats**
- The injury report for both teams isn't out yet. Check it before kickoff, and if either back is Questionable, check inactives.
- Gibbs's touchdown total (16 in 11 games) is a lot to sustain, and his 48.2-point game inflates his recent average. Even without that game, his last four games average 28.6 (24.8, 13.4, 44.2, 27.8, with the 48.2 left out), still above Bijan's.
- Neither projection is a forecast of an exact score.

Data: `get_schedule`, `get_player_stats`, `get_snap_counts`, `get_injuries` (empty, not yet filed), `get_prop_probabilities` (empty, not yet posted) | season 2026, week 13

If you tell me your scoring if it isn't full PPR, I'll rerun it. I can also pull the market lines once they post.
