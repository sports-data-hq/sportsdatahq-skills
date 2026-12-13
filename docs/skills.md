# All skills

87 skills across nine sports, generated from `catalog.json`. Each links to its playbook. Install them all with `npx skills add sports-data-hq/sportsdatahq-skills`, or one with `--skill <name>`.

[Back to the README](../README.md)

## Any sport (modeling and data)

Plugin `sports-analytics-core`, 11 skills

| Skill | What it does | Try asking |
|---|---|---|
| [`backtesting`](../plugins/sports-analytics-core/skills/backtesting/SKILL.md) | Walk-forward fold design and historical tests with per-season results, baselines and intervals | "does my model actually work" |
| [`data-pipeline`](../plugins/sports-analytics-core/skills/data-pipeline/SKILL.md) | Scheduled pulls, prediction logs and drift alerts, plus the data checks (ids, seasons, duplicates, sample size) other skills use | "run my model every morning" |
| [`elo-engineering`](../plugins/sports-analytics-core/skills/elo-engineering/SKILL.md) | Build and tune Elo ratings for any sport, teams or individual players and fighters |  |
| [`feature-engineering`](../plugins/sports-analytics-core/skills/feature-engineering/SKILL.md) | Model features from game data without leakage: shift before rolling, every time |  |
| [`market-vs-model`](../plugins/sports-analytics-core/skills/market-vs-model/SKILL.md) | Odds as probabilities (conversion, margin removal) and a model's number beside the market's, as information | "our number vs the market tonight" |
| [`model-building`](../plugins/sports-analytics-core/skills/model-building/SKILL.md) | Build a prediction model with time-ordered validation, baselines and calibration | "predict who wins" |
| [`opening-vs-closing-line`](../plugins/sports-analytics-core/skills/opening-vs-closing-line/SKILL.md) | Where lines opened versus closed for one game or a date range, the move in points and fair probability, and the result against the close | "opening vs closing spread for every Week 13 game" |
| [`prediction-tracker`](../plugins/sports-analytics-core/skills/prediction-tracker/SKILL.md) | Log predictions and grade them: Brier score, log loss, calibration and closing-line comparison | "s forecasts and score it as games finish, for any sport, in plain wording: " |
| [`probability-calibration`](../plugins/sports-analytics-core/skills/probability-calibration/SKILL.md) | Check and correct predicted probabilities against outcomes, with sample sizes | "s probabilities, for any sport, in plain wording: " |
| [`season-pack-offline`](../plugins/sports-analytics-core/skills/season-pack-offline/SKILL.md) | Answers from the free season pack when no API key or server is set up yet, and names the season | "t have a key, can you still look at last season" |
| [`visualization`](../plugins/sports-analytics-core/skills/visualization/SKILL.md) | Charts for any result: shot maps, calibration plots, rating histories, as matplotlib code | "chart this" |

## Soccer

Plugin `soccer-data`, 8 skills

| Skill | What it does | Try asking |
|---|---|---|
| [`soccer-fpl-captain`](../plugins/soccer-data/skills/soccer-fpl-captain/SKILL.md) | FPL captain pick ranked by expected points, with the model's goal chance beside the market's | "who do I captain" |
| [`soccer-fpl-transfers`](../plugins/soccer-data/skills/soccer-fpl-transfers/SKILL.md) | FPL transfers over the next four gameweeks from minutes, xG per 90 and fixtures, with the hit cost | "who do I bring in" |
| [`soccer-match-preview`](../plugins/soccer-data/skills/soccer-match-preview/SKILL.md) | One-page preview: table and form, club Elo, xG for and against, lineups and the three-way line | "preview Arsenal vs Chelsea" |
| [`soccer-player-props-research`](../plugins/soccer-data/skills/soccer-player-props-research/SKILL.md) | Scorer, shots, assists and card prices by sportsbook, the market's probability and the player's record against them | "Haaland anytime scorer odds" |
| [`soccer-season-simulation`](../plugins/soccer-data/skills/soccer-season-simulation/SKILL.md) | Simulated finishing positions for a league: title, top four, relegation chances | "who wins the Premier League" |
| [`soccer-set-pieces`](../plugins/soccer-data/skills/soccer-set-pieces/SKILL.md) | Set pieces from event data: corners and free kicks, and what came from them | "how many goals do Arsenal score from corners" |
| [`soccer-team-style-profile`](../plugins/soccer-data/skills/soccer-team-style-profile/SKILL.md) | How a club plays: shot locations, xG, possession proxies and style against the league | "how do Brighton play" |
| [`soccer-xg-breakdown`](../plugins/soccer-data/skills/soccer-xg-breakdown/SKILL.md) | A match or season in xG: shot maps, the xG race, big chances, finishing against expected | "were Spurs unlucky" |

## Basketball

Plugin `basketball-data`, 12 skills

| Skill | What it does | Try asking |
|---|---|---|
| [`nba-dfs-lineup`](../plugins/basketball-data/skills/nba-dfs-lineup/SKILL.md) | Build a lineup under the cap from your salary file, with fantasy points from the market's per-player lines | "build my NBA daily fantasy lineup" |
| [`nba-fantasy-streaming`](../plugins/basketball-data/skills/nba-fantasy-streaming/SKILL.md) | Who to stream this week: games per team, back-to-backs and recent minutes | "who do I stream tonight" |
| [`nba-game-preview`](../plugins/basketball-data/skills/nba-game-preview/SKILL.md) | One-page preview: records, ratings, pace and efficiency, four factors, injuries and the line | "preview Celtics vs Knicks" |
| [`nba-line-movement`](../plugins/basketball-data/skills/nba-line-movement/SKILL.md) | How a basketball spread, total or moneyline moved by book, opening to closing, with the alternate-line ladders | "how did the Lakers line move" |
| [`nba-minutes-usage-redistribution`](../plugins/basketball-data/skills/nba-minutes-usage-redistribution/SKILL.md) | Who benefits when a player sits: minutes, shots and usage per teammate with and without him | "Embiid is out, who gets the minutes" |
| [`nba-pace-efficiency-matchup`](../plugins/basketball-data/skills/nba-pace-efficiency-matchup/SKILL.md) | Two teams side by side on pace, offensive and defensive rating per 100 and the four factors | " styles match up, in fan or analyst wording: " |
| [`nba-player-props-research`](../plugins/basketball-data/skills/nba-player-props-research/SKILL.md) | Prop lines by sportsbook, the player's record against his line, minutes context and movement | "Sengun rebounds line" |
| [`nba-season-odds`](../plugins/basketball-data/skills/nba-season-odds/SKILL.md) | Each NBA team's seed, play-in, playoff, title and draft lottery odds from our daily season simulation | "s chances over the rest of the season, in fan or analyst wording: " |
| [`nba-shot-quality`](../plugins/basketball-data/skills/nba-shot-quality/SKILL.md) | Shot quality by zone: attempts, makes and expected points per shot against actual results | "s or team" |
| [`ncaam-bracket-research`](../plugins/basketball-data/skills/ncaam-bracket-research/SKILL.md) | Before selection day, each team's chance of a tournament bid and of each seed line from our projected field; after it, team profiles from Elo, net rating, pace and four factors, with no picks | "s or women" |
| [`ncaam-game-preview`](../plugins/basketball-data/skills/ncaam-game-preview/SKILL.md) | One-page preview of a men's or women's college basketball game: Elo, pace and efficiency, four factors, venue and the market line | "s or women" |
| [`ncaam-player-props-research`](../plugins/basketball-data/skills/ncaam-player-props-research/SKILL.md) | Men's college basketball prop lines by book, the player's record against his line with minutes, and movement | "s college basketball player prop lines or how a player did against his line: " |

## Football

Plugin `american-football-data`, 13 skills

| Skill | What it does | Try asking |
|---|---|---|
| [`nfl-dfs-lineup`](../plugins/american-football-data/skills/nfl-dfs-lineup/SKILL.md) | Build a lineup under the cap from your salary file, from the market's per-player projections | "build my daily fantasy lineup" |
| [`nfl-epa-leaderboards`](../plugins/american-football-data/skills/nfl-epa-leaderboards/SKILL.md) | EPA leaderboards with the filters stated and sample sizes, excluding kneels, spikes and penalties | "who leads the league in EPA per play" |
| [`nfl-fantasy-draft-board`](../plugins/american-football-data/skills/nfl-fantasy-draft-board/SKILL.md) | Tiered draft board with value over replacement from last season, against the ADP you paste | "build me a draft board" |
| [`nfl-fantasy-start-sit`](../plugins/american-football-data/skills/nfl-fantasy-start-sit/SKILL.md) | Rank your players for the week from the market's per-player lines turned into fantasy points, with usage and matchup | "start or sit" |
| [`nfl-fantasy-trade-value`](../plugins/american-football-data/skills/nfl-fantasy-trade-value/SKILL.md) | Price both sides of a trade in rest-of-season points above replacement, with games left and byes | "is this trade fair" |
| [`nfl-fantasy-waivers`](../plugins/american-football-data/skills/nfl-fantasy-waivers/SKILL.md) | Waiver pickups ranked by snap-share trend, touches and depth-chart path, with no bid amounts | "best waiver adds this week" |
| [`nfl-fourth-down-review`](../plugins/american-football-data/skills/nfl-fourth-down-review/SKILL.md) | Fourth-down decisions: what teams did in each situation and what the numbers say | "what did the Lions do on fourth down" |
| [`nfl-game-preview`](../plugins/american-football-data/skills/nfl-game-preview/SKILL.md) | One-page preview: records, EPA and success rate, injuries, the line and what it implies | "preview Bills vs Chiefs" |
| [`nfl-injury-impact`](../plugins/american-football-data/skills/nfl-injury-impact/SKILL.md) | What an injury changes: depth chart, snap counts and with-and-without splits from play-by-play | "how bad is losing their LT" |
| [`nfl-line-movement`](../plugins/american-football-data/skills/nfl-line-movement/SKILL.md) | How an NFL spread, total or moneyline moved by book, with key numbers crossed, timing and the alternate-line ladders | "how did the Chiefs line move" |
| [`nfl-player-props-research`](../plugins/american-football-data/skills/nfl-player-props-research/SKILL.md) | Prop lines by sportsbook, the player's record against his line, movement and no-margin probability | "Mahomes passing yards number" |
| [`nfl-qb-efficiency`](../plugins/american-football-data/skills/nfl-qb-efficiency/SKILL.md) | Quarterback efficiency: EPA per dropback, success rate, completion over expected, air yards | "how efficient is Jordan Love" |
| [`nfl-weekly-usage-report`](../plugins/american-football-data/skills/nfl-weekly-usage-report/SKILL.md) | Weekly usage: snaps, targets, carries and red-zone work, and who absorbs a vacated role | "who do I start at flex" |

## Baseball

Plugin `baseball-data`, 10 skills

| Skill | What it does | Try asking |
|---|---|---|
| [`mlb-batter-spray-profile`](../plugins/baseball-data/skills/mlb-batter-spray-profile/SKILL.md) | Where a batter hits the ball: trajectory and field direction, with hit rates and counts | "Tatis spray chart" |
| [`mlb-dfs-stacks`](../plugins/baseball-data/skills/mlb-dfs-stacks/SKILL.md) | Stacks and lineups from your salary file, with implied team totals and hitter and pitcher projections | "build my MLB daily fantasy lineup" |
| [`mlb-fantasy-waivers`](../plugins/baseball-data/skills/mlb-fantasy-waivers/SKILL.md) | Waiver pickups by playing time over the last two weeks, then quality, with sample-size flags | "best hitters on the wire" |
| [`mlb-game-preview`](../plugins/baseball-data/skills/mlb-game-preview/SKILL.md) | One-page preview: records, run differential, our Elo, the starters' arsenals, injuries and the line | "MLB game preview" |
| [`mlb-line-movement`](../plugins/baseball-data/skills/mlb-line-movement/SKILL.md) | How an MLB moneyline, run line or total moved by book, opening to closing, with the alternate-line ladders | "how did the Dodgers line move" |
| [`mlb-pitcher-skill-change`](../plugins/baseball-data/skills/mlb-pitcher-skill-change/SKILL.md) | Has a pitcher changed? Pitch usage, velocity and whiff rate by pitch type across games or seasons | "is Cole" |
| [`mlb-player-props-research`](../plugins/baseball-data/skills/mlb-player-props-research/SKILL.md) | Strikeout, outs, hits, home run and total bases lines by sportsbook, with the record against the line and workload | "Skenes strikeout line tonight" |
| [`mlb-regression-candidates`](../plugins/baseball-data/skills/mlb-regression-candidates/SKILL.md) | Who is due to regress: results against steadier rates like BABIP, strikeouts, walks and home runs per fly | "is his hot start fake" |
| [`mlb-streaming-planner`](../plugins/baseball-data/skills/mlb-streaming-planner/SKILL.md) | Fantasy streaming plan for the week: probable starters, opponents and park context | "who do I stream Tuesday" |
| [`mlb-win-prob-swings`](../plugins/baseball-data/skills/mlb-win-prob-swings/SKILL.md) | The biggest win-probability swings of a game, plate appearance by plate appearance | "what flipped last night" |

## Hockey

Plugin `hockey-data`, 15 skills

| Skill | What it does | Try asking |
|---|---|---|
| [`nhl-advanced-stats`](../plugins/hockey-data/skills/nhl-advanced-stats/SKILL.md) | Corsi, Fenwick, xG, PDO, GSAx and the rest explained, with real numbers on request | "what is PDO" |
| [`nhl-daily-slate`](../plugins/hockey-data/skills/nhl-daily-slate/SKILL.md) | Tonight's slate: each game's market probability beside our model, ranked by the gap | "s on tonight" |
| [`nhl-dfs-lineup`](../plugins/hockey-data/skills/nhl-dfs-lineup/SKILL.md) | Build a lineup under the cap from your salary file, with line and power-play stacks | "build my hockey daily fantasy lineup" |
| [`nhl-fantasy-streamers`](../plugins/hockey-data/skills/nhl-fantasy-streamers/SKILL.md) | Who to stream: games in the window, goalie start share, ice time and power-play role | "goalie to stream" |
| [`nhl-game-preview`](../plugins/hockey-data/skills/nhl-game-preview/SKILL.md) | One-page preview: records and rest, the goalie matchup, key stats and the market probability | "Sabres vs Leafs tonight" |
| [`nhl-goalie-gsax-report`](../plugins/hockey-data/skills/nhl-goalie-gsax-report/SKILL.md) | Goalie quality on shot-quality numbers: GSAX, high-danger save rate, rolling form, workload and tandems | "is Hellebuyck actually elite" |
| [`nhl-odds-explorer`](../plugins/hockey-data/skills/nhl-odds-explorer/SKILL.md) | Prices across books as implied and fair probability, with line movement | "what are the books saying about Panthers tonight" |
| [`nhl-player-props-research`](../plugins/hockey-data/skills/nhl-player-props-research/SKILL.md) | Prop lines by sportsbook, the player's record against his line and movement, as information | "s prop line or stat for a game, in fan or analyst wording: " |
| [`nhl-player-scouting`](../plugins/hockey-data/skills/nhl-player-scouting/SKILL.md) | Player search, season stats, game logs, per-game rates and multi-season trends | "s points per game, a team" |
| [`nhl-playoff-simulation`](../plugins/hockey-data/skills/nhl-playoff-simulation/SKILL.md) | Playoff chances by simulation from the standings, the schedule left and team ratings | "will the Wings make the playoffs" |
| [`nhl-puckapi-tools`](../plugins/hockey-data/skills/nhl-puckapi-tools/SKILL.md) | Picks the right PuckAPI tool for a request and keeps track of credit cost | "which tool gives me shifts" |
| [`nhl-totals-model`](../plugins/hockey-data/skills/nhl-totals-model/SKILL.md) | A calibrated total-goals model for a game, compared with the market total as probability | "will tonight go over 6" |
| [`nhl-war-gar`](../plugins/hockey-data/skills/nhl-war-gar/SKILL.md) | Player value from shift data: RAPM ridge regression toward WAR and GAR | "who is the most valuable skater" |
| [`nhl-xg-model`](../plugins/hockey-data/skills/nhl-xg-model/SKILL.md) | Train an expected-goals model on shot locations and events, with walk-forward validation | "train an xG model" |
| [`nhl-xg-report`](../plugins/hockey-data/skills/nhl-xg-report/SKILL.md) | The expected-goals story of a team or game: who deserved to win, and finishing against expected | "s or game" |

## Tennis

Plugin `tennis-data`, 4 skills

| Skill | What it does | Try asking |
|---|---|---|
| [`tennis-head-to-head`](../plugins/tennis-data/skills/tennis-head-to-head/SKILL.md) | Two players' history: results by surface and round, sets and tiebreaks | " record against each other, in fan or analyst wording: " |
| [`tennis-match-preview`](../plugins/tennis-data/skills/tennis-match-preview/SKILL.md) | One-page preview: form, surface records, Elo by surface, head to head and the market | "Sinner vs Zverev tonight" |
| [`tennis-surface-form`](../plugins/tennis-data/skills/tennis-surface-form/SKILL.md) | Record, sets, tiebreaks and Elo by surface and season | "is Ruud a clay specialist" |
| [`tennis-tournament-simulation`](../plugins/tennis-data/skills/tennis-tournament-simulation/SKILL.md) | Title chances for a tournament from the draw and surface Elo | "who wins the French Open" |

## Golf

Plugin `golf-data`, 5 skills

| Skill | What it does | Try asking |
|---|---|---|
| [`golf-course-history`](../plugins/golf-data/skills/golf-course-history/SKILL.md) | A player's finishes and strokes versus the field at an event or course, set against current form | "Cantlay at Torrey" |
| [`golf-finish-simulation`](../plugins/golf-data/skills/golf-finish-simulation/SKILL.md) | Simulated finish chances (win, top 5, top 10, made cut) from strokes-versus-field ratings | "who is most likely to win this week" |
| [`golf-leaderboard-story`](../plugins/golf-data/skills/golf-leaderboard-story/SKILL.md) | The story of a tournament, round by round and hole by hole, with strokes versus the field | "what happened at Riviera" |
| [`golf-strokes-vs-field`](../plugins/golf-data/skills/golf-strokes-vs-field/SKILL.md) | Strokes versus the field per round, raw and adjusted for field strength, and by hole type | "is Scottie the best right now" |
| [`golf-tournament-preview`](../plugins/golf-data/skills/golf-tournament-preview/SKILL.md) | Tournament preview: course, form, course history, ratings and the winner market for the majors | "s on this week" |

## UFC and MMA

Plugin `mma-data`, 4 skills

| Skill | What it does | Try asking |
|---|---|---|
| [`ufc-card-preview`](../plugins/mma-data/skills/ufc-card-preview/SKILL.md) | A whole card on one page: records, our Elo and the market's probability for every bout | "preview UFC 325" |
| [`ufc-elo-baseline`](../plugins/mma-data/skills/ufc-elo-baseline/SKILL.md) | The Elo gap between two fighters as an expected win probability, beside the market as information | "what do the ratings say about Pereira vs Hill" |
| [`ufc-fight-preview`](../plugins/mma-data/skills/ufc-fight-preview/SKILL.md) | One-page fight preview: records by method, striking and grappling rates, Elo, opposition and the line | "Pimblett vs Gaethje" |
| [`ufc-fighter-profile`](../plugins/mma-data/skills/ufc-fighter-profile/SKILL.md) | A fighter's record by method, finish rates by method and round, career rates per 15 minutes, recent fights and ratings | "tell me about Pantoja" |

## Cricket

Plugin `cricket-data`, 5 skills

| Skill | What it does | Try asking |
|---|---|---|
| [`cricket-batter-vs-bowler`](../plugins/cricket-data/skills/cricket-batter-vs-bowler/SKILL.md) | Batter against bowler: balls, runs, dismissals and strike rate, with a warning when the sample is small | "Root vs Jadeja" |
| [`cricket-chase-win-probability`](../plugins/cricket-data/skills/cricket-chase-win-probability/SKILL.md) | Win probability through a run chase, over by over, with the swings and the required rate | "what are the chances of this chase" |
| [`cricket-match-preview`](../plugins/cricket-data/skills/cricket-match-preview/SKILL.md) | One-page preview of a match in any format: form, head to head, the ground, ratings and the market | "preview India vs Australia ODI" |
| [`cricket-phase-analysis`](../plugins/cricket-data/skills/cricket-phase-analysis/SKILL.md) | Runs, strike rate, economy, dots and wickets split by powerplay, middle and death overs | "how does he go in the powerplay" |
| [`cricket-venue-effects`](../plugins/cricket-data/skills/cricket-venue-effects/SKILL.md) | How a ground plays: innings totals, toss choices, batting first against chasing, phase scoring | "s par at this ground" |
