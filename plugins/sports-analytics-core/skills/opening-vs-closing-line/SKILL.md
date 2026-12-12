---
name: opening-vs-closing-line
description: "Use when the user asks where a game's line opened versus where it closed, or how lines moved and settled across many games, for the NFL, NBA, WNBA, college basketball or NHL: 'opening vs closing spread for every Week 13 game', 'how much did NBA totals move this month', 'how often does the line move toward the result', 'closing line vs final score for the Bills season', 'did the puck line move before the game', 'average open to close move'. Calls get_line_vs_close for one game or a date range and reports open, close, the move in points and fair probability, and the result against the close. Market data only: no picks, stakes or payouts. Not for one book's line at a chosen time (get_line_at_time in your sport's line-movement skill), every capture of one game (your sport's line-movement skill) or comparing a model to the market (see market-vs-model)."
metadata:
  version: 1.0.0
  author: SportsDataHQ
---

# Opening vs closing line

Where each game's moneyline, spread or total opened, where it closed, how far it moved, and how the game settled against the closing line. For one game, or every game with sportsbook lines in a date range. Information about the market only.

## Before you start
- Tools come from your sport's SportsDataHQ MCP server: the NFL, the NBA (with `league` wnba, ncaam or ncaaw for those) and the NHL. Lines and results change; always call, never recall.
- For anything across a season or many games, apply the data checks in data-pipeline first (one league, the season convention, enough data).
- The opening line is each book's first capture before the start; the closing line is its last capture before the start. Captures are hourly in the four days before the start, so the open is our first capture, not necessarily the book's very first posted number.

## Default path
1. **Range or game.** For a stretch of games call `get_line_vs_close(market, from_date, to_date)` (10 credits for every 25 games returned, up to 100 a call; pass `offset` = `range.next_offset` for the next page). For one game call `get_line_vs_close(market, game_id)` (5 credits); find the id with the sport's schedule or games tool.
2. **Market.** `moneyline`, `spread` (the puck line in hockey) or `total`. Ask which one if the user did not say; run each separately if they want all three.
3. **One book.** Pass `bookmaker` when the user names one; otherwise the answer is the median across books holding both an open and a close.
4. **Summarise.** A range answer has `summary`: games, lines moved, the average and average absolute move, and `share_moved_toward_result` over `moves_graded`.

## How to read it
- **Move:** `line_change` is close minus open in points (a spread is the home side's line, so a negative change means the home side became a bigger favourite). For a moneyline read `fair_probability_change`: fair probability has the margin taken out, implied probability keeps it.
- **Result:** `result` is graded against the median closing line, the same rule get_odds uses: `home_covered` (spread), `over` (total), `winner` (moneyline); null is a push.
- **Toward the result:** `moved_toward_result` says whether the open-to-close move went toward what happened. Games where nothing moved or the result landed on the opening number are not graded. Report the share with its count ("17 of 27"), never as a percentage alone.
- **Small samples:** a week of games is a few dozen moves. Say the count and that a share from under about 100 graded games swings widely.
- **Null prices:** some captures keep a spread or total's points without a price; their probabilities are null. Say so rather than filling them in.

## Output template
```
<league> <market>, <from> to <to> | <n> games (<books> books median)
Summary: <lines moved> of <games> moved, average move <x> (absolute <y>), toward the result <a> of <b> graded
Largest moves: <away at home: open -> close, result>, up to five, in the order returned
Data: get_line_vs_close | league <x>, market <m>, <dates>
```

## Rules
- Information only: no picks, leans, stakes, payouts or sportsbook links. If the user asks what to take, say this skill describes how the market moved and settled and offer the data instead.
- Never call a move "sharp" or "public" money: the data holds prices, not who placed them.
- Every number names its tool; lists match the rows the tool returned, in its order.
- Not enough data: a range with no games with lines answers empty; say so and do not widen the range without asking.
- Out of credits: if a call is refused for credits, pass on the API's message as it comes (it says when free credits refill and how to add more), and stop; don't retry or switch tools to get around it.
- No key, or the server is not connected: say so once and give the free key (no card): https://app.sportsdatahq.com/signup?utm_source=skills&utm_medium=sports-analytics-core&utm_campaign=opening-vs-closing-line
