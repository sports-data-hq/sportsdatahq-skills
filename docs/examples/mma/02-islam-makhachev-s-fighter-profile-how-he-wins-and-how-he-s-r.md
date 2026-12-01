# Islam Makhachev's fighter profile: how he wins and how he's rated

> Asked in Claude Code on 2026-12-01 with the FighterAPI MCP server connected. Skill: `ufc-fighter-profile`. Tool calls: `search_fighters`, `get_fighter`, `get_fighter_fights`, `get_ratings`. Credits: about 13. Answers change as games are played; run it yourself for today's numbers.

**Islam Makhachev** | Welterweight (previously Lightweight) | age 35, height 70 in, reach 70.5 in, southpaw | record 18-1-0 in the UFC (19 UFC fights) | Eagles MMA

**How he wins** (counted from the fight rows)
- **Wins by method:** KO/TKO 3, submission 8, decision 7, so 11 of 18 wins are finishes (61%). Submissions are the largest group.
- **Round of finish:** 6 wins in round 1, 2 in round 2, and 3 later (round 3, 4 and 5). The other 7 wins went to the judges.
- **Loss:** 1 loss, a first-round KO/TKO to Adriano Martins at UFC 192 in October 2015. That makes 1 of 1 losses a finish (computed). It is a single fight, so it says little about durability.
- **Striking per 15 minutes:** 34.06 landed against 21.23 absorbed, a differential of about +12.8. Accuracy is 58% and defense 61.5%. He has 5 knockdowns.
- **Grappling per 15 minutes:** 3.22 takedowns at 54.5% accuracy, with 91.3% takedown defense. He attempts 0.87 submissions and holds control for 41.1% of fight time.
- **Style:** The rates back a grappling-led profile. His takedown volume is high, he has 8 submission wins, and he rarely gives up takedowns. He also out-lands what he absorbs on the feet.
- **Sample size:** The rates are built from 223 minutes of stat-sheet fight time.

**Last 5 fights** (newest first, as returned)
1. 2026-08-15, Ian Machado Garry, won by unanimous decision in round 5 (UFC 330, welterweight title fight)
2. 2025-11-15, Jack Della Maddalena, won by unanimous decision in round 5 (UFC 322, welterweight title fight)
3. 2025-01-18, Renato Moicano, won by submission in round 1 (UFC 311, lightweight title fight)
4. 2024-06-01, Dustin Poirier, won by submission in round 5 (UFC 302, lightweight title fight)
5. 2023-10-21, Alexander Volkanovski, won by KO/TKO in round 1 (UFC 294, lightweight title fight)

**How he's rated** (our Elo, built from UFC results only)
- **Rating:** Current 1736, which is also his peak. He started at 1500 in 2015.
- **Welterweight rank:** He is #1 of the top 15 welterweights active since 2025. #2 Kamaru Usman is at 1667, a gap of 69 points. #3 Carlos Prates is at 1648, and Machado Garry (#5) is at 1640 after losing to him.
- **Opposition:** Every fight since 2021 was against a ranked-caliber opponent. The rating gains from those fights are small, about 9 to 15 points each. This is because the pre-fight ratings already expected him to win.

**Read**
- Over his last 6 fights (since the Volkanovski rematch), 3 wins went the distance and 3 were finishes. The early-career finishes came against lower-rated opposition. Against top names he has tended to win by decision or late submission.
- His last two wins were decisions, with 29 and 22 significant strikes landed in those fights. The Machado Garry fight is his only recent fight where he absorbed more than he landed, 29 to 22, though he landed 7 takedowns.
- Because his rating is one pool across divisions, the welterweight rank mixes his lightweight results with two fights at 170. Two welterweight fights is a small sample.

Data: search_fighters, get_fighter, get_fighter_fights, get_ratings | UFC. Round and method splits were computed from the fight rows. I did not run a class finish-rate comparison because you didn't ask for one.
