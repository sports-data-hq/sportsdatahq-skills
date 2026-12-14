<div align="center">

<img src="assets/banner.png" alt="87 agent skills for nine sports: soccer, basketball, football, baseball, hockey, tennis, golf, UFC and cricket" width="100%">

<a href="LICENSE"><img src="https://img.shields.io/github/license/sports-data-hq/sportsdatahq-skills?color=1f5f4a" alt="License: MIT"></a>
<a href="docs/skills.md"><img src="https://img.shields.io/badge/skills-87-1f5f4a" alt="Skills: 87"></a>
<a href="https://github.com/sports-data-hq/sportsdatahq-skills/releases"><img src="https://img.shields.io/github/v/release/sports-data-hq/sportsdatahq-skills?color=1f5f4a" alt="Release"></a>

</div>

# SportsDataHQ skills

87 agent skills for nine sports. Ask "preview Bills at Chiefs", "who should I captain this week" or "is this shot profile sustainable" and the skill pulls live data, shows the calls it made and reports sample sizes. Works in Claude Code, Codex, Cursor and Gemini CLI.

Soccer · Basketball · Football · Baseball · Hockey · Tennis · Golf · UFC · Cricket

<img src="assets/example-answer.png" alt="Claude Code answering which quarterbacks lead in EPA per dropback, with a table and sample sizes" width="720">

## Install

One line, any agent that reads skills:

```
npx skills add sports-data-hq/sportsdatahq-skills
```

| Your agent | Install |
|---|---|
| Any agent (Claude Code, Cursor, Codex, Gemini CLI and others) | `npx skills add sports-data-hq/sportsdatahq-skills` |
| Claude Code plugins | `/plugin marketplace add sports-data-hq/sportsdatahq-skills`, then `/plugin install soccer-data@sportsdatahq` |
| Gemini CLI (MCP servers for all nine sports) | `gemini extensions install https://github.com/sports-data-hq/sportsdatahq-skills` |
| Codex, Cursor | Add this repo as a plugin marketplace. It ships `.agents/plugins/marketplace.json` for Codex and `.cursor-plugin/marketplace.json` for Cursor. |

Just one skill: `npx skills add sports-data-hq/sportsdatahq-skills --skill nfl-game-preview`.

Free to try: 500 credits a month per sport, signed in on the first call. No key yet? `season-pack-offline` answers from a free season of data.

## See it work

You ask a plain question. The skill loads, calls the sport's tools, and reports the sample sizes.

```
You:    Which quarterbacks lead in EPA per dropback this season?
Claude: [nfl-epa-leaderboards] calls get_player_leaders (about 15 credits)

        Brock Purdy leads at about 0.33 EPA per dropback, ahead of Joe Burrow
        at 0.24. The data has no per-dropback column, so I computed the rate.

        1  Brock Purdy, SF       0.33   304 dropbacks   10 games
        2  Joe Burrow, CIN       0.24   420 dropbacks   11 games
        3  Trevor Lawrence, JAX  0.21   355 dropbacks   11 games

        Goff and Prescott are essentially tied. Purdy's lead rests on 304
        dropbacks. Nothing is opponent-adjusted.
```

Run on Dec 1, 2026. Answers change as games are played. [Full answer](docs/examples/nfl/03-which-quarterbacks-lead-in-epa-per-dropback-this-season.md) and [examples from every sport](docs/examples/README.md), each with the skill, the tools it called and the credits it used.

## Featured skills

| Sport | Skill | What you get |
|---|---|---|
| Soccer | [`soccer-xg-breakdown`](plugins/soccer-data/skills/soccer-xg-breakdown/SKILL.md) | A match or season in xG: shot maps, the xG race, big chances, finishing against expected |
| Soccer | [`soccer-fpl-captain`](plugins/soccer-data/skills/soccer-fpl-captain/SKILL.md) | Fantasy Premier League captain options ranked by expected points |
| Football | [`nfl-fantasy-draft-board`](plugins/american-football-data/skills/nfl-fantasy-draft-board/SKILL.md) | Tiered fantasy draft board built against the ADP you paste |
| Football | [`nfl-fourth-down-review`](plugins/american-football-data/skills/nfl-fourth-down-review/SKILL.md) | Fourth-down decisions: what teams did in each situation and what the numbers say |
| Basketball | [`nba-shot-quality`](plugins/basketball-data/skills/nba-shot-quality/SKILL.md) | Shot quality by zone: expected points per shot against actual results |
| Hockey | [`nhl-xg-model`](plugins/hockey-data/skills/nhl-xg-model/SKILL.md) | Train an expected-goals model on shot locations, with walk-forward validation |
| Any sport | [`elo-engineering`](plugins/sports-analytics-core/skills/elo-engineering/SKILL.md) | Build and tune Elo ratings for teams, players or fighters |
| Any sport | [`season-pack-offline`](plugins/sports-analytics-core/skills/season-pack-offline/SKILL.md) | Answers from a free season of data, no key needed |

Every skill, with what it does and a sample question: [docs/skills.md](docs/skills.md).

If it saved you time, a star helps others find it.

## FAQ

**What data do the skills use?** Live data from the SportsDataHQ APIs, one per sport, reached through MCP servers. A skill is a short playbook (when to use it, the calls to make, the output format, the rules). Nothing runs on your machine.

**What does it cost?** Free to start: 500 credits a month per sport, or 1,000 on one SportsDataHQ key for all nine. The credit cost of each call is listed in the skill. Paid plans start at $19 a month ([pricing](https://sportsdatahq.com/pricing?utm_source=github&utm_medium=readme&utm_campaign=core)).

**Which clients work?** Claude Code, Codex, Cursor and Gemini CLI, plus any agent that reads `SKILL.md` files through `npx skills`.

**Can I use it offline or without a key?** The `season-pack-offline` skill answers from the last completed season as CSV, with no key and no server. Live questions need the API.

**Are the skills read-only?** Yes. Every skill only reads data; none moves money. `catalog.json` lists each one with its plugin and flags.

## Install details

Which setup?

| You want | Do this | Free each month |
|---|---|---|
| One sport | Install its plugin below; it signs you in on the first call | 500 credits |
| Several sports, one key | A [SportsDataHQ key](https://app.sportsdatahq.com/signup?utm_source=github&utm_medium=skills&utm_campaign=core), with each sport pointed at `https://mcp.sportsdatahq.com/mcp/<sport>` | 1,000 credits |
| Data to build your own model | [A free season of CSVs per sport](https://sportsdatahq.com/data?utm_source=github&utm_medium=skills&utm_campaign=free-data), each with a Colab notebook. No key | unlimited |

In Claude Code, add the marketplace once, then install the sports you want:

```
/plugin marketplace add sports-data-hq/sportsdatahq-skills
/plugin install american-football-data@sportsdatahq
/plugin install sports-analytics-core@sportsdatahq
```

**Renamed Dec 2026:** `nhl-data` is now `hockey-data`, `nfl-data` is now `american-football-data`, `nba-data` is now `basketball-data` and `mlb-data` is now `baseball-data`. If you installed an old name, swap it for the new one, for example:

```
/plugin uninstall nhl-data@sportsdatahq
/plugin install hockey-data@sportsdatahq
```

| Plugin | Sport | Data API (MCP server) |
|---|---|---|
| `soccer-data` | Soccer (17 leagues and cups) | StrikerAPI |
| `basketball-data` | Basketball (NBA, WNBA, college, NBL) | DunkAPI |
| `american-football-data` | Football (NFL, college, FCS) | EndzoneAPI |
| `baseball-data` | Baseball (MLB, college) | FastballAPI |
| `hockey-data` | Hockey (NHL, PWHL, junior and minor leagues) | PuckAPI |
| `tennis-data` | Tennis (ATP, WTA) | AcesAPI |
| `golf-data` | Golf (PGA Tour, LPGA, LIV, DP World, Korn Ferry) | BirdieAPI |
| `mma-data` | UFC, PFL, Bellator | FighterAPI |
| `cricket-data` | Cricket (Tests, ODIs, T20s, IPL, BBL and more) | YorkerAPI |
| `sports-analytics-core` | Any sport: modeling, backtesting, calibration, Elo, charts | (uses the sport's server) |

**Keys (free, no card):** each sport plugin connects that sport's API and signs you in on the first call, with 500 free credits a month; nothing to set up first. Prices from $19 a month: [sportsdatahq.com/pricing](https://sportsdatahq.com/pricing?utm_source=github&utm_medium=readme&utm_campaign=core). Or create the account first: [PuckAPI](https://puckapi.com/signup?utm_source=github&utm_medium=skills&utm_campaign=hockey-data), [EndzoneAPI](https://endzoneapi.com/signup?utm_source=github&utm_medium=skills&utm_campaign=american-football-data), [DunkAPI](https://dunkapi.com/signup?utm_source=github&utm_medium=skills&utm_campaign=basketball-data), [FastballAPI](https://fastballapi.com/signup?utm_source=github&utm_medium=skills&utm_campaign=baseball-data), [StrikerAPI](https://strikerapi.com/signup?utm_source=github&utm_medium=skills&utm_campaign=soccer-data), [AcesAPI](https://acesapi.com/signup?utm_source=github&utm_medium=skills&utm_campaign=tennis-data), [BirdieAPI](https://birdieapi.com/signup?utm_source=github&utm_medium=skills&utm_campaign=golf-data), [FighterAPI](https://fighterapi.com/signup?utm_source=github&utm_medium=skills&utm_campaign=mma-data), [YorkerAPI](https://yorkerapi.com/signup?utm_source=github&utm_medium=skills&utm_campaign=cricket-data).

**Working across sports?** Use [one SportsDataHQ key for all nine](https://app.sportsdatahq.com/signup?utm_source=github&utm_medium=skills&utm_campaign=core), with 1,000 free credits a month: point each sport at `https://mcp.sportsdatahq.com/mcp/<sport>` (nhl, nfl, nba, mlb, soccer, tennis, golf, mma, cricket). Those servers have the same tools the skills call.

**See them work:** [example answers](docs/examples/README.md) from every sport on live data, each with the skill, the tools it called and the credits it used. What's new: [CHANGELOG](CHANGELOG.md). Fantasy and DFS skills also have their own repo: [sports-data-hq/fantasy-sports-skills](https://github.com/sports-data-hq/fantasy-sports-skills).


### Codex, Cursor, Gemini

- **Codex** reads `.agents/plugins/marketplace.json` (one plugin per sport).
- **Cursor** reads `.cursor-plugin/marketplace.json`.
- **Gemini CLI**: `gemini extensions install https://github.com/sports-data-hq/sportsdatahq-skills` adds all nine MCP servers (set each `<BRAND>_API_KEY`).

## Rules every skill follows

- Call the tools; never answer from memory.
- Name the tool call behind each number and the sample size behind each rate.
- State the season convention (it differs by sport).
- Say "not enough data" instead of guessing.
- Market prices are shown as information only. Skills do not recommend wagers.

## Contributing

Each skill lives in `plugins/<plugin>/skills/<name>/` with a `SKILL.md` and `evals/evals.json` (task checks and trigger queries with near-miss negatives). Run `python scripts/validate.py` before a pull request; CI runs it and Claude Code's plugin validator. After adding or renaming a skill, run `python scripts/catalog.py` and `python scripts/gen_skills_index.py` to refresh `catalog.json` and [docs/skills.md](docs/skills.md).

## License

MIT

## Independence

Independent: SportsDataHQ and its sport brands (PuckAPI, DunkAPI, EndzoneAPI, FastballAPI, StrikerAPI, AcesAPI, BirdieAPI, FighterAPI, YorkerAPI) are not affiliated with or endorsed by the NHL, NBA, NFL, MLB, the NCAA or any other league, team or governing body. League and team names describe the data only.

