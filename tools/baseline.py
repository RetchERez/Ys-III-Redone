"""Build the verified i-frame baseline as an IPS; never write a ROM."""
import argparse
import hashlib
from pathlib import Path

CLEAN_SHA256 = 'b0e74f0fe8d1e7fe2fe404341fea7c68e28f3a0ab78552d5092d413f2ecec417'
PATCHED_SHA256 = 'cfd4bf8869670c324902468da5119c90e104fc92cad5f4b9bbd6db84ea22214d'
OFFSET = 0x0b9438

def validate_rom(rom):
    if len(rom) != 0x100000 or hashlib.sha256(rom).hexdigest() != CLEAN_SHA256:
        raise ValueError('Input is not the verified unheadered USA ROM')
    if rom[OFFSET] != 0x14:
        raise ValueError('Unexpected original byte at i-frame patch location')

def encode_ips(records):
    out = bytearray(b'PATCH')
    for offset, data in records:
        if not 0 <= offset <= 0xffffff or not 1 <= len(data) <= 0xffff:
            raise ValueError('Invalid IPS record')
        out += offset.to_bytes(3, 'big') + len(data).to_bytes(2, 'big') + data
    return bytes(out + b'EOF')

def apply_ips(rom, patch):
    if not patch.startswith(b'PATCH'):
        raise ValueError('Invalid IPS header')
    result = bytearray(rom)
    i = 5
    while True:
        if patch[i:i+3] == b'EOF' and i + 3 == len(patch):
            return bytes(result)
        if i + 5 > len(patch):
            raise ValueError('Truncated IPS record')
        offset = int.from_bytes(patch[i:i+3], 'big')
        size = int.from_bytes(patch[i+3:i+5], 'big')
        i += 5
        if size == 0 or i + size > len(patch) or offset + size > len(result):
            raise ValueError('Unsupported, truncated or out-of-range IPS record')
        result[offset:offset+size] = patch[i:i+size]
        i += size

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('rom', type=Path, help='Original unheadered USA ROM; read only')
    parser.add_argument('output', type=Path, help='New IPS file to create')
    args = parser.parse_args()
    rom = args.rom.read_bytes()
    validate_rom(rom)
    patch = encode_ips([(OFFSET, b'\x28')])
    if hashlib.sha256(apply_ips(rom, patch)).hexdigest() != PATCHED_SHA256:
        raise ValueError('Patched baseline hash mismatch')
    with args.output.open('xb') as f:
        f.write(patch)
    print(f'Created {args.output}; verified clean and patched ROM hashes.')

if __name__ == '__main__':
    main()
