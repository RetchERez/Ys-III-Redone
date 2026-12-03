"""Index distinct room spawn lists from the verified USA ROM."""
import argparse
import csv
from pathlib import Path
from baseline import validate_rom

ROOM_POINTER = 0x0891DE
BANK_START = 0x088000


def word(data, pos):
    return int.from_bytes(data[pos:pos + 2], 'little')


def groups(data):
    validate_rom(data)
    offsets = {}
    for room in range(256):
        offset = BANK_START + (word(data, ROOM_POINTER + room * 2) & 0x7FFF)
        offsets.setdefault(offset, []).append(room)
    for offset in sorted(offsets):
        if offset < 0x089408 or offset > 0x08FFEF:
            continue
        room_tags = ' '.join(f'{r:02X}' for r in offsets[offset])
        pc = offset
        while pc < 0x08FFF0:
            if data[pc] == 0xFF or (pc > offset and pc in offsets):
                break
            rec = data[pc:pc + 16]
            yield (room_tags, f'{pc:06X}', word(rec, 0), word(rec, 2),
                   f'{rec[13]:02X}', rec[8], rec[9], rec[10], rec[11], rec[12])
            pc += 16


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('rom', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    data = list(groups(args.rom.read_bytes()))
    with args.output.open('x', encoding='utf-8', newline='') as file:
        out = csv.writer(file)
        out.writerow(('room_ids_hex', 'rom_offset_hex', 'start_x_raw', 'start_y_raw', 'object_id_hex',
                      'initial_hp_byte', 'attack_byte', 'defense_byte', 'reward_xp_byte', 'reward_gold_byte'))
        out.writerows(data)
