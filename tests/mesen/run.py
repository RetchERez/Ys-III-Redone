"""Run isolated SNES CPU checks for both the baseline and experimental code."""
import argparse
import csv
from pathlib import Path
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))

from baseline import apply_ips
from experimental import build


def run(mesen, rom_path, destination):
    original = rom_path.read_bytes()
    destination.mkdir(parents=True, exist_ok=False)
    for patched in (False, True):
        patch = build(original, combat=patched, experience=patched)
        rom = apply_ips(original, patch)
        suffix = str(patched).lower()
        for test, entry, back, log in (
            ('experience', '5c969717', (0x0B97B4, '5c969717'), 'xp-cpu'),
            ('levels', '2256ad00 80fa', None, 'level-cpu'),
            ('contact', '5c659317', (0x0B93B5, '5c659317'), 'contact-cpu'),
        ):
            test_rom = bytearray(rom)
            reset = bytes.fromhex('78 18 fb c230 a2ff1f 9a e220 ' + entry)
            test_rom[:len(reset)] = reset
            if back:
                location, code = back
                jump = bytes.fromhex(code)
                test_rom[location:location + len(jump)] = jump
            cartridge = destination / f'{test}-{suffix}.sfc'
            cartridge.write_bytes(test_rom)
            template = Path(__file__).with_name(f'{test}.lua').read_text(encoding='utf-8')
            script = destination / f'{test}-{suffix}.lua'
            script.write_text(template.replace('@@WORK@@', destination.as_posix()), encoding='utf-8')
            subprocess.run([
                str(mesen), '--testRunner', '--debug.scriptwindow.allowioosaccess=true',
                '--timeout=8', str(script), str(cartridge)
            ], check=True, timeout=14)
            with (destination / f'{log}-{suffix}.csv').open(newline='') as file:
                result = list(csv.DictReader(file))
            expected_cases = 5 if test == 'contact' else 9
            if len(result) != expected_cases:
                raise RuntimeError(f'{test}-{suffix}: got {len(result)} expected {expected_cases}')
            cartridge.unlink()
            print(f'{test}-{suffix}: {len(result)} cases passed')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mesen', type=Path, help='Mesen 2.1.1 executable')
    parser.add_argument('rom', type=Path, help='Clean unheadered USA ROM')
    parser.add_argument('scratch', type=Path, help='New local scratch directory')
    args = parser.parse_args()
    run(args.mesen.resolve(), args.rom.resolve(), args.scratch.resolve())
