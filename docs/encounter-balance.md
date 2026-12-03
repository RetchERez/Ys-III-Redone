# Encounter balance evidence

All samples use the verified USA revision. The jobs start from a matching movie frame or a saved position. Equipment and stats are set once at the start of a controlled fight when a comparable route requires it. Technical runs that hold HP fixed are excluded from balance judgments.

## Early, middle, and late pacing spot checks

These focused replays used the v1.0 patch, regular equipment and no equipped rings. Each started from its own checkpoint.

| Checkpoint | Loadout and result |
| --- | --- |
| Tigray Quarry slime corridor and Dulan | Level 2 with Short Sword, Leather Armor, and Wood Shield. On the previous build, Adol reached Robert's Pendant after a 28 HP hit and one Herb. The revised slime hit for 10 HP on the same gear and a separate Short Sword replay defeated it in six hits. In a separate Dulan clear, he finished at 9 of 30 HP with no Herb. The victory awarded 300 XP and 400 gold. |
| Gilan and Wyvern | Level 6 with Long Sword and Small Shield. Gilan cleared with Chain Mail and one Herb, with 17 of 70 HP remaining. The level-7 run with the same gear also ended at 17 HP and used no Herb. Wyvern cleared with starter Leather Armor and all 70 HP. |
| Garland, EX Garland, and Galbalan | With Flame Sword, Battle Armor, and Battle Shield, the first Garland fight awarded 7,500 XP. The test started at level 13 with 32,500 XP and promoted to level 14 through that victory. At level 14, EX Garland cleared with 92 HP after two missed lightning dodges, and Galbalan finished with 26 HP after one Herb. The level-13 attempts against both final encounters lost. |

Halabus and Jilderos awarded 6,000 and 6,600 XP in separate story boss tests. This verifies the late story payouts that contribute to reaching level 14. These checkpoints establish the tested fights and the sampled Quarry crossing. XP and gold totals vary with which enemies players fight between checkpoints.

## Dulan

The clean level-3 run used a Short Sword, Leather Armor and Wood Shield with 40 HP, 30 STR and 40 DEF. Ringless recorded inputs never lowered the boss from 255 HP. Adol died. Live object ID $04 had 32 contact attack and 26 defense, which match the unique spawn-record sequence at ROM offset $0896AB.

The local candidate changes Dulan to 108 HP, 24 contact attack and 6 defense. It leaves the projectile records and patterns alone. The controlled level-3 replay won with 10 successful 11-damage hits. The level-2 replay used 30 HP, 25 STR and 35 DEF, dealt 8 per hit, won in 14 valid hits and fell to 24 HP before the award sequence. The separate level-2 attempt that ran into contact and kept pressing attack died after one hit. Neither test used a ring. These inputs come from a published optimized movie and should not be read as typical clear times.

## Elfeilu

The clean level-3 run used a Long Sword, Leather Armor and Wood Shield with 40 HP, 55 STR and 40 DEF. Ringless recorded inputs never lowered the boss from 255 HP. Adol's HP went from 40 to 22 to 4 to 0. Body object $10 had 50 attack and 40 defense. Contact projectile $8C has a separate record, 38 attack, and a 32-by-32 native rectangle.

## Collision profiles

See collision-profile-index.csv. Static records may contain multiple rectangles. A state-dependent entry selects a profile from its animation/state table. Flags can exclude a rectangle from sword collision even when it still applies to incoming contact. The distinct object/profile/phase must be captured before deciding a sprite-to-rectangle discrepancy is a defect.

In the sampled quarry contact, the old incoming test accepted a zero-area corner touch. The revised common incoming test only accepts positive overlap, regardless of actor. In the controlled path this moved the first six-damage hit from frame 88 to 92. It did not change sword collision, which runs on its own rectangle checks.

The reaction candidate uses the leading six ticks of the native contact cooldown to interrupt active quarry enemies with roles $08 and $09. A valid hit during an existing cooldown keeps its current expiry. In the controlled quarry replay, a level-1 Short Sword hit reduced the same role-$09 object from 10 to 1 HP in both builds. Its original movement continued at two pixels per tick. The candidate held the actor at x252 for six additional ticks and then resumed normal movement. Fixture HP was clamped to keep both runs comparable. No recoil distance or change to boss movement is included in this reaction.

The Elfeilu candidate changes the body to 165 HP, 28 attack and 22 defense and the separate $8C projectile to 26 attack. At level 3 with the same Long Sword, the exact replay won in 15 successful hits without incoming damage. A run that rushed in without timing attacks died with Elfeilu at 165 HP. In a run with jumps delayed eight frames, Adol died with Elfeilu at 121 HP after four hits. A second mistiming run that omitted roughly half the jumps also died. These compare the effect of input timing under a single gear tier. They do not establish a typical clear time. On the previous v1.0 build, the level-4 stationary route landed two sword hits before repeated 8 HP crescent hits killed Adol. The revised crescent attack is 21, which deals 4 HP against the test loadout. An uninterrupted replay from an arena save on the revised v1.0 ROM cleared at level 4 with a Long Sword, Leather Armor, and Wood Shield. Adol used one Medicinal Herb, landed 12 sword hits, and had 2 HP before the victory recovery. No ring was equipped and XP stayed at 400 until the boss award of 900 XP. The game activated the Sun Statue reward. The same replay inputs lost on the previous v1.0 ROM.

## Wyvern

Room $5A spawns the Wyvern as role $30. Its native 60 defense blocks a ringless level-6 Long Sword even on a valid overlap. The baseline attack hit for 69 of Adol's 70 HP with Chain Mail and a Small Shield. A repeated contact killed him.

The candidate keeps 255 HP and changes attack and defense from 120/60 to 52/36. A controller-only replay started from a native save fixture inside the arena at level 6 with the same gear, 70 HP, and zero RP. It landed 20 legal sword hits of up to 13 damage and collected the Star Statue. The matched input against the original stat bytes produced overlaps but no damage. The timed clear took about 40 seconds from its approach and kept all 70 HP.

## Gilan

The head is a separate sword target from the thirteen contact-only body sections. The candidate matches the native head box to the visible snout by extending the sword target up to eight pixels toward the facing direction. Its incoming contact box remains 16 by 16. The normal tracking radius and upper turn were shortened while retaining the original dives and special movement.

A cold load of the level-7 SRAM fixture with a Long Sword, Chain Mail, and Small Shield yielded a nine-hit clear with 17 of 80 HP remaining on the integrated build. The replay used ordinary controller input, 0 RP, and no consumable. The progression flag and quest item appeared after the fight. A level-7 replay that held forward and attack took 43 HP of damage and left Gilan at 106 HP after 80 seconds. A level-6 controlled fixture cleared in ten hits with one Medicinal Herb and died one hit short without it.

## Istersiva

The candidate adjusts the body's HP, attack, and defense, and reduces damage from the two moving crystals and spike. At level 7 with a Broad Sword, Chain Mail, and a Large Shield, a ringless controller replay starting on the arena perch won in 16 hits with 16 of 80 HP and no RP. Istersiva set its defeat flag and awarded the Flash Statue. The approach from the arena entrance remains unverified. The no-avoidance entrance replay died before damaging Istersiva.

## Harpy, Gildias, and Halvalger

At level 8 with a Banded Sword, Plate Mail, and a Large Shield, Harpy's original body defense blocked the sword. Three spaced controller routes cleared the candidate in 11 valid hits of up to 22 damage with 90 HP. A Medicinal Herb was available and remained unused. Repeatedly closing onto the body killed Adol.

Gildias's original defense blocked a level-9 Banded Sword, with Plate Mail and a Large Shield on Adol. The candidate's head takes 14 damage per hit and its fireball deals 20 damage to that loadout. A ringless controller replay won with one Herb after spacing back from the fireball. Following the head without retreating died.

Halvalger's original defense blocked the level-10 Banded Sword. With Banded Armor and a Battle Shield, the candidate takes 12 damage per valid hit. A ringless replay retreated during the spin, crouched under the chain, and won with one Herb and 52 HP. Staying close through the spin died. The Gildias and Halvalger fixture replays both reached their native victory flags and promoted one level after the win at the corresponding level's original XP threshold.

## Halabus and Jilderos

Level-11 Adol used Banded Sword, Battle Armor, and Battle Shield against Halabus. The native defense blocked this weapon, while the candidate takes 22 per valid strike. The two projectile subparts remain 21-damage hazards at this tier. The controller-only ringless replay used one Medicinal Herb, won in 12 hits with 33 HP, and promoted to level 12.

At level 12, Jilderos's separately placed arena sweep did 141 damage with the same Battle armor and shield. The candidate reduces that sweep to 56 damage at this defense. The Banded Sword now deals 13 damage on exposed body hits. The ringless spacing replay cleared in 20 hits with 58 HP and used no item. It took two sweeps. A closer approach died to body contact. The native sweep rectangle is retained.

## Garland

At level 13 with Flame Sword, Battle Armor, and Battle Shield, a ringless controller replay retreated from the shared lightning attack and landed 12 sword hits for 18 HP each. Adol used one Medicinal Herb and ended with 55 HP before the victory flag and promotion. The approach and counterattack test with the previous, more durable local candidate ran out of HP with 32 boss HP remaining.

## Galbalan

A native save converted from a historical SNES savestate cold-loaded the original arena. The two hands, exposed core, and main body have independent records. The tuning puts each hand at 192 HP, 145 attack, and 112 defense. The core keeps 255 HP and uses 145 attack and 108 defense. Two phase-two projectiles use 114 attack. The ground beam uses 170 attack, which yields 72 HP of damage at the level-14 fixture's defense. The native geometry, attack patterns, and phase sequence remain in use.

The final level-14 ringless replay started from a cold native save with Flame Sword, Battle Armor, and Battle Shield. It took eight hits per hand and nine hits to defeat the core, used one Medicinal Herb, and finished with 26 HP. The fight took about 190 seconds. The level-16 ringless replay with the same equipment used no item, landed five hits per hand and six to the core, and finished with 11 HP after about 184 seconds. Both reached the native ending from both live phases without a mid-fight state reload.

## EX Garland

The published v1.0 ROM cleared at level 14 with Flame Sword, Battle Armor, and Battle Shield. The controller replay started from a cold native save and used no ring or item. It stayed just inside the lightning's inner edge and landed 19 hits for 13 damage each, with 210 HP at victory. One step farther in caused a defeat with 73 boss HP remaining. A mistimed replay also cleared, with 92 HP before recovery. At level 15, another ringless route took 11 hits and finished at 20 HP before the victory recovery after using one Medicinal Herb.

On the native victory path, $17:D401 commits the persisted $0E79 encounter-clear flag. The recovery uses this write and leaves RP and inventory alone. In a focused integration test, setting the boss to one HP let a real sword strike trigger the event. Adol had taken a 44-HP hit, falling from 210 to 166. The victory restored him to 255 HP with RP still at 255 and the ring off. The native transition into the final arena proceeded normally. This checks the event, not a full-health boss clear.
