# v2.6.0

**87 agent skills for nine sports, with a new front page.**

- The README now opens with one install table for Claude Code, Codex, Cursor and Gemini CLI, a worked answer, eight featured skills and a short FAQ.
- New [skills index](skills.md): all 87 skills by sport, what each does and a sample question. Generated from `catalog.json`, and the validator fails if it goes stale.
- New skill `opening-vs-closing-line`: where lines opened and closed and how games settled against the close, for one game or a date range (NFL, NBA, WNBA, college basketball, NHL).
- Plugins are named after the sport: `hockey-data`, `american-football-data`, `basketball-data` and `baseball-data` replace the league names. If you installed an old name, uninstall it and install the new one.
- `nba-season-odds` and a projected tournament field in `ncaam-bracket-research`.
- Triggers are sharper: 40 skills now load before any data tool is called, and several load on short follow-ups with no name given.
- Every skill links to a free key and carries a tagged link back to the API it uses.
- Skill copy uses neutral wording; no sportsbook or DFS site names.

Install: `npx skills add sports-data-hq/sportsdatahq-skills`

Full list: [CHANGELOG](../CHANGELOG.md).
