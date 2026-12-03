# Balance verification

The input was an unheadered USA ROM, CRC32 `64A91E64`. The build was assembled twice, applied by an independent IPS decoder, and checked against the SNES header checksum.

| Area | What the checks covered |
| --- | --- |
| Invulnerability and contact | Original and patched hit timing, positive rectangle overlap, a separate crouch branch, and sword resolution before player contact |
| Movement | A matched quarry comparison kept the same position, jump, and pose traces for single-step movement, reversal, and attack input. The HP trace differed when the original rectangle registered a hit. |
| Experience | Flooring the normal 150% reward, a separate 150% scripted award increment, 16-bit saturation, and multiple promotions across original level thresholds |
| Rings | Final damage multipliers, four upkeep rates, eligible Healing time, cross-ring counter isolation, controller shortcuts, pause, depletion, and warm-save state reset |
| Regular enemies | Both native spawn tables were checked. Live comparisons covered ordinary targets in the Quarry, Ilvern Ruins, Clock Tower, and Galbalan's Island. The exact old and revised spawn stats appear in README.txt. |
| Economy | Native quote, affordability, and debit checks for eight price reductions, and the recharge transaction |
| Encounter pacing | Individual ringless clears across the 13 named bosses with stage-appropriate gear. Separate input routes demonstrate that mistiming, staying inside a hazard, and rushing into some encounters can still cause deaths. |
| Persistence | Native 8 KiB saves, original byte layout, reload from title, defeat flags, and quest awards on selected encounters |

The tests use emulator CPU fixtures and controller replays from individual encounters. They cover the cases recorded in [encounter balance](encounter-balance.md). The frame counts from these input replays describe the observed runs. Continuous campaign playthroughs, every ring and consumable combination in every boss arena, and physical hardware are outside the verification scope.

## Ring costs at 60 eligible gameplay ticks per second

| Ring | Effect | Cost |
| --- | --- | --- |
| Power | Adds 35% to a positive sword hit, rounded down with a minimum bonus of one | 3 RP per second |
| Shield | Applies 70% of incoming damage, rounded up | 2 RP per second |
| Time | Updates objects on three of four eligible ticks through the native Time dispatch | 4 RP per second |
| Healing | Restores 1 HP on the 30th eligible tick with at least 2 RP and missing health | 2 RP per successful HP |
| Protection | Applies 25% of incoming damage, rounded up | 8 RP per second |

The ongoing ring drain and Healing progress use independent counters. Switching rings preserves both partial counters. Time uses the native object update path and the measured rate applies to that path. Specific scripted and moving-object interactions have limited coverage.
