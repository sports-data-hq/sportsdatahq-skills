# Preview tonight's Jets at Bruins game

> Asked in Claude Code on 2026-12-01 with the PuckAPI MCP server connected. Skill: `nhl-game-preview`. Tool calls: none. Answers change as games are played; run it yourself for today's numbers.

I can't preview tonight's Jets at Bruins game yet. The sports data server (`sport`, the PuckAPI MCP) failed to connect this session, so none of its tools are available. The error was a 429 / `CLIENT_HTTP_NOT_IMPLEMENTED`. That means standings, schedule, goalie stats, team stats, odds, win probabilities and head-to-head data are all out of reach.

The preview skill says to use only tool data, so I haven't written one from memory. Anything I gave you would be unsourced. It could also be stale, since I can't confirm the schedule, the goalies or the injuries.

You could try one of these:
- **Retry the connection.** Run `/mcp` to reconnect the `sport` server. The 429 may be a rate limit that clears on its own. Also check that your API key is still valid. Then ask me again and I'll run the full preview, which costs about 39 credits. A light version without odds and head-to-head costs about 19.
- **Use web search instead.** I can pull a lighter, web-sourced summary of records, likely goalies and injuries. It would be less rigorous and wouldn't have the model probabilities or the market's fair odds.

Tell me which you'd like.
