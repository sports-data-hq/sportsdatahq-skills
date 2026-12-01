# Sinner vs Alcaraz: head to head and who has the edge on each surface

> Asked in Claude Code on 2026-12-01 with the AcesAPI MCP server connected. Skill: `tennis-head-to-head`. Tool calls: `search_players`, `get_head_to_head`, `get_ratings`. Credits: about 13. Answers change as games are played; run it yourself for today's numbers.

# Sinner vs Alcaraz

**Head to head: Alcaraz leads 10-7 in 17 meetings.** The last meeting was 2026-04-12, when Sinner won the Monte-Carlo final 7-6(5) 6-3 on clay. Sets won are 26-25 to Alcaraz, so the sets are nearly level.

| Surface | Sinner | Alcaraz | Meetings |
|---|---|---|---|
| Hard | 3 | 7 | 10 |
| Clay | 2 | 3 | 5 |
| Grass | 2 | 0 | 2 |
| Finals | 4 | 5 | 9 |

**Latest meetings, newest first**
- Monte-Carlo F 2026 (clay): Sinner, 7-6(5) 6-3
- ATP Finals F 2025 (indoor hard): Sinner, 7-6(4) 7-5
- US Open F 2025 (hard): Alcaraz, 6-2 3-6 6-1 6-4
- Cincinnati F 2025 (hard): Alcaraz, Sinner retired at 0-5 in the first set
- Wimbledon F 2025 (grass): Sinner, 4-6 6-4 6-4 6-4
- Roland Garros F 2025 (clay): Alcaraz, 4-6 6-7(4) 6-4 7-6(3) 7-6(2)
- Rome F 2025 (clay): Alcaraz, 7-6(5) 6-1

**Current strength (our Elo, from `get_ratings`; ranks from `search_players`)**

| | Sinner | Alcaraz | Edge |
|---|---|---|---|
| Overall | 2407 | 2331 | Sinner, +76 |
| Hard | 2367 (277 matches) | 2265 (219 matches) | Sinner, +102 |
| Clay | 2209 (105 matches) | 2247 (119 matches) | Alcaraz, +38 |
| Grass | 2119 (44 matches) | 2135 (39 matches) | Alcaraz, +16 |
| ATP rank | 2 | 3 | |

**Edge by surface**
- **Hard:** The two measures disagree. Alcaraz leads the meetings 7-3, but Sinner has the much bigger Elo edge. Sinner has won the last two hard-court meetings, both indoors at the ATP Finals and the 2023 China Open semifinal aside, and Alcaraz took the US Open final before that.
- **Clay:** Alcaraz has a small edge. He leads 3-2 in meetings and is slightly ahead on Elo, but Sinner won the most recent one in Monte-Carlo. This is close to even.
- **Grass:** Too close to call. Sinner is 2-0 (Wimbledon 2022 round of 16 and the 2025 final), but Alcaraz is a touch ahead on Elo. Both grass ratings rest on fewer than 45 matches, and Djokovic is rated highest on grass.

**Is the record informative?** Only partly. Seventeen meetings is a decent sample, but 10-7 is close, not lopsided. The record is also old in places: 8 of the 17 meetings are from 2024 or earlier. Ratings should lead, and they favour Sinner overall and on hard courts. The 7-3 Alcaraz record on hard courts is a reason to look at matchup style, not a forecast.

**Caveats**
- The Cincinnati 2025 result is a retirement. It counts as an Alcaraz win but was not played out.
- Sinner's last match in the data is 2026-07-12, while Alcaraz played as recently as 2026-11-22. Sinner's ratings may be less current for that reason.

Data: `search_players`, `get_head_to_head`, `get_ratings` (overall, hard, clay, grass) | ATP, through 2026-12-01. I took ranks from `search_players` and did not call `get_rankings`.
