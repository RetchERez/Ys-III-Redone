"""Fit regular-enemy spawn records to fixed, ringless chapter loadouts."""

from collections import Counter, defaultdict
from dataclasses import dataclass

BANK = 0x088000
PLACED = (0x0891DE, 0x089408, 0x08AD95)
ROAMING = (0x08AD95, 0x08AFB1, 0x08BF50)


@dataclass(frozen=True)
class Stage:
    level: int
    hp: int
    strength: int
    defense: int
    heavy_hits: int = 7


STAGES = {
    "Quarry entrance": Stage(1, 20, 20, 30),
    "Waterfall": Stage(2, 30, 25, 35),
    "Quarry slimes": Stage(2, 30, 25, 35, heavy_hits=6),
    "After Dulan": Stage(4, 50, 60, 45),
    "Ilvern": Stage(5, 60, 65, 50),
    "Lava Zone": Stage(6, 70, 80, 75),
    "Cursed Mine": Stage(7, 80, 85, 90),
    "Eldam approach": Stage(8, 90, 90, 107),
    "Eldam heights": Stage(8, 90, 140, 107),
    "Castle": Stage(10, 120, 150, 152),
    "Clock Tower": Stage(12, 170, 170, 195),
    "Galbalan's Island": Stage(14, 210, 220, 220),
}

# Maximum sword hits, contact damage as a percentage of player HP,
# and enemy HP as a percentage of player HP.
BUDGETS = {
    "light": (4, 18, 100),
    "standard": (5, 24, 130),
    "heavy": (7, 34, 140),
}

ROLE_GROUPS = {
    "Quarry entrance": {"light": (0x08, 0x09)},
    "Waterfall": {"light": (0x0C,), "heavy": (0x0D,)},
    "Quarry slimes": {"heavy": (0x0A,)},
    "Ilvern": {"light": (0x17, 0x18), "standard": (0x14, 0x15, 0x1A), "heavy": (0x19,)},
    "Lava Zone": {"standard": (0x1E, 0x1F, 0x28)},
    "Cursed Mine": {"standard": (0x0E,), "heavy": (0x0B,)},
    "Eldam heights": {"standard": (0x3C,), "heavy": (0x41, 0x43)},
    "Castle": {"standard": (0x4D, 0x52), "heavy": (0x4C, 0x50, 0x51)},
    "Clock Tower": {"light": (0x5E,), "standard": (0x5C,), "heavy": (0x5B, 0x79)},
    "Galbalan's Island": {"heavy": (0x78,)},
}

ROLES = {
    role: (stage, kind)
    for stage, kinds in ROLE_GROUPS.items()
    for kind, roles in kinds.items()
    for role in roles
}


def contact_damage(attack, defense):
    return max(1, attack // 2 + attack // 4 - defense // 2 + defense // 4)


def sword_damage(strength, defense):
    return max(0, strength // 2 - defense // 2 - defense // 4)


def fit(native, stage, kind):
    hp, attack, defense = native
    strikes, contact_percent, hp_percent = BUDGETS[kind]
    if kind == "heavy":
        strikes = stage.heavy_hits
    contact_limit = max(1, stage.hp * contact_percent // 100)
    hp = min(hp, stage.hp * hp_percent // 100, strikes * (stage.strength // 2))
    damage_needed = (hp + strikes - 1) // strikes
    while contact_damage(attack, stage.defense) > contact_limit:
        attack -= 1
    while sword_damage(stage.strength, defense) < damage_needed:
        defense -= 1
    return hp, attack, defense


def spawn_records(rom, table):
    """Yield native 16-byte records and the rooms sharing their spawn lists."""
    pointer_table, start, end = table
    rooms = defaultdict(list)
    for room in range(256):
        offset = pointer_table + room * 2
        pointer = int.from_bytes(rom[offset:offset + 2], "little")
        rooms[BANK + (pointer & 0x7FFF)].append(room)
    for address, room_ids in sorted(rooms.items()):
        if not start <= address < end:
            continue
        for offset in range(address, end, 16):
            if rom[offset] == 0xFF or (offset != address and offset in rooms):
                break
            yield offset, frozenset(room_ids), rom[offset:offset + 16]


@dataclass(frozen=True)
class Profile:
    offset: int
    stage: str
    role: int
    kind: str
    original: tuple[int, int, int]
    patched: tuple[int, int, int]


def profiles(rom):
    results = []
    for table in (PLACED, ROAMING):
        for offset, rooms, row in spawn_records(rom, table):
            role = row[13]
            if role not in ROLES:
                continue
            stage, kind = ROLES[role]
            if role == 0x0A and rooms == {0x16, 0x17}:
                stage = "After Dulan"
            if role == 0x3C and rooms == {0x72, 0x73}:
                stage = "Eldam approach"
            original = tuple(row[8:11])
            patched = fit(original, STAGES[stage], kind)
            results.append(Profile(offset + 8, stage, role, kind, original, patched))
    if {profile.role for profile in results} != set(ROLES):
        raise ValueError("Regular-enemy roles do not match the native spawn tables")
    if len({profile.offset for profile in results}) != len(results):
        raise ValueError("Overlapping regular-enemy spawn records")
    return results


def edits(rom):
    return [(row.offset, bytes(row.original), bytes(row.patched))
            for row in profiles(rom) if row.original != row.patched]


def stat_table(rom):
    entries = Counter((p.stage, p.role, p.original, p.patched) for p in profiles(rom))
    order = {name: index for index, name in enumerate(STAGES)}
    lines = [
        "REGULAR ENEMIES (HP / attack / defense)",
        "Rows combine identical spawn records. Roles are hexadecimal game IDs.",
        "Rings are off for the damage targets. Stages assume ordinary equipment.",
        "",
        "Area                 Role   Original      Rebalanced        Spawns",
    ]
    for (stage, role, original, patched), count in sorted(
            entries.items(), key=lambda entry: (order[entry[0][0]], *entry[0][1:])):
        old = "/".join(map(str, original))
        new = "/".join(map(str, patched))
        role_label = "$" + f"{role:02X}"
        lines.append(f"{stage:<20} {role_label}    {old:<12}  {new:<12}  {count}")
    return "\n".join(lines)
