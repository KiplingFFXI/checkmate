"""
Copies the Phoenix source at one commit into a fresh temporary folder.

The exporter only reads that copy. It never checks anything out or writes inside the Phoenix repo.
"""
from functools import lru_cache
import json
import shutil
from pathlib import Path
import subprocess
import tarfile
import tempfile

SOURCE_PATHS = '.checkmate-source-paths.json'

TRAIT_PATHS = ('src/map/data/datasets/traits/dataset.cpp', 'src/map/data/datasets/traits/dataset.h',
               'src/map/data/datasets/traits/yaml.h', 'src/map/trait.cpp')

# The parts of the Phoenix source the exporter reads.
TREE_PATHS = [
    'data',
    'modules',
    # Every script but the tests, specs and GM commands, since the steal, job and crit checks read them all.
    'scripts',
    ':(exclude)scripts/tests',
    ':(exclude)scripts/specs',
    ':(exclude)scripts/commands',
    'settings/default/map.lua',
    'settings/default/main.lua',
    'src/common/xirand.h',
    'src/common/utils.h',
    'src/map/utils/moduleutils.cpp',
    'sql',
    'src/map/utils/mobutils.cpp',
    'src/map/utils/petutils.cpp',
    'src/map/utils/petutils.h',
    'src/map/utils/battleutils.cpp',
    'src/map/utils/battleutils.h',
    'src/map/utils/messageutils.cpp',
    'src/map/utils/messageutils.h',
    'src/map/entities/battle_entity.cpp',
    'src/map/entities/char_entity.cpp',
    'src/map/entities/mob_entity.cpp',
    'src/map/entities/pet_entity.cpp',
    'src/map/petskill.cpp',
    'src/map/grades.cpp',
    'src/map/instance_loader.cpp',
    'src/map/ai/controllers/mob_controller.cpp',
    'src/map/ai/states/magic_state.cpp',
    'src/map/ai/states/item_state.cpp',
    'src/map/ai/helpers/targetfind.cpp',
    'src/map/status_effect_container.cpp',
    'src/map/action/action.cpp',
    'src/map/action/action.h',
    'src/map/packets/s2c/0x028_battle2.cpp',
    'src/map/packets/entity_update.cpp',
    'src/map/action/interrupts.cpp',
    'src/map/enums/action/category.h',
    'src/map/enums/action/react_kind.h',
    'src/map/data/shared_types/mob_attributes/dataset.cpp',
    'src/map/data/datasets/skills/dataset.cpp',
    'src/map/data/datasets/skills/dataset.h',
    'src/map/data/datasets/skills/yaml.h',
    *TRAIT_PATHS,
    'src/map/data/datasets/weapon_skills/dataset.cpp',
    'src/map/data/datasets/weapon_skills/dataset.h',
    'src/map/data/datasets/weapon_skills/yaml.h',
    'src/map/weapon_skill.cpp',
    'src/map/weapon_skill.h',
    'tools/codegen/enum_codegen.py',
    'tools/codegen/common.py',
    'tools/codegen/templates/enum.h.j2',
    'src/common/enum_traits.h',
    'src/map/data/datasets/stats/dataset.h',
    'src/map/utils/dataset_loader.h',
    'src/map/data/loader.h',
    'src/map/data/yaml/merge.cpp',
    'src/map/data/yaml/merge.h',
    'src/map/data/yaml/enum_token.h',
    'src/map/lua/lua_base_entity.cpp',
    'src/map/lua/luautils.cpp',
    'src/map/spawn_handler.cpp',
    'src/map/spawn_slot.cpp',
    'src/map/spawn_slot.h',
    'src/map/utils/blueutils.cpp',
    'src/map/spell.cpp',
    'src/map/mobskill.cpp',
    'src/map/mob_spell_list.cpp',
    'src/map/utils/zoneutils.cpp',
    'src/map/attackround.cpp',
    'src/map/attack.cpp',
    'src/map/utils/attackutils.cpp',
    'src/map/utils/charutils.cpp',
    'src/map/merit.cpp',
    'src/map/packets/s2c/0x062_clistatus2.cpp',
    'src/map/status_effect_container.h',
    'src/map/lua/lua_item.cpp',
    'src/map/items/item_equipment.cpp',
    'src/map/utils/itemutils.cpp',
    # Zone regions.yaml files are about 55 MB and the exporter never reads them.
    ':(exclude)data/zones/*/regions.yaml',
]


def git(repo, *args):
    return subprocess.check_output(['git', '-C', repo] + list(args), text=True).strip()


def resolve(repo, ref):
    """Returns the full and short commit hash the ref points at."""
    full = git(repo, 'rev-parse', '--verify', ref + '^{commit}')
    short = git(repo, 'rev-parse', '--short=10', full)
    return full, short


@lru_cache(maxsize=4)
def _read_source_paths(path, mtime_ns, size):
    return json.loads(path.read_text(encoding='utf8'))


def source_paths(folder):
    """Archive file spellings, kept when Windows merges differently cased directories."""
    path = Path(folder) / SOURCE_PATHS
    try:
        stamp = path.stat()
    except FileNotFoundError:
        return {}
    return _read_source_paths(path, stamp.st_mtime_ns, stamp.st_size)


def extract(repo, commit):
    """Unpacks the commit into a new temp folder and returns its path."""
    folder = tempfile.mkdtemp(prefix='checkmate_tree_')
    proc = None
    try:
        paths = TREE_PATHS
        if not git(repo, 'ls-tree', '--name-only', commit, 'data/traits.yaml'):
            paths = [path for path in paths if path not in TRAIT_PATHS]
        proc = subprocess.Popen(['git', '-C', repo, 'archive', '--format=tar', commit] + paths,
                                stdout=subprocess.PIPE)
        paths = {}
        with tarfile.open(fileobj=proc.stdout, mode='r|') as archive:
            for member in archive:
                if member.isfile() or member.issym() or member.islnk():
                    key = member.name.casefold()
                    if key in paths and paths[key] != member.name:
                        raise RuntimeError('Source files differ only by case: %s and %s' % (paths[key], member.name))
                    paths[key] = member.name
                archive.extract(member, folder, filter='data')
        # Drain git's padding so it can finish writing before wait().
        proc.stdout.read()
        if proc.wait() != 0:
            raise RuntimeError('git archive failed for %s' % commit)
        (Path(folder) / SOURCE_PATHS).write_text(json.dumps(paths, sort_keys=True), encoding='utf8')
        return folder
    except BaseException:
        if proc is not None and proc.poll() is None:
            proc.kill()
            proc.wait()
        remove(folder)
        raise
    finally:
        if proc is not None and proc.stdout is not None:
            proc.stdout.close()


def remove(folder):
    path = Path(folder).resolve()
    if path.parent != Path(tempfile.gettempdir()).resolve() or not path.name.startswith('checkmate_tree_'):
        raise RuntimeError('Refusing to remove a folder outside the exporter temporary directory.')
    shutil.rmtree(path, ignore_errors=True)
