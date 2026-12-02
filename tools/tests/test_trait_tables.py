"""Trait YAML keeps native ranks, content gates and loaded overlay order."""
import copy
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from export import content, job_settings, modifiers, stats, tables


class TraitTableTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='checkmate_trait_tables_')
        self.addCleanup(self.temp.cleanup)
        self.tree = Path(self.temp.name)
        self.write('modules/init.txt', 'era/data\nsecond/data\n')
        self.enums = {'job': {'none': 0, 'war': 1, 'thf': 6, 'drk': 8},
                      'mod': {'none': 0, 'hp': 2, 'acc': 25, 'racc': 26, 'treasure_hunter': 303},
                      'content': {'none': 0, 'toau': 3, 'abyssea': 8}}
        for name, values in self.enums.items():
            self.write_yaml('data/enums/' + name + '.yaml', {'values': values})
        self.write_yaml('data/merits.yaml', {'merits': {'categories': {'drk_group_2': {
            'merits': {'desperate_blows': {'id': 2502}}}}}})
        self.data = {'traits': {
            'accuracy_bonus': {'id': 1, 'ranks': {1: {'acc': 10, 'racc': 10}, 2: {'acc': 22, 'racc': 22}},
                               'jobs': {'war': {1: 10, 2: {'level': 30, 'content': 'toau'}}}},
            'max_hp_boost': {'id': 7, 'ranks': {1: {'hp': 30}}, 'jobs': {'war': {1: 15}}},
            'treasure_hunter': {'id': 19, 'ranks': {1: {'treasure_hunter': 1}}, 'jobs': {'thf': {1: 15}}},
            'treasure_hunter_ii': {'id': 64, 'ranks': {1: {'treasure_hunter': 1}}, 'jobs': {'thf': {1: 45}}},
            'scripted': {'id': 20, 'merit': 'desperate_blows', 'jobs': {'drk': {1: {'level': 75}}}},
            'unused': {'id': 21},
        }}
        self.save()

    def write(self, name, text):
        path = self.tree / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding='ascii')

    def write_yaml(self, name, value):
        self.write(name, json.dumps(value))

    def save(self):
        self.write_yaml('data/traits.yaml', self.data)

    def rows(self):
        return modifiers.sql_rows(self.tree, 'traits')

    def test_native_rows_keep_multiple_modifiers_and_order(self):
        rows = self.rows()
        self.assertEqual([(row['job'], row['traitid'], row['rank'], row['modifier']) for row in rows],
                         [(1, 1, 2, 25), (1, 1, 2, 26), (1, 1, 1, 25), (1, 1, 1, 26),
                          (1, 7, 1, 2), (6, 19, 1, 303), (6, 64, 1, 303), (8, 20, 1, 0)])
        self.assertEqual(rows[0]['content_tag'], 'toau')
        self.assertEqual(rows[-1]['meritid'], 2502)
        self.assertEqual(rows[-1]['value'], 0)

    def test_loaded_overlays_change_levels_and_content_in_order(self):
        self.write_yaml('modules/era/data/traits.yaml', {'traits': {
            'accuracy_bonus': {'jobs': {'war': {2: {'level': 40, 'content': 'abyssea'}}}}}})
        self.write_yaml('modules/second/data/traits.yaml', {'traits': {
            'accuracy_bonus': {'jobs': {'war': {2: {'level': 35, 'content': None}}}}}})
        self.write_yaml('modules/disabled/data/traits.yaml', {'traits': {
            'accuracy_bonus': {'ranks': {2: {'acc': 99}}}}})
        rows = self.rows()
        self.assertEqual((rows[0]['level'], rows[0]['content_tag'], rows[0]['value']), (35, None, 22))

    def test_automatic_th_reads_yaml_and_keeps_client_trait_ids(self):
        self.write('sql/blue_traits.sql', 'CREATE TABLE `blue_traits` (\n'
                   '`traitid` int,\n`modifier` int,\n`value` int,\n`job_points_only` int\n);\n'
                   'INSERT INTO `blue_traits` VALUES (19,303,1,0);\n')
        self.assertEqual(job_settings.traits(self.tree, content.Content(True, content.DEFAULT_ON), 303),
                         {19: 1, 64: 1})

    def test_tables_use_yaml_trait_ids_and_content_for_monster_traits(self):
        self.write_yaml('data/skills.yaml', {})
        self.write_yaml('data/grades.yaml', {'grades': {'jobs': {}}})
        for name in ('mob_mod', 'immunity', 'drop_rate', 'zone', 'detects', 'behavior', 'roam_flag'):
            self.write_yaml('data/enums/' + name + '.yaml', {'values': {}})
        self.write('scripts/globals/traits.lua', 'local resistTraits =\n{\n}\n'
                   'local mobExcludedTraits =\n{\n    [xi.trait.SCRIPTED] = true,\n}\n')
        allowed = content.Content(True, [])
        with mock.patch.object(tables, 'read_skill_tables', return_value=([], {})):
            lookup = tables.Tables(self.tree, allowed)
        found = []
        stats.add_traits(lookup, found, 'war', 75, False)
        self.assertEqual([(row['mod'], row['value']) for row in found], [('acc', 10), ('racc', 10), ('hp', 30)])
        self.assertEqual(lookup.mob_excluded_traits, {20})

    def test_sql_changes_cannot_silently_override_yaml_traits(self):
        self.write('modules/init.txt', 'era/sql/old_traits.sql\n')
        self.write('modules/era/sql/old_traits.sql', 'UPDATE traits SET level = 1 WHERE traitid = 19;')
        with self.assertRaisesRegex(RuntimeError, 'move to YAML'):
            self.rows()

    def test_invalid_native_trait_rows_stop(self):
        original = copy.deepcopy(self.data)
        changes = (
            ('id', 144), ('id', True), ('ranks', {1: {'unknown_mod': 1}}),
            ('ranks', {1: {'acc': 40000}}), ('jobs', {'unknown_job': {1: 10}}),
            ('jobs', {'none': {1: 10}}), ('jobs', {'war': {1: 0}}),
            ('jobs', {'war': {3: 10}}), ('jobs', {'war': {1: {'level': 10, 'content': 'unknown'}}}),
            ('merit', 'unknown_merit'), ('extra', True),
        )
        for field, value in changes:
            with self.subTest(field=field, value=value):
                self.data = copy.deepcopy(original)
                self.data['traits']['max_hp_boost'][field] = value
                self.save()
                with self.assertRaises(RuntimeError):
                    self.rows()

    def test_duplicate_ids_and_unused_ranks_stop(self):
        self.data['traits']['max_hp_boost']['id'] = 1
        self.save()
        with self.assertRaisesRegex(RuntimeError, 'Duplicate'):
            self.rows()
        self.data['traits']['max_hp_boost']['id'] = 7
        self.data['traits']['max_hp_boost']['ranks'][2] = {'hp': 60}
        self.save()
        with self.assertRaisesRegex(RuntimeError, 'not given'):
            self.rows()

    def test_legacy_sql_traits_keep_loaded_updates(self):
        (self.tree / 'data/traits.yaml').unlink()
        self.write('sql/traits.sql', 'CREATE TABLE `traits` (\n'
                   '`traitid` int,\n`modifier` int,\n`value` int,\n`level` int\n);\n'
                   'INSERT INTO `traits` VALUES (19,303,1,15);\n')
        self.write('modules/init.txt', 'era/sql/traits.sql\n')
        self.write('modules/era/sql/traits.sql', 'UPDATE traits SET level = 10 WHERE traitid = 19;')
        self.assertEqual(self.rows(), [{'traitid': 19, 'modifier': 303, 'value': 1, 'level': 10}])


if __name__ == '__main__':
    unittest.main()
