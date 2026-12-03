"""Build an experimental combat IPS for the verified USA ROM."""
import argparse
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

from baseline import OFFSET, apply_ips, encode_ips, validate_rom
from enemy_progression import edits as enemy_progression_edits


# These edits fit in the original routines and allocate no additional RAM.
CONTACT_OFFSET = 0x0B9365
CONTACT_ORIGINAL = bytes.fromhex(
    'c220 ad0408 18 690800 8d0408 ad0008 18 691000 8d0208'
    ' ad0408 18 691800 8d0608 e220 802c'
)
CONTACT_REPLACEMENT = bytes.fromhex(
    'c220 ad0008 1a 1a 8d0008 18 690c00 8d0208'
    ' ad0408 18 690a00 8d0408 18 691600 8d0608 802a'
)
AWARD_OFFSET = 0x0B9796
AWARD_ORIGINAL = bytes.fromhex(
    'a00b00 b11a 18 6d9912 8d9912 ad9a12 6900 8d9a12 9008'
    ' a9ff 8d9912 8d9a12'
)
AWARD_REPLACEMENT = bytes.fromhex(
    'a00b00 b11a c220 29ff00 48 4a 18 6301 18 6d9912 9003'
    ' a9ffff 8d9912 68 e220'
)


# The scripted defeat payout uses a fixed award chunk after the gold payout.
SCRIPTED_XP_OFFSET = 0x068866
SCRIPTED_XP_ORIGINAL = bytes.fromhex('6914 8d9912')
SCRIPTED_XP_REPLACEMENT = bytes.fromhex('691e 8d9912')


LEVEL_OFFSET = 0x002D5A
LEVEL_ORIGINAL = bytes.fromhex(
    'ad9312 c910 b027 a900 eb ad9312 0a aa ad9a12 ddcead'
    ' f004 b00c 9013 ad9912 ddcdad f002 9009 a91e 2293bc17 ee9312'
)
# Compare 16-bit XP against the original threshold and loop after each promotion.
# The vanilla stat recalculation at $00:AD88 restores the hidden accumulator byte.
LEVEL_REPLACEMENT = bytes.fromhex(
    'ad9312 c910 b027 0a c220 29ff00 aa ad9912 ddcdad e220'
    ' 9016 a91e 2293bc17 ee9312 80dd'
) + bytes([0xEA]) * 11


# The encounter's initial object record also supplies position, role and rewards.
# Keep those bytes and change only Dulan's HP, contact attack and defense.
DULAN_OFFSET = 0x0896AB
DULAN_ORIGINAL = bytes.fromhex('c000700000110000 ff201a 0a0a04102b')
DULAN_REPLACEMENT = bytes.fromhex('c000700000110000 6c1806 0a0a04102b')


ELFEILU_BODY_OFFSET = 0x089699
ELFEILU_BODY_ORIGINAL = bytes.fromhex('f8003000001a0000 ff3228 1e1e10002d')
ELFEILU_BODY_REPLACEMENT = bytes.fromhex('f8003000001a0000 a51c16 1e1e10002d')
ELFEILU_BLADE_OFFSET = 0x0B8C40
ELFEILU_BLADE_ORIGINAL = bytes.fromhex('8000800011000000 0126 0000008c002d')
ELFEILU_BLADE_REPLACEMENT = bytes.fromhex('8000800011000000 0115 0000008c002d')


# Lava arena role $30. Keep the complete native sequence and 255 HP.
WYVERN_EDITS = (
    (0x0899F2, bytes([120, 60]), bytes([52, 36])),
)


MOUNTAIN_AND_CASTLE_EDITS = (
    # Harpy's body and independently spawned projectile.
    (0x089C84, bytes([255, 120, 120]), bytes([230, 61, 64])),
    (0x0B8EAA, bytes([85]), bytes([61])),
    # Gildias's exposed head and its separately spawned fireball.
    (0x089CC6, bytes([255, 140, 120]), bytes([255, 76, 78])),
    (0x0B8F21, bytes([96]), bytes([69])),
    # Halvalger's body. The chain keeps its separately calculated damage.
    (0x08A3C8, bytes([255, 150, 120]), bytes([255, 95, 84])),
    # Halabus's airborne body. The two projectiles keep their native attacks.
    (0x08A4EB, bytes([255, 160, 120]), bytes([255, 106, 79])),
    # Only the sweep placed in the Jilderos arena has its attack reduced.
    (0x08A5F4, bytes([255]), bytes([140])),
    (0x08A603, bytes([255, 210, 130]), bytes([255, 112, 97])),
)


ISTERSIVA_EDITS = (
    (0x08977C, bytes([255, 100, 60]), bytes([220, 72, 48])),
    # The two moving crystal roles and the falling spike have separate attacks.
    (0x0897DD, bytes([80]), bytes([46])),
    (0x0897ED, bytes([80]), bytes([46])),
    (0x0897FD, bytes([100]), bytes([64])),
)


# Galbalan's two independent hands and core, plus phase-two projectiles.
# The main body and all phase parameters retain their original values.
GALBALAN_EDITS = (
    (0x08AB39, bytes([255, 180, 120]), bytes([192, 145, 112])),
    (0x08AB49, bytes([255, 180, 120]), bytes([192, 145, 112])),
    (0x08AB59, bytes([255, 222, 160]), bytes([255, 145, 108])),
    (0x0B9281, bytes([120]), bytes([114])),
    (0x0B928D, bytes([120]), bytes([114])),
    (0x0B92F2, bytes([190]), bytes([170])),
)


GARLAND_PROJECTILE_EDITS = (
    (0x0B919D, bytes([230]), bytes([152])),
    (0x0B91B5, bytes([120]), bytes([105])),
)

GARLAND_EDITS = (
    (0x08A79A, bytes([255, 230, 150]), bytes([216, 108, 112])),
)

EX_GARLAND_EDITS = (
    (0x08A9C3, bytes([255, 220, 150]), bytes([242, 145, 130])),
)


def build(rom, *, combat, experience, dulan=False, elfeilu=False, wyvern=False,
          istersiva=False,
          mountain_and_castle=False, garland=False, galbalan=False, ex_garland=False,
          enemy_progression=False):
    validate_rom(rom)
    edits = [(OFFSET, bytes([0x14]), bytes([0x28]))]
    if combat:
        edits.append((CONTACT_OFFSET, CONTACT_ORIGINAL, CONTACT_REPLACEMENT))
    if experience:
        edits.extend([
            (AWARD_OFFSET, AWARD_ORIGINAL, AWARD_REPLACEMENT),
            (LEVEL_OFFSET, LEVEL_ORIGINAL, LEVEL_REPLACEMENT),
            (SCRIPTED_XP_OFFSET, SCRIPTED_XP_ORIGINAL, SCRIPTED_XP_REPLACEMENT),
        ])

    if dulan:
        edits.append((DULAN_OFFSET, DULAN_ORIGINAL, DULAN_REPLACEMENT))
    if elfeilu:
        edits.extend([
            (ELFEILU_BODY_OFFSET, ELFEILU_BODY_ORIGINAL, ELFEILU_BODY_REPLACEMENT),
            (ELFEILU_BLADE_OFFSET, ELFEILU_BLADE_ORIGINAL, ELFEILU_BLADE_REPLACEMENT),
        ])
    if wyvern:
        edits.extend(WYVERN_EDITS)
    if istersiva:
        edits.extend(ISTERSIVA_EDITS)
    if mountain_and_castle:
        edits.extend(MOUNTAIN_AND_CASTLE_EDITS)
    if garland or ex_garland:
        edits.extend(GARLAND_PROJECTILE_EDITS)
    if garland:
        edits.extend(GARLAND_EDITS)
    if galbalan:
        edits.extend(GALBALAN_EDITS)
    if ex_garland:
        edits.extend(EX_GARLAND_EDITS)
    if enemy_progression:
        edits.extend(enemy_progression_edits(rom))
    for address, original, replacement in edits:
        if len(original) != len(replacement):
            raise ValueError(f'Edit changes routine length at {address:06X}')
        if rom[address:address + len(original)] != original:
            raise ValueError(f'Original bytes mismatch at {address:06X}')

    patch = encode_ips(sorted((address, replacement) for address, _, replacement in edits))
    patched = apply_ips(rom, patch)
    expected = bytearray(rom)
    for address, _, replacement in edits:
        expected[address:address + len(replacement)] = replacement
    if patched != expected:
        raise ValueError('IPS does not reproduce the intended edits')
    return patch


def build_rings(rom, initial_patch, asar, scratch, *, shops=False, shortcuts=False,
                reactions=False, gilan=False, ex_recovery=False):
    expanded_size = 0x200000
    working = bytearray(apply_ips(rom, initial_patch))
    working[0x7FD7] = 0x0B  # 2 MiB LoROM size field.
    working.extend(bytes(expanded_size - len(working)))

    assembly = Path(__file__).resolve().parents[1] / 'src' / 'rings.asm'
    with TemporaryDirectory(dir=scratch) as temporary:
        cartridge = Path(temporary) / 'assemble.sfc'
        cartridge.write_bytes(working)
        options = []
        if shops:
            options.extend(('--define', 'rebalanced_shops=1'))
        if shortcuts:
            options.extend(('--define', 'rebalanced_shortcuts=1'))
        if reactions:
            options.extend(('--define', 'rebalanced_quarry_reactions=1'))
        if gilan:
            options.extend(('--define', 'rebalanced_gilan=1'))
        if ex_recovery:
            options.extend(('--define', 'rebalanced_ex_recovery=1'))
        subprocess.run([str(asar), '--no-title-check', *options, str(assembly), str(cartridge)],
                       check=True)
        modified = cartridge.read_bytes()

    if len(modified) != expanded_size:
        raise ValueError('Unexpected size after Asar')
    if modified[0x566A:0x566E] != bytes.fromhex('c9c0b00d'):
        raise ValueError('Time Ring branch did not reach the native object suspension')
    if modified[0x0B96F9:0x0B96FB] != bytes.fromhex('8013'):
        raise ValueError('Sword damage branch did not reach the native base calculation')

    pristine = rom.ljust(expanded_size, bytes(1))
    records = []
    cursor = 0
    while cursor < expanded_size:
        if pristine[cursor] == modified[cursor]:
            cursor += 1
            continue
        start = cursor
        cursor += 1
        while cursor < expanded_size and cursor - start < 65535 and pristine[cursor] != modified[cursor]:
            cursor += 1
        records.append((start, modified[start:cursor]))
    # This literal record extends the base to exactly 2 MiB in standard IPS tools.
    records.append((expanded_size - 1, modified[-1:]))
    patch = encode_ips(records)
    if apply_ips(pristine, patch) != modified:
        raise ValueError('Expanded IPS does not match the assembled ROM')
    return patch


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('rom', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('--contact', action='store_true')
    parser.add_argument('--experience', action='store_true')
    parser.add_argument('--shops', '--equipment-prices', dest='shops', action='store_true')
    parser.add_argument('--dulan', action='store_true', help='Include the Dulan tuning experiment')
    parser.add_argument('--elfeilu', action='store_true', help='Include the Elfeilu tuning experiment')
    parser.add_argument('--gilan', action='store_true')
    parser.add_argument('--wyvern', action='store_true')
    parser.add_argument('--istersiva', action='store_true')
    parser.add_argument('--mountain-and-castle', action='store_true')
    parser.add_argument('--garland', action='store_true')
    parser.add_argument('--ex-garland', action='store_true')
    parser.add_argument('--galbalan', action='store_true', help='Include the final boss tuning experiment')
    parser.add_argument('--shortcuts', action='store_true')
    parser.add_argument('--enemy-progression', action='store_true')
    parser.add_argument('--quarry-reactions', action='store_true')
    parser.add_argument('--rings', type=Path, metavar='ASAR', help='Build the ring prototype using Asar 1.91')
    args = parser.parse_args()
    rom = args.rom.read_bytes()
    patch = build(rom, combat=args.contact, experience=args.experience,
                  dulan=args.dulan, elfeilu=args.elfeilu, wyvern=args.wyvern,
                  istersiva=args.istersiva,
                  mountain_and_castle=args.mountain_and_castle, garland=args.garland,
                  galbalan=args.galbalan, ex_garland=args.ex_garland,
                  enemy_progression=args.enemy_progression)
    if (args.shops or args.shortcuts or args.gilan or args.quarry_reactions) and not args.rings:
        parser.error('Assembly modules require the assembler provided by --rings')
    if args.rings:
        patch = build_rings(rom, patch, args.rings.resolve(), args.output.resolve().parent,
                            shops=args.shops, shortcuts=args.shortcuts, gilan=args.gilan,
                            reactions=args.quarry_reactions,
                            ex_recovery=args.ex_garland)
    with args.output.open('xb') as out:
        out.write(patch)


if __name__ == '__main__':
    main()
