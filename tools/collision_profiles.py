"""Read the collision profile index from the verified USA cartridge."""
import argparse
import csv
from pathlib import Path

from baseline import validate_rom


PROFILE_BASE = 0x0B9A25
COUNT = 0xB7


def u16(rom, address):
    return int.from_bytes(rom[address:address + 2], 'little')


def signed(value):
    return value - 256 if value >= 128 else value


def inventory(rom):
    validate_rom(rom)
    for object_id in range(COUNT):
        entry = PROFILE_BASE + 2 * object_id
        profile = u16(rom, entry)
        row = [f'{object_id:02X}', f'{entry:06X}']
        if profile == 0xFFFF:
            yield row + ['none', '', '', '', '', '', '', '', '', '', '']
            continue
        record = PROFILE_BASE + profile
        if record >= 0x0C0000 or record < PROFILE_BASE + 2 * COUNT:
            raise ValueError(f'Out of bank profile for object {object_id:02X}')
        flag = rom[record]
        row += [f'{record:06X}', f'{flag:02X}']
        if flag == 0xFE:
            yield row + [f'17:{u16(rom, record + 1):04X}'] + [''] * 8
        else:
            yield row + [''] + [signed(v) for v in rom[record + 1:record + 9]]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('rom', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    rows = list(inventory(args.rom.read_bytes()))
    with args.output.open('x', encoding='utf-8', newline='') as file:
        data = csv.writer(file)
        data.writerow(['object_id_hex', 'index_rom_offset_hex', 'profile_rom_offset_hex',
                       'flag_hex', 'state_table_cpu_address', 'x0', 'y0', 'x1', 'y1',
                       'flipped_x0', 'flipped_y0', 'flipped_x1', 'flipped_y1'])
        data.writerows(rows)


if __name__ == '__main__':
    main()
