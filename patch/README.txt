YS III REBALANCED v1.0
RetchERezzed

A gameplay balance patch for Ys III: Wanderers from Ys on Super Nintendo.

INSTALLATION
Apply Ys III Rebalanced v10.ips to a clean, unheadered USA ROM using an IPS
patcher. The original ROM is 1,048,576 bytes. The patched ROM is a
2,097,152-byte LoROM. If you want to bring an existing in-game save,
copy the original 8 KiB SRAM file to the patched game's save filename.

Original ROM CRC32  64A91E64
Patched ROM CRC32   B6FB8F3C
IPS SHA-256         3f5b464be905f1172cf54bd8455a6d9da69144817bdf1463edbbecf015cd8d83

COMBAT AND PROGRESSION
- Post-hit invulnerability goes from 20 to 40 gameplay ticks.
- Adol's regular standing/moving incoming rectangle goes from 16x24
  to 12x22 pixels. The common incoming check requires positive overlap
  on both axes. Touching only along an edge or corner deals no damage.
  The game evaluates sword hits before incoming contact.
- Active, on-screen quarry enemy roles $08/$09 pause their movement
  during the first six ticks of the 16-tick native contact cooldown
  after a valid sword hit. Another hit keeps an existing cooldown's
  expiry.
- Gilan's sword target extends up to 8 pixels toward its snout. Its
  ordinary horizontal tracking distance goes from 192 to 128 pixels
  and its upper turn moves from Y32 to Y56. Touch damage uses its
  separate native collision check.
- Normal enemy XP goes from the base award to floor(base XP x 1.5).
  The separate scripted XP payout increment goes from 20 to 30.
  XP saturates at 65,535, and all crossed level thresholds are processed
  in one check, up to level 16.
- First-time EX Garland victory restores Adol's HP to its current
  maximum. The recovery restores HP only.

RINGS
Rings are optional assists. X toggles the selected ring. L and R cycle between acquired rings while
the active ring continues to act. The RP row shows selected and active
ring IDs in that order. ID 0 is off.

1 Power       Original adds 16 before enemy defense.
              Rebalanced adds 35% to positive sword damage, rounds down,
              gives at least +1 on a valid hit and caps damage at 255.
              Original upkeep uses a 16-tick frame-clock threshold.
              Rebalanced cost is 3 RP per 60 eligible gameplay ticks.
2 Shield      Original increases the effective guard from roughly
              1/4 to 3/8 of defense, using integer shifts.
              Rebalanced applies 70% of incoming damage, rounded up.
              Original upkeep uses a 20-tick frame-clock threshold.
              Rebalanced cost is 2 RP per 60 eligible ticks.
3 Time        Original uses one out of two native object update ticks.
              Rebalanced uses three out of four. This is the native Time
              dispatch and its effect depends on the object.
              Original upkeep uses a 20-tick frame-clock threshold.
              Rebalanced cost is 4 RP per 60 eligible ticks.
4 Healing     Original heals 1 HP for 1 RP on its 8-tick cycle while
              eligible.
              Rebalanced restores 1 HP every 30 eligible ticks and spends
              2 RP per HP. Healing requires available HP to restore, a
              living player, and at least 2 RP.
5 Protection  Original bypasses the common contact check while charged.
              Rebalanced applies 25% of incoming damage, rounded up.
              Original upkeep uses a 4-tick frame-clock threshold.
              Rebalanced cost is 8 RP per 60 eligible ticks.

Switching rings preserves fractional upkeep and Healing progress. The
two counters are independent. X deactivates the active ring, and rings
deactivate when their reserve is exhausted.

ENCOUNTER STATS
HP, attack, and defense are the ROM's raw encounter stats. The HP Adol
actually loses per hit depends on level, armor, shields, and active ring.
'Original' refers to the unpatched USA ROM.

BOSS STATS (HP / attack / defense)
Boss or part                    Original          Rebalanced
Dulan                          255/32/26        108/24/6
Elfeilu                        255/50/40       165/28/22
Gilan head                     255/65/50       198/62/26
Wyvern                        255/120/60       255/52/36
Istersiva                     255/100/60       220/72/48
Harpy                        255/120/120       230/61/64
Gildias head                 255/140/120       255/76/78
Halvalger                    255/150/120       255/95/84
Halabus                      255/160/120      255/106/79
Jilderos                     255/210/130      255/112/97
Garland                      255/230/150     216/108/112
EX Garland                   255/220/150     242/145/130
Galbalan left hand           255/180/120     192/145/112
Galbalan right hand          255/180/120     192/145/112
Galbalan core                255/222/160     255/145/108

ADDITIONAL ATTACK STATS
Enemy part or hazard                    Original   Rebalanced
Gilan body, all 13 sections ($23)             65       38
Elfeilu blade projectile ($8C)                38       21
Istersiva moving crystal ($8F)                80       46
Istersiva moving crystal ($8E)                80       46
Istersiva spike ($90)                        100       64
Harpy projectile ($91)                        85       61
Gildias fireball ($92)                        96       69
Jilderos arena sweep ($5A)                   255      140
Garland/EX lightning ($62)                   230      152
Garland/EX projectile ($97)                  120      105
Galbalan phase-two projectile ($A8)          120      114
Galbalan phase-two projectile ($A7)          120      114
Galbalan ground beam ($A9)                   190      170

REGULAR ENEMIES (HP / attack / defense)
Rows combine identical spawn records. Roles are hexadecimal game IDs.
Rings are off for the damage targets. Stages assume ordinary equipment.

Area                 Role   Original      Rebalanced        Spawns
Quarry entrance      $08    12/12/2       12/12/2       11
Quarry entrance      $09    10/12/2       10/12/2       7
Waterfall            $0C    20/9/20       20/9/11       5
Waterfall            $0D    30/24/11      30/24/11      10
Quarry slimes        $0A    80/50/22      42/27/7       3
After Dulan          $0A    80/50/22      70/39/22      9
Ilvern               $14    70/40/22      70/37/22      5
Ilvern               $15    70/45/14      70/37/14      8
Ilvern               $17    50/40/20      50/31/20      4
Ilvern               $18    50/38/20      50/31/20      18
Ilvern               $19    70/60/27      70/45/27      3
Ilvern               $1A    80/40/25      78/37/23      4
Lava Zone            $1E    50/48/18      50/47/18      12
Lava Zone            $1F    60/40/16      60/40/16      21
Lava Zone            $28    60/40/16      60/40/16      1
Cursed Mine          $0B    120/85/35     112/67/35     14
Cursed Mine          $0E    100/50/20     100/50/20     13
Eldam approach       $3C    120/60/30     117/60/29     2
Eldam heights        $3C    120/60/30     117/60/30     13
Eldam heights        $41    140/85/60     126/77/60     20
Eldam heights        $43    150/95/70     126/77/70     2
Castle               $4C    120/100/75    120/100/75    5
Castle               $4D    100/90/70     100/89/70     4
Castle               $50    150/110/80    150/105/71    5
Castle               $51    150/100/65    150/100/65    7
Castle               $52    150/80/50     150/80/50     15
Clock Tower          $5B    180/120/110   180/120/79    6
Clock Tower          $5C    170/100/80    170/100/69    7
Clock Tower          $5E    160/100/80    160/100/61    8
Clock Tower          $79    150/100/65    150/100/65    1
Galbalan's Island    $78    255/160/100   255/160/99    15

Regular-enemy tuning checks how many sword hits an enemy takes and how
much contact damage it deals with an area-appropriate ringless loadout.
The caps rise with Adol's HP and available gear. Some original values
already meet the targets. Enemy XP, gold, and placements are unchanged.

SHOP PRICES (gold)
Item                             Original   Rebalanced
Broad Sword                         8,000    5,500
Chain Mail                          1,500    1,200
Banded Armor                       12,000    8,000
Large Shield                        6,000    4,000
Banded Shield                      10,000    7,000
Brocia's Secret Medicine            1,000      750
Mirror of Illusion                    500      350
Amulet                              1,000      600

TEST COVERAGE
Targeted encounter testing across the tuning and release builds
recorded ringless clears at the tested loadouts. EX Garland cleared at level 14
with Flame Sword, Battle Armor, and Battle Shield. Standing just
inside the lightning's inner edge let Adol land 19 sword hits without
using a ring or item. A closer approach took repeated body hits and
ended in defeat. Two missed lightning dodges still left 92 HP before recovery in
a separate winning replay. Galbalan cleared ringless at levels 14 and 16.

The pacing spot checks used regular gear with no rings. At level 2,
Adol defeated a Quarry slime in six Short Sword hits. The slime hit for
10 HP, down from 28 in the previous build. Dulan cleared with 9 of 30 HP
left and no Herb. At level 4, Elfeilu cleared in 12 Long Sword hits with
one Herb and 2 of 50 HP before recovery. At level 6, Gilan cleared with
Chain Mail and one Herb. Wyvern cleared with the starter Leather Armor
and no damage. With 32,500 starting XP, the first Garland victory added
7,500 XP and promoted Adol to level 14, the tested level for both final
fights. Galbalan ended with 26 HP after one Herb.

With the final hitboxes, the timed level-7 Gilan clear ended at 17 HP.
The rush route lost 43 HP and left Gilan at 106 HP after 80 seconds.

The follow-up also reran 65 shop transactions, five recharge cases,
13 ring CPU cases, and 46 paired baseline/patched CPU checks for
contact, experience, and promotion. The ROM audit checked each
listed stat or price against the original and patched data. The
tests use individual encounters and controlled fixtures. Continuous
campaign playthroughs and physical hardware are outside the coverage.
