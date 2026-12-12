<div align="center">

# SportsDataHQ skills

Independent: SportsDataHQ and its sport brands (PuckAPI, DunkAPI, EndzoneAPI, FastballAPI, StrikerAPI, AcesAPI, BirdieAPI, FighterAPI, YorkerAPI) are not affiliated with or endorsed by the NHL, NBA, NFL, MLB, the NCAA or any other league, team or governing body. League and team names describe the data only.

**Claude skills for nine sports.** Game previews, player and team research, and each sport's standard metrics, with every number pulled live from the SportsDataHQ APIs.

Soccer · Basketball · Football · Baseball · Hockey · Tennis · Golf · UFC · Cricket

```
npx skills add sports-data-hq/sportsdatahq-skills
```

[Install](#install) · [Skills](#skills) · [How it works](#how-it-works) · [Rules](#rules-every-skill-follows) · [Other tools](#codex-cursor-gemini)

</div>

```
You:    "Preview Bills at Chiefs this Sunday"
Claude: [nfl-game-preview] records and form, EPA and success rate, injuries,
        the line and the market's no-margin probability, one page,
        every number tied to the call that produced it
```

## Install

Any agent (Claude Code, Cursor, Codex, Gemini CLI and others), one line:

```
npx skills add sports-data-hq/sportsdatahq-skills
```

**Which setup?**

| You want | Do this | Free each month |
|---|---|---|
| One sport | Install its plugin below; it signs you in on the first call | 500 credits |
| Several sports, one key | A [SportsDataHQ key](https://app.sportsdatahq.com/signup?utm_source=github&utm_medium=skills&utm_campaign=core), with each sport pointed at `https://mcp.sportsdatahq.com/mcp/<sport>` | 1,000 credits |
| Data to build your own model | [A free season of CSVs per sport](https://sportsdatahq.com/data?utm_source=github&utm_medium=skills&utm_campaign=free-data), each with a Colab notebook. No key | unlimited |

Or in Claude Code, add the marketplace once, then install the sports you want:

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

**No key yet?** The `season-pack-offline` skill answers from a free season of data first, so you can try any sport before signing up.

**See them work:** [example answers](docs/examples/README.md) from every sport on live data, each with the skill, the tools it called and the credits it used. What's new: [CHANGELOG](CHANGELOG.md). Fantasy and DFS skills also have their own repo: [sports-data-hq/fantasy-sports-skills](https://github.com/sports-data-hq/fantasy-sports-skills).

Just one skill: `npx skills add sports-data-hq/sportsdatahq-skills --skill nfl-game-preview`.

## Skills

**Shared:** `market-vs-model` (odds as probabilities, and the market's no-margin probability beside a model's, as information), `opening-vs-closing-line` (where lines opened and closed and how games settled against the close, one game or a date range, NFL, NBA and NHL), `prediction-tracker`, `model-building`, `feature-engineering`, `backtesting` (walk-forward folds included), `probability-calibration`, `elo-engineering`, `visualization`, `data-pipeline` (also the data checks: ids, season conventions, duplicates, enough data).

| Sport | Skills |
|---|---|
| Soccer | `soccer-match-preview`, `soccer-xg-breakdown`, `soccer-season-simulation`, `soccer-team-style-profile`, `soccer-set-pieces` |
| Basketball | `nba-game-preview`, `nba-player-props-research`, `nba-minutes-usage-redistribution`, `nba-shot-quality`, `nba-pace-efficiency-matchup`, `nba-season-odds`, `ncaam-bracket-research` |
| Football | `nfl-game-preview`, `nfl-player-props-research`, `nfl-weekly-usage-report`, `nfl-fourth-down-review`, `nfl-epa-leaderboards`, `nfl-qb-efficiency`, `nfl-injury-impact` |
| Baseball | `mlb-game-preview`, `mlb-regression-candidates`, `mlb-pitcher-skill-change`, `mlb-streaming-planner`, `mlb-batter-spray-profile`, `mlb-win-prob-swings` |
| Hockey | `nhl-game-preview`, `nhl-player-props-research`, `nhl-daily-slate`, `nhl-advanced-stats`, `nhl-xg-model`, `nhl-war-gar`, `nhl-player-scouting`, `nhl-playoff-simulation`, `nhl-totals-model`, `nhl-odds-explorer`, `nhl-puckapi-tools`, `nhl-goalie-gsax-report`, `nhl-xg-report` |
| Tennis | `tennis-match-preview`, `tennis-head-to-head`, `tennis-tournament-simulation`, `tennis-surface-form` |
| Golf | `golf-tournament-preview`, `golf-strokes-vs-field`, `golf-course-history`, `golf-finish-simulation`, `golf-leaderboard-story` |
| UFC | `ufc-fight-preview`, `ufc-elo-baseline`, `ufc-fighter-profile` |
| Cricket | `cricket-match-preview`, `cricket-phase-analysis`, `cricket-chase-win-probability`, `cricket-venue-effects`, `cricket-batter-vs-bowler` |

`catalog.json` lists every skill with its plugin and flags (all read-only; none move money).

## How it works

A skill is a short playbook: when to use it, the default sequence of tool calls (with their credit costs), the output format, and the rules. Claude loads it when your request matches, then calls the sport's MCP tools for live data. No code to install; nothing runs on your machine.

## Rules every skill follows

- Call the tools; never answer from memory.
- Name the tool call behind each number and the sample size behind each rate.
- State the season convention (it differs by sport).
- Say "not enough data" instead of guessing.
- Sportsbook prices are information about the market. No picks, no stake sizing, no bet links.

## Codex, Cursor, Gemini

- **Codex** reads `.agents/plugins/marketplace.json` (one plugin per sport).
- **Cursor** reads `.cursor-plugin/marketplace.json`.
- **Gemini CLI**: `gemini extensions install https://github.com/sports-data-hq/sportsdatahq-skills` adds all nine MCP servers (set each `<BRAND>_API_KEY`).

## Contributing

Each skill lives in `plugins/<plugin>/skills/<name>/` with a `SKILL.md` and `evals/evals.json` (task checks and trigger queries with near-miss negatives). Run `python scripts/validate.py` before a pull request; CI runs it and Claude Code's plugin validator.

## License

MIT
