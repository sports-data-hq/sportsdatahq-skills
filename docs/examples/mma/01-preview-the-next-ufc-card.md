# Preview the next UFC card

> Asked in Claude Code on 2027-01-01 with the FighterAPI MCP server connected. Skill: `ufc-card-preview`. Tool calls: `get_schedule`, `get_event`, `get_odds`, `get_ratings`, `get_fighter`. Credits: about 50. Answers change as games are played; run it yourself for today's numbers.

# UFC Fight Night: Rodriguez vs. Garcia
**Saturday, January 16, 2027, American Airlines Center, Dallas.** 14 bouts are posted, and only 2 have prices so far.

The main event is about even on the market. The co-main has a heavy market favorite that our plain Elo rating can't yet judge.

## Main event: Yair Rodriguez vs. Steve Garcia (featherweight, 5 rounds)

| | Rodriguez | Garcia |
|---|---|---|
| UFC record | 11-4, 1 no contest | 9-3 |
| Wins by KO / sub / decision | 4 / 1 / 6 | 8 / 0 / 1 |
| Age, reach, stance | 34, 71", orthodox | 34, 75", southpaw |
| Sig. strikes landed / absorbed per 15 min | 69.7 / 56.8 | 81.1 / 32.8 |
| Takedown defense | 59% | 86% |
| Elo (UFC fights) | 1616 (15) | 1585 (12) |
| Market, margin removed (4 books) | 48.1% | 51.9% |
| Plain Elo win chance | 54.4% | 45.6% |
| Our fuller model | 32.5% | 67.5% |

- **Rodriguez:** out 644 days. His last three: decision win over Patricio Pitbull (Apr 2025), submission loss to Brian Ortega (Feb 2024), KO loss to Alexander Volkanovski (Jul 2023).
- **Garcia:** out 216 days. His last three: KO loss to Diego Lopes (Jun 2026), KO win over David Onama (Nov 2025), decision win over Calvin Kattar (Jul 2025).
- **What stands out:** Garcia has the 4-inch reach edge and the better striking numbers, on 73 minutes of cage time to Rodriguez's 212. Our fuller model, which adds things like age, reach and striking differential to Elo, is far higher on Garcia than the market is.
- **Price age:** these lines were captured December 20, so check them again nearer the fight.

## Co-main: Daniel Rodriguez vs. Roberto Soldić (welterweight, 3 rounds)

- **Market:** Soldić 82.7%, Rodriguez 17.3%. This is one book only, captured December 31.
- **Ratings:** plain Elo has Rodriguez at 59.2% (1589 vs. 1524), and the fuller model has it near even (Soldić 52.8%). Soldić has only **one UFC fight**, so neither number says much. He is 22-4 as a pro.
- **Rodriguez:** turns 40 before fight night and was knocked out in 30 seconds by Uroš Medić in August. Before that he beat Kevin Holland (decision) and Santiago Ponzinibbio (KO).
- **Soldić:** 31, won a decision over Khaos Williams in October.

## Rest of the card
Percentages are for the first-named fighter. The number in brackets is UFC fights behind each Elo.

| Bout | Weight | Elo (fights) | Elo win % | Fuller model % |
|---|---|---|---|---|
| Njokuani vs. Bahamondes | WW | 1532 (12) / 1578 (12) | 43 | 34 |
| Neal vs. Curtis | WW | 1578 (15) / 1555 (13) | 53 | 54 |
| Ferreira vs. Mederos | LW | 1567 (18) / 1587 (6) | 47 | 28 |
| Zaynukov vs. Guaylupo | LW | 1539 (2) / 1520 (1) | 53* | 69 |
| Asplund vs. Saricam | HW | 1544 (4) / 1524 (1) | 53* | 78 |
| Urbina vs. Valentin | MW | 1462 (6) / 1495 (5) | 45 | 57 |
| Spann vs. Sutherland | HW | 1554 (19) / 1461 (4) | 63* | 60 |
| Coria vs. Aljarouj | FLW | 1533 (4) / 1480 (1) | 58* | 70 |
| Nzechukwu vs. Ellison | HW | 1540 (18) / 1456 (2) | 62* | 69 |
| Hughes vs. Kowalkiewicz | W-SW | 1514 (12) / not listed | n/a | 73 |
| Garza vs. Kazama | BW | 1487 (1) / not listed | n/a | 77 |
| da Lapa vs. McVey | MW | 1523 (1) / 1510 (4) | 52* | 52 |

\* Weak: at least one fighter has fewer than 5 UFC fights.  
"Not listed" means no UFC fight in 2026 or later.

**Closest on our fuller model:** da Lapa vs. McVey, Daniel Rodriguez vs. Soldić, and Neal vs. Curtis.

I pulled full records only for the top two fights. I can go deeper on any other bout, or rerun the prices once more books post.
