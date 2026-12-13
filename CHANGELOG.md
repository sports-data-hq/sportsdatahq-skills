# Changelog

What changed in the SportsDataHQ skills, newest first. Every sport's own repo carries the same skills, synced from here.

## 2.6.0 (2026-12-13)

A new first screen and a full skills index.

- New shared skill `opening-vs-closing-line`: where each game's moneyline, spread or total opened and closed, the move in points and fair probability, and the result against the closing line, for one game or every game in a date range (NFL, NBA, WNBA, college basketball, NHL). It uses the new `get_line_vs_close` tool.
- The README now opens with the install table for every client, one worked answer from the NFL skills, eight featured skills and a short FAQ. All earlier install, plugin and key details are kept further down.
- New `docs/skills.md` lists all 87 skills by sport with what each does and a sample question. `scripts/gen_skills_index.py` builds it from `catalog.json`, and `scripts/validate.py` fails if it is out of date.
- Skill copy no longer names sportsbook or DFS sites.
- New banner and social preview images.

## 2.5.0 (2026-12-03)

Four plugins are renamed after their sport instead of a league: `nhl-data` is now `hockey-data`, `nfl-data` is now `american-football-data`, `nba-data` is now `basketball-data` and `mlb-data` is now `baseball-data`. The skills inside are unchanged. If you installed an old name, uninstall it and install the new one (see the README).

## 2.4.1 (2026-12-03)

Every skill now ends its credits rules with one free-key line, and every link from a skill to a SportsDataHQ site carries `utm_source=skills`, the plugin and the skill name, so signups can be traced to the skill that sent them. `scripts/add_utm.py` adds both; `scripts/validate.py` fails on an untagged link. The README opens with the install command.

## 2.4.0 (2026-12-03)

Season odds for the NBA and a projected tournament field for college basketball, 86 skills in all.

- `nba-season-odds` (new): each NBA team's chance of every conference seed, a top-6 seed, the play-in, the playoffs, each playoff round and the title, with expected wins and draft lottery odds (first pick, top 4, average pick), from DunkAPI's new `get_season_projections` (5 credits), our simulation of the rest of the season run daily. Title odds are reported as a rough ranking, traded picks are not counted, and there are no futures prices to compare with.
- `ncaam-bracket-research` reads DunkAPI's new `get_projected_field` (5 credits) before selection day: each men's or women's team's chance of making the field by automatic bid or at large, and of each seed line, refreshed daily from December 1. After the bracket is out it keeps building team profiles from ratings and efficiency. It still makes no picks.

## 2.3.3 (2026-12-02)

`tennis-head-to-head` takes every meeting and "won N of the last M" from the head-to-head list it fetched, never from memory. `ufc-card-preview` keeps to its default budget (two fighter profiles, at most one line-movement call) unless asked to go deeper.

## 2.3.2 (2026-12-01)

`tennis-head-to-head`, `golf-finish-simulation`, `golf-strokes-vs-field` and `nhl-totals-model` now load on short follow-ups with no player, event or game named, then ask which one, instead of answering without the skill.

## 2.3.1 (2026-12-01)

40 skills now tell the agent to load them before calling any data tool, so questions reach the skill instead of going straight to the raw tools. `nhl-daily-slate` treats "the board" and "the full card" as hockey, and `ufc-fight-preview` loads on "who wins this fight" with no name given, then asks which bout.

## 2.3.0 (2026-12-01)

Fewer, sharper skills: 89 down to 85, so overlapping skills stop competing for the same questions.

- `odds-market-analysis` is now the "Odds math" part of `market-vs-model` (conversion, margin removal, the no-margin line).
- `walk-forward-validation` is now the "Walk-forward fold design" part of `backtesting`.
- `sports-data-preflight` is now the "Data checks" part of `data-pipeline`; every sport skill points there.
- `nhl-research-workflow` is removed.
- `visualization` now makes one clean chart card per point: a headline that states the finding, one accent colour, direct labels instead of a legend, and a source line with sample size. It no longer adds a footer of ours.
- Clearer descriptions for `ufc-fight-preview` (one bout) and `ufc-card-preview` (the whole card), `prediction-tracker`, `nhl-daily-slate`, `soccer-team-style-profile`, `backtesting`, `market-vs-model` and `data-pipeline`, so each loads on the questions it was written for.

## 2.2.5 (2026-11-27)

The `visualization` skill still adds its small "Built with SportsDataHQ Skills" footer, but now says so in its reply and leaves it off when asked. The core plugin's description and README say where the footer goes.

## 2.2.4 (2026-11-27)

`season-pack-offline` no longer writes the pack's credit line into content you publish; it tells you the pack licence asks for it. The core plugin's README says where the skills mention our own API.

## 2.2.3 (2026-11-27)

Every plugin now carries its own README (its skills, what data it sends and to which server), a LICENSE, an icon and a privacy policy link, so each one can be listed on its own in plugin directories. `scripts/directory_ready.py` regenerates them.

## 2.2.2 (2026-11-27)

Basketball backtests without look-ahead. DunkAPI's new `expected_points_point_in_time` is the same shot model fitted only on a league's earlier seasons. `nba-shot-quality` uses it for backtests and model features, and the `feature-engineering` leakage audit names it beside soccer's `xg_point_in_time`.

## 2.2.1 (2026-11-27)

Soccer backtests without look-ahead. StrikerAPI's new `xg_point_in_time` field is the same xG fitted only on a league's earlier seasons. `soccer-xg-breakdown` uses it for backtests and model features, and `feature-engineering` flags model values fitted on all history as leakage.

## 2.2.0 (2026-11-26)

Six new skills, 89 in all, and soccer skills that check the squad.
- College basketball, men's and women's (the basketball tools take `league: "ncaam"` or `"ncaaw"`): `ncaam-game-preview` (Elo, pace and efficiency, four factors, the market line; there is no college injury report, and it says so), `ncaam-bracket-research` (team profiles for tournament questions from ratings, efficiency and results; seeds and brackets are not in the data, and it makes no picks), and `ncaam-player-props-research` (men's only; women's college has no prop market). `nba-game-preview` now covers the NBA and WNBA and sends college games to `ncaam-game-preview`.
- Line movement: `nba-line-movement`, `nfl-line-movement` and `mlb-line-movement` show how a spread, total or moneyline moved by book from opening to closing, the capture times, key numbers in the NFL, and the alternate-line ladders. They describe the move and never say why or which side to take.
- `soccer-player-props-research` checks `get_availability` before reading a price: a player marked absent is flagged first. `soccer-xg-breakdown` can list who was missing from the squad. The tool cannot tell injury from suspension or selection, and the skills say so.
- College football is not here. None of the football tools reach college games, so no `ncaaf` skill was built.

## 2.1.2 (2026-11-26)

Soccer skills see who is out. StrikerAPI's new `get_availability` tool shows each player's last few matchday squads (started, came on, unused or missing), and marks a player absent after two or more missed squads. The FPL captain and transfer skills drop or flag absent players, and match previews list who is out for both clubs. There is no soccer injury report, so the skills say an absence can mean injury, suspension or selection.

## 2.1.1 (2026-11-26)

Fewer, sharper skills: 83, down from 89. Each one was kept only if it fires on the questions it's for and does something the plain tool calls don't.
- Removed `nhl-game-lookup`, `nhl-team-analysis`, `nl-to-query` and `sports-skill-router`: finding games, reading standings and routing questions are things Claude already does well with the tools.
- `nhl-goalie-analysis` is now part of `nhl-goalie-gsax-report` (workload, back-to-backs, rolling form, tandems), and `ufc-finish-profile` is part of `ufc-fighter-profile`.
- `nhl-advanced-stats` explains the metrics; `golf-tournament-preview` leaves single-player course history to `golf-course-history`; `cricket-venue-effects` answers "what's par here" and "does the toss matter".

## 2.1.0 (2026-11-26)

**Fantasy and DFS: 13 new skills.** Built on usage, injuries, depth charts, schedules and the market's per-player lines as projections; anything we don't hold (salaries, ADP, ownership, FPL prices) you paste in.
- NFL: `nfl-fantasy-start-sit`, `nfl-fantasy-waivers`, `nfl-fantasy-draft-board`, `nfl-fantasy-trade-value`, `nfl-dfs-lineup`.
- NBA: `nba-fantasy-streaming`, `nba-dfs-lineup`. MLB: `mlb-dfs-stacks`, `mlb-fantasy-waivers`. NHL: `nhl-fantasy-streamers`, `nhl-dfs-lineup`.
- Soccer: `soccer-fpl-transfers`, `soccer-fpl-captain`.
DFS skills build lineups under the cap from your salary file; they never advise on entries, contests or bankroll.

**Skills that fire when you ask.** Every description was rewritten and tested in Claude Code with each sport's MCP server connected, tuned on part of each skill's eval questions and scored on the rest. Every skill now ships evals: 10 questions it should answer, 10 near-misses it should leave alone, and 3 graded tasks.

**New skills**
- `soccer-player-props-research`: scorer, shots, shots on target, assists and card prices by sportsbook, the market's probability and the player's record against them.
- `mlb-player-props-research`: strikeouts, outs, hits, home runs, total bases and RBI lines, with the record against the line and workload.
- `ufc-card-preview`: a whole card on one page, with records, our Elo and the market's probability for every bout.
- `season-pack-offline`: answers from the free season pack when no API key or MCP server is set up yet.

**Better answers**
- Previews answer when a game isn't scheduled: the next meeting, the latest meeting and last season, or a labelled hypothetical, instead of stopping to ask.
- Props skills go past the raw hit rate: the spread across books, this season and last season separately, and a split for games like tonight's.
- Deeper UFC card, soccer xG, cricket, golf and tennis previews, each with a method section, a worked example and "not enough data" thresholds.
- Sequences such as the last five games are quoted in the order the tools return them, with dates.
- When a call is refused for credits, skills pass on the API's message and stop.

**Fixes from an audit against the live API**
- NFL advanced stats use the `tracking_*` and `charting_*` sources.
- NHL seasons are 8-digit ids (`20252026`).
- Search tools take `query` in hockey, football, golf and UFC; `get_pitch_mix` takes `pitcher_id`; playoff games are `game_type: playoff`.
- `nfl-game-preview` covers the NFL; there is no college parameter.

**Free season packs.** Each sport's repo now has the last completed season as CSV, with a Colab notebook that goes from the pack to the live API.

## 2.0.0 (2026-11-24)

One marketplace for nine sports: a plugin per sport (hockey, football, basketball, baseball, soccer, tennis, golf, UFC, cricket) and a shared analytics core. Game previews for every sport; NFL and NBA prop research and usage; soccer xG; a shared data preflight. Odds became information only across every skill.

## 1.x (2026-09 to 2026-11)

The hockey skills for PuckAPI: 28 skills for xG, goalies, player value, totals and research workflows; Codex and Gemini CLI support; the Claude Code plugin.
