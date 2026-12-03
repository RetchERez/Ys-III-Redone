import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import enemy_progression



class EnemyProgressionTests(unittest.TestCase):
    def test_starter_short_sword_can_hurt_quarry_guard(self):
        result = enemy_progression.fit((80, 50, 22),
                                       enemy_progression.STAGES["Quarry slimes"], "heavy")
        hp, attack, defense = result
        damage = enemy_progression.sword_damage(25, defense)
        self.assertGreater(damage, 0)
        self.assertLessEqual(hp, damage * 6)
        self.assertLessEqual(enemy_progression.contact_damage(attack, 35), 10)

    def test_regular_enemies_keep_safe_native_stats(self):
        self.assertEqual(enemy_progression.fit((10, 12, 2),
                                                enemy_progression.STAGES["Quarry entrance"],
                                                "light"), (10, 12, 2))

    def test_shared_spawn_lists_are_visited_once(self):
        rom = bytearray(0x90000)
        pointer_table, start, end = enemy_progression.ROAMING
        pointer = (start - enemy_progression.BANK + 0x8000).to_bytes(2, "little")
        for room in (6, 7):
            address = pointer_table + room * 2
            rom[address:address + 2] = pointer
        rom[start + 13] = 8
        rom[start + 16] = 0xFF
        rows = list(enemy_progression.spawn_records(rom, (pointer_table, start, end)))
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0][:2], (start, {6, 7}))
        self.assertEqual(rows[0][2][13], 8)

    def test_later_ormwal_retains_a_stronger_profile(self):
        stages = enemy_progression.STAGES
        early = enemy_progression.fit((80, 50, 22), stages["Quarry slimes"], "heavy")
        later = enemy_progression.fit((80, 50, 22), stages["After Dulan"], "heavy")
        self.assertTrue(all(a < b for a, b in zip(early, later)))


if __name__ == "__main__":
    unittest.main()
