"""Translate native Ys III save slots and WRAM for isolated emulator fixtures."""
from pathlib import Path
import argparse
from baseline import validate_rom

TABLE_PC = 0x0BB781
LABEL_PC = 0x0BB82F
SLOT_BYTES = 0x200


def layout(rom):
    validate_rom(rom)
    cursor = TABLE_PC
    save_pos = 8
    while True:
        size = rom[cursor]
        address = int.from_bytes(rom[cursor + 1:cursor + 3], 'little')
        if address >> 8 == 0xFF:
            return
        if not size or save_pos + size > 0x1E8:
            raise ValueError('Invalid native save layout')
        yield save_pos, address, size
        cursor += 3
        save_pos += size


def sram_to_ram(rom, sram, slot):
    save = sram[slot * SLOT_BYTES:(slot + 1) * SLOT_BYTES]
    if len(save) != SLOT_BYTES or save[2] == 255:
        raise ValueError('Empty or incomplete save slot')
    ram = bytearray(0x20000)
    for save_offset, address, size in layout(rom):
        ram[address:address + size] = save[save_offset:save_offset + size]
    return ram


def ram_to_sram(rom, sram, ram, slot):
    if len(sram) != 8192 or len(ram) != 131072:
        raise ValueError('Expected 8 KiB SRAM and 128 KiB WRAM')
    if not 1 <= slot <= 15:
        raise ValueError('Slot must be in 1..15')
    data = bytearray(sram)
    base = slot * SLOT_BYTES
    room = int.from_bytes(ram[0x101C:0x101E], 'little')
    if room >= 0x100:
        raise ValueError('Invalid room index')
    label = rom[LABEL_PC + room]
    if label == 255:
        raise ValueError('Room has no native save label')
    for save_offset, address, size in layout(rom):
        data[base + save_offset:base + save_offset + size] = ram[address:address + size]
    data[base + 2] = label
    data[base + 4] = sum(data[base + 8:base + 0x1E8]) & 255
    return data


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('rom', type=Path)
    parser.add_argument('sram', type=Path)
    parser.add_argument('wram', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('--slot', type=int, default=1)
    args = parser.parse_args()
    if args.output.resolve() in {args.rom.resolve(), args.sram.resolve(), args.wram.resolve()}:
        raise SystemExit('Specify a fresh fixture output path')
    data = ram_to_sram(args.rom.read_bytes(), args.sram.read_bytes(),
                       args.wram.read_bytes(), args.slot)
    with args.output.open('xb') as f:
        f.write(data)
