# Which pitchers changed their pitch mix the most last season?

> Asked in Claude Code on 2026-12-01 with the FastballAPI MCP server connected. Skill: `mlb-pitcher-skill-change`. Tool calls: `get_leaders`, `get_pitch_mix`. Credits: about 55. Answers change as games are played; run it yourself for today's numbers.

I can't answer this league-wide. The tools only give one pitcher's arsenal at a time (`get_pitch_mix`, 5 credits per pitcher-season), and there's no league scan. I checked 5 of the top 15 in strikeouts for 2026, the season that just ended, against 2025 (regular season). Treat the ranking below as a sample, not the league's biggest changers.

I scored each pitcher's total usage shift as half the sum of the absolute changes in usage across pitch types. That's roughly the share of his pitches that moved to a different type.

| Pitcher | Shift | What changed (2025 → 2026 usage) | Pitches |
|---|---|---|---|
| Cam Schlittler, NYY | ~25% | Four-seam 54.8 → 44.2%. Cutter 13.2 → 26.0%. Sinker 7.2 → 19.2%. Slider 7.8 → 0.7%. Curve 14.9 → 9.7%. | 1,253 → 3,042 |
| Gavin Williams, CLE | ~18% | Four-seam 37.4 → 27.2%. Sweeper 19.7 → 28.4%. Sinker 6.6 → 15.2%. Cutter 14.0 → 5.8%. | 2,925 → 2,991 |
| Jacob Misiorowski, MIL | ~18% | Cutter 0 → 9.7%. Four-seam 55.2 → 63.3%. Slider 24.3 → 15.5%. Changeup 5.9 → 1.1%. | 1,164 → 2,647 |
| Dylan Cease, TOR | ~15% | Changeup 1.1 → 11.5%. Slider 41.0 → 30.1%. Four-seam 41.1 → 37.0%. | 3,044 → 2,896 |
| Cristopher Sanchez, PHI | ~2% | Basically unchanged: sinker, changeup and slider. | 2,897 → 3,157 |

- **Schlittler** moved the most. He nearly dropped his slider and shifted toward cutter and sinker. His 2025 sample is small, since he threw 1,253 pitches. His 2026 ERA was 1.95, with 239 strikeouts in 193.2 IP (`get_leaders`).
- **Williams** moved from four-seam and cutter to sweeper and sinker. His sweeper whiff rate stayed about 44% on 850 pitches in 2026.
- **Misiorowski** added a cutter (256 pitches). His four-seam whiff rate rose from 32.7% to 40.5%, and his average velocity rose from 98.8 to 100.1 mph.
- **Cease** went from almost no changeup (34 pitches) to 332, and it drew a 48.4% whiff rate.
- **Sanchez** is a useful control: he barely changed.

- **What the data can't say:** it doesn't show whether any of these shifts were deliberate or whether they held across starts. I didn't pull game-by-game data for that.
- **Velocity:** the tool's velocities run about 0.5 mph under the published figures.
- **Whiff rates:** these are per swing, and I didn't check swing counts. The small-sample pitches (Misiorowski's changeup, Schlittler's slider) are unstable.

I can check the other 10 pitchers from the strikeout list (about 100 credits) or look at specific names. Tell me which you'd prefer.

Data: get_leaders, get_pitch_mix | seasons 2025, 2026
