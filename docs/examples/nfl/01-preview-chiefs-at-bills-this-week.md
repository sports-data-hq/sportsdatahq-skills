# Preview Chiefs at Bills this week

> Asked in Claude Code on 2026-12-01 with the EndzoneAPI MCP server connected. Skill: `nfl-game-preview`. Tool calls: `get_schedule`, `get_standings`, `get_head_to_head`, `get_injuries`. Credits: about 22. Answers change as games are played; run it yourself for today's numbers.

**There's no Chiefs at Bills game this week.** They already played in Week 12, and Buffalo won 13–10 at Highmark on Thanksgiving night (Nov 26). Neither schedule lists a rematch in the next 30 days. So this is a recap of that game plus what each team actually plays this week.

**Last meeting: KC 10, BUF 13** (Week 12, 2026-11-26; `get_head_to_head`)
- The closing line was Bills -3 (spread_line 3 from the home side), with a total of 46.5. The game finished at 23 total points.
- Both teams were on 4 days' rest. Mahomes and Allen started.
- Before that, Buffalo also won 28–21 in Week 9 of 2025. The Chiefs won the 2025-01-26 AFC title game 32–29.
- Head-to-head since 2008 is BUF 13, KC 11 (24 games, `get_head_to_head`). That's a weak predictor, so I'd treat it as background only.

**Records after Week 12** (`get_standings`, 11 games each)
- **BUF 10-1:** W7 streak, 5-0 away, point differential +108 (326 PF, 218 PA). They're the AFC's #1 seed.
- **KC 8-3:** L1 (the loss to Buffalo), 5-0 at home, point differential +105 (281 PF, 176 PA). They're the AFC's #5 seed, second in the AFC West.

**This week's real games** (`get_schedule`)
- **KC at LA Rams**, Thu Dec 3, 8:15 PM ET, SoFi Stadium (dome).
  - The line is KC -1.5 with a total of 43.5 (moneyline KC -118, LA +100).
  - Our Elo model gives the Rams 64.9%, which is far from the market's near pick'em price. The Elo model doesn't use betting lines. I didn't pull the no-margin market probability, so I can't put the two side by side.
  - The Rams are 7-4 on a 5-game win streak.
- **BUF at NE**, Sun Dec 6, 4:25 PM ET, Gillette Stadium.
  - The line is BUF -10 with a total of 42.5 (moneyline BUF -513, NE +392).
  - Elo gives Buffalo 63.8%, again well below the market's price.
  - The Patriots are 6-5 and lead the AFC East's 3-0 division record.

**Injuries** (`get_injuries`, latest report is Week 12, so it predates this week's practices)
- **KC:** T Jaylon Moore (ankle), RB Kenneth Walker III (groin) and DT Omarr Norman-Lott (knee) were Out. TE Noah Gray and DT Peter Woods were Questionable.
- **BUF:** CB Christian Benford, TE Dalton Kincaid, LB Dorian Williams, G O'Cyrus Torrence and DE T.J. Sanders were all Questionable and limited.
- These are a week old, so check the Week 13 report before relying on them.

**Data:** `get_schedule` (KC, BUF), `get_standings`, `get_head_to_head`, `get_injuries` | season 2026, weeks 12–13.

I skipped efficiency (EPA/success rate) and the market win probability, since there's no upcoming KC-BUF game to preview. If you want a full preview of KC at the Rams or Bills at the Patriots, I can run the whole workflow on either.
