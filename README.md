# Ys III Rebalanced v1.0

A balance patch by RetchERezzed for the USA SNES edition of *Ys III: Wanderers from Ys*.

**Rings are optional assists.** Learn a boss's openings, use the gear you find along the way, and clear the fight with your sword. An equipped ring can give you extra damage, protection, healing, or more time to react. The release patch has ringless clears at the early, middle, and late checkpoints tested, including EX Garland and Galbalan at level 14.

[Download the patch and installation notes](https://github.com/RetchERez/Ys-III-Rebalanced/releases/tag/v1.0)

![Gilan gameplay](media/gilan-gameplay.gif)

## Install

1. Download and unzip the [v1.0 release](https://github.com/RetchERez/Ys-III-Rebalanced/releases/download/v1.0/Ys-III-Rebalanced-v1.0.zip).
2. Apply `Ys III Rebalanced v10.ips` to a clean, unheadered USA ROM using an IPS patcher.
3. Open the patched ROM in your SNES emulator. See `README.txt` in the ZIP for the controls and complete stat changes.

| ROM | CRC32 |
| --- | --- |
| Original USA ROM | `64A91E64` |
| Patched ROM | `B6FB8F3C` |

Regular-enemy HP, attack, and defense follow area-specific limits based on normal gear. The full original and revised stat table is in the ZIP. Pacing spot checks covered level 2 in the Quarry, level 6 in the middle game, and level 14 in the finale. The first Garland victory awarded 7,500 XP and promoted the test character from level 13 to 14. [See the tested gear and outcomes](docs/encounter-balance.md#early-middle-and-late-pacing-spot-checks).

See the [complete stat changes and installation notes](patch/README.txt) and the [encounter results](docs/encounter-balance.md). The main tests used individual native-save fixtures or controller replays. Continuous campaign playthroughs and hardware are outside the verified coverage.

## Build

Use Python 3, Asar 1.91, and an unheadered USA ROM with CRC32 `64A91E64`. The scripts check the complete SHA-256, read the original ROM without modifying it, and require a fresh output filename.

```powershell
python .\tools\baseline.py 'D:\SNES\Roms\Ys III - Wanderers from Ys (USA).sfc' .\baseline-copy.ips
```

The baseline is the original 2Ã— invulnerability patch. The experimental command includes the current encounter changes, experience, player contact, quarry reactions, rings, ring shortcuts, and shop prices.

```powershell
python .\tools\experimental.py 'D:\SNES\Roms\Ys III - Wanderers from Ys (USA).sfc' .\rebalanced-playtest.ips --contact --experience --dulan --elfeilu --gilan --wyvern --enemy-progression --istersiva --mountain-and-castle --garland --ex-garland --galbalan --quarry-reactions --rings 'C:\path\to\asar.exe' --shops --shortcuts
```

Apply either IPS directly to the clean ROM. Applying the expanded gameplay patch produces a 2 MiB LoROM. Asar refreshes the header checksum. The expanded ROM uses the low mirror of the native 8 KiB SRAM window, with the original save-slot byte layout.

## Playtest controls

- **X** toggles the selected acquired ring.
- **L and R** select an acquired ring without changing the active one.
- The two IDs after the RP count show selected and active ring. IDs 1 through 5 are Power, Shield, Time, Healing, and Protection. An active ID of 0 means the ring is off.

## Verification

```powershell
python -m unittest discover -s tests -v
python .\tests\mesen\run.py 'C:\path\to\Mesen.exe' 'D:\SNES\Roms\Ys III - Wanderers from Ys (USA).sfc' 'C:\path\to\new-test-folder'
```

[Encounter balance](docs/encounter-balance.md) records the gear, levels, input strategies, results, and fixture limits for boss tests. [Timer evidence](docs/timer-evidence.md) describes the observed post-hit protection window. The trace directory also holds isolated arithmetic and live replay results.
