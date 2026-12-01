# Preview the next UFC card

> Asked in Claude Code on 2026-12-01 with the FighterAPI MCP server connected. Skill: `ufc-card-preview`. Tool calls: `get_schedule`, `get_event`, `get_odds`, `get_ratings`, `get_fighter`. Credits: about 48. Answers change as games are played; run it yourself for today's numbers.

**UFC Fight Night: Adesanya vs Magomedov**, Sat Dec 5, 2026, ANB Arena, Riyadh. 13 bouts are live and one is canceled. The multi-book prices were captured Nov 21, and the single-book prices Nov 29–30. This is information only, not picks.

| Bout (class, rounds) | Elo (UFC fights) → exp. win | Market no-margin (books) | Gap (pts) |
|---|---|---|---|
| **Adesanya vs Magomedov** (MW, 5) | 1614 (19) / 1581 (7) → 54.7% | 59.9% / 40.1% (5; range 58.6–61.5) | -5.2 |
| **Machado Garry vs Amosov** (WW, 3) | 1640 (12) / 1559 (2) → 61.5% | 61.9% / 38.1% (5; range 60.9–62.5) | -0.5 (weak) |
| Riley vs G. Santos (FW, 3) | 1561 (3) / 1511 (4) → 57.1% | 54.3% / 45.7% (1) | +2.8 (weak) |
| Chokheli vs Dulatov (WW, 3) | 1521 (1) / 1545 (2) → 46.6% | 37.8% / 62.2% (1) | +8.8 (weak) |
| M. Santos vs Abdullaev (LW, 3) | 1586 (4) / 1523 (1) → 59.0% | 26.7% / 73.3% (1) | +32 (weak) |
| Tuchalov vs Cutelaba (LHW, 3) | 1519 (1) / 1510 (21) → 51.3% | 62.2% / 37.8% (1) | -10.9 (weak) |
| Satybaldiev vs Gnizditskiy (LHW, 3) | 1509 (2) / unrated | 56.4% / 43.6% (1) | n/a |
| Hussein vs Sosa (BW, 3) | 1521 (1) / 1538 (2) → 47.6% | 61.4% / 38.6% (1) | -13.8 (weak) |
| Rębecki vs Brener (LW, 3) | 1546 (10) / 1524 (7) → 53.2% | 54.3% / 45.7% (1) | -1.1 |
| Rodrigues vs Letho Duclos (MW, 3) | 1521 (1) / 1506 (2) → 52.2% | 45.7% / 54.3% (1) | +6.5 (weak) |
| Silva vs Filho (FLW, 3) | 1499 (12) / 1524 (7) → 46.4% | Silva price not posted | n/a |
| Andrusca vs Osmanli (BW, 3) | 1526 (1) / 1480 (1) → 56.6% | 56.4% / 43.6% (1) | +0.2 (weak) |
| Tulio vs Park (MW, 3) | 1543 (6) / 1561 (13) → 47.4% | line not posted | n/a |

Spivac vs Pinto (HW) is listed as canceled. A stale single-book price is still attached to it.

**Closest by market**
- Three bouts tie at 54.3%, each on a single book: Riley–Santos, Rębecki–Brener and Rodrigues–Duclos.
- Satybaldiev–Gnizditskiy and Andrusca–Osmanli follow at 56.4%, also on one book each.
- The main event (59.9%) is the closest bout with a real market behind it.
- Next come Hussein–Sosa (61.4%), Machado Garry–Amosov (61.9%), then Tuchalov–Cutelaba and Chokheli–Dulatov (62.2% each).
- Santos–Abdullaev is lopsided at 73.3%.

**Rating vs market gaps of 8+ points**
Every gap of 8 points or more rests on at least one Elo built on fewer than 5 UFC fights, so I'm not flagging any. The largest is Santos–Abdullaev: Elo leans Santos at 59%, while the market has Abdullaev at 73%. Abdullaev's rating comes from 1 fight and Santos's from 4. Santos's last fight was Dec 6, 2025, 364 days before this card. The schedule's separate pregame model (it adds age, reach and other inputs, with no market input) also has Santos at 75%.

**Main event: Adesanya vs Magomedov**
- **Adesanya (37):** he is 13-6 in the UFC with 5 KO/TKO wins. He last fought 252 days ago and is coming off three straight losses:
  - Mar 28, 2026: lost by KO/TKO, round 2, to Pyfer
  - Feb 1, 2025: lost by KO/TKO, round 2, to Imavov
  - Aug 17, 2024: lost by submission, round 4, to Du Plessis
- **Adesanya's rates:** he lands 60.5 significant strikes per 15 minutes at 48.4% accuracy, with 55.8% defense and 48.3 absorbed. He is switch-stance, with an 80-inch reach to Magomedov's 73 and a 2-inch height edge.
- **Magomedov (32):** he is 6-1 in the UFC and last fought 161 days ago:
  - Jun 27, 2026: beat Pereira by unanimous decision
  - Jul 26, 2025: beat Barriault by unanimous decision
  - Feb 1, 2025: lost to Page by unanimous decision
- **Magomedov's rates:** he lands 83.2 significant strikes per 15 minutes at 62.8% accuracy, but his defense is 45.4% and he absorbs 54.3. He is orthodox, and only 2 of his 6 wins are finishes.
- **Model view:** the schedule's pregame model has Adesanya at 36%, well below both the market (60%) and Elo (55%). Age is one input it uses that Elo doesn't.
- **Books:** the market opened at about 58.8% and has barely moved.
- **Length:** the model gives about a 40% chance it goes the distance. It is scheduled for five rounds.

**Co-main: Machado Garry vs Amosov**
- **Machado Garry (28):** he is 10-2, with 7 of his wins by decision and no KO/TKO losses. He last fought 112 days ago, a unanimous-decision loss to Makhachev in a title fight on Aug 15, 2026. Before that:
  - Nov 22, 2025: beat Muhammad by unanimous decision
  - Apr 26, 2025: beat Prates by unanimous decision
- **Machado Garry's rates:** he lands 64.4 significant strikes per 15 minutes at 53.7% accuracy and attempts 0.8 takedowns per 15 minutes.
- **Amosov (33):** he is 2-0 in the UFC, both by first- or second-round submission. He last fought 210 days ago:
  - May 9, 2026: beat Álvarez by submission, round 2
  - Dec 13, 2025: beat Magny by submission, round 1
- **Amosov's rates:** he has only 9 UFC minutes, so his rates (11.1 takedowns per 15 minutes, 61% control share) are unstable. His pro record is 30-1.
- **Model view:** the schedule model has Machado Garry at 76%, against the market's 62%.
- **Height:** Machado Garry is 75 inches to Amosov's 72, and their reaches are about equal.

**Flags**
- **Thin market:** every bout except the top two is priced by a single book.
- **Late change likely:**
  - Silva–Filho: Silva's price is missing and there is no open on his side.
  - Satybaldiev–Gnizditskiy: Gnizditskiy is unrated.
  - Tulio–Park: no line is posted.
  - The canceled Spivac–Pinto bout.
- **Long layoffs (over 365 days):** Gabriel Santos (664 days), Dulatov (504), Satybaldiev (469) and Park (406). Mairon Santos is at 364.
- **Quick turnarounds (under 60 days):** none that I found.
- **Line moves of 8+ points:** none. The largest is Satybaldiev, whose line went from even to -142 (+6.4 pts).
- **Weak ratings:** many fighters have Elo built on only 1–2 UFC fights. Treat those columns as soft.

Ratings are our Elo from UFC results alone. They don't see layoffs, age, weight cuts or style.

Data: get_schedule, get_event, get_odds, get_ratings, get_fighter | UFC, 2026
