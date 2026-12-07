"""The OCR component's dictionary and wearer portraits against a game-data provider. No network, no game, no OneDragon.

What must hold:
  1. the scanner's suit dictionary: a suit it lacks is added under the provider's key, a suit the provider names
     otherwise gets the provider's name and keeps its key, the rest is the same object; without game data the
     dictionary is left as installed; the installed dictionary is never written to; prepare extends once and again
     after the scanner reloads its dictionary
  2. portraits: a provider portrait is used for an agent the installed set lacks only after the reference copies
     agree with the installed ones; it is never put into the scanner's own matcher; without one (no avatars, not
     downloaded yet, other pictures, one too like another agent) that agent stays unknown and every installed agent
     reads as before

    python ocr/tests/ocr_smoke.py
"""
import json
import sys
import tempfile
from pathlib import Path
from types import SimpleNamespace

import cv2
import numpy as np

sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from ohmyzzz_ocr import data, owner

PASSED = 0


def check(name, condition, detail=''):
    global PASSED
    if not condition:
        raise AssertionError(f'{name}: {detail}')
    PASSED += 1
    print(f'PASS {name}')


SUITS = {31000: ('WoodpeckerElectro', '啄木鸟电音'), 33700: ('BunnyinWonderland', '雪兔梦游仙境'),
         34900: ('BrandNewSuit', '崭新套装')}
AVATARS = {'1011': dict(en='Anby', name='安比', circle='IconRoleCircle01'),
           '1041': dict(en='Soldier 11', name='「11号」', circle='IconRoleCircle05'),
           '1111': dict(en='Anton', name='安东', circle='IconRoleCircle15'),
           '1531': dict(en='Starlight - Billy', name='星徽·比利', circle='IconRoleCircle62'),
           '1661': dict(en='Robin', name='知更鸟', circle='IconRoleCircle1661')}


class Provider:
    """The game data a host gives the component: suits, avatars and downloaded portraits in a folder."""
    def __init__(self, folder, suits=SUITS, avatars=AVATARS, stamp=1.0):
        self.folder, self.suits, self.store, self.stamp, self.asked = folder, suits, avatars, stamp, []

    def updated(self):
        return self.stamp if self.suits else None

    def spellings(self):
        return {sid: key for sid, (key, _) in self.suits.items()}

    def set_name(self, sid):
        return self.suits.get(sid, (None, None))[1]

    def avatars(self):
        return self.store

    def portrait(self, circle):
        path = self.folder/f'{circle}.png'
        return path if path.is_file() else None

    def fetch_portraits_later(self, circles):
        self.asked.append(list(circles))
        return True


def portrait(seed):
    """A round portrait of 142 px that no other seed's looks like."""
    blocks = np.random.default_rng(seed).integers(0, 256, (6, 6, 3), dtype=np.uint8)
    return cv2.resize(blocks, (142, 142), interpolation=cv2.INTER_CUBIC)


def detail_with(face):
    """A 501×430 warehouse detail with a slot badge and `face` (RGB, any size) as the wearer badge."""
    detail = np.full((501, 430, 3), 30, np.uint8)
    detail[54:85, 8:40] = np.where((np.indices((31, 32)).sum(axis=0) // 4 % 2)[:, :, None], 220, 20)
    detail[54:85, 54:85] = cv2.resize(face, (31, 31), interpolation=cv2.INTER_AREA)
    return detail


class Matcher:
    """The installed AgentIconMatcher's two members the readers use: icon_cache and its icon -> agent table."""
    def __init__(self, numbers):
        names = {1: ('1011', 'Anby'), 5: ('1041', 'Soldier 11'), 15: ('1111', 'Anton')}
        self.translation_dict = {'character': {names[n][0]: {'code': names[n][1], 'icon': f'IconRole{n:02d}'} for n in numbers}}
        self.icon_cache = {f'IconRoleCircle{n:02d}.webp': portrait(n) for n in numbers}

    def _find_agent_key_by_icon(self, icon):
        return next((c['code'] for c in self.translation_dict['character'].values() if c['icon'] == icon), None)


INSTALLED = {'equipment': {'31000': {'EN': {'name': 'Woodpecker Electro'}, 'CHS': {'name': '啄木鸟电音', 'desc2': '暴击率+8%'}},
                           '33700': {'EN': {'name': 'Bunny in Wonderland'}, 'CHS': {'name': '雪兔梦游仙境 '}}},
             'character': {}, 'weapon': {}}


class Service:
    """The installed TranslationService's one member the parser translates with."""
    def __init__(self, table):
        self.translation_dict = table


def scanner(matcher, table):
    service = Service(table)
    return SimpleNamespace(drive_disk_scanner=SimpleNamespace(parser=SimpleNamespace(translation_service=service, icon_matcher=matcher)))


def write_portrait(folder, n, image):
    cv2.imencode('.png', cv2.cvtColor(image, cv2.COLOR_RGB2BGR))[1].tofile(str(folder/f'IconRoleCircle{n:02d}.png'))


with tempfile.TemporaryDirectory() as tmp:
    folder = Path(tmp)
    provider = Provider(folder)

    # 1. the scanner's suit dictionary
    installed_json = json.dumps(INSTALLED, ensure_ascii=False, sort_keys=True)
    table = data.translations(INSTALLED, provider)
    check('1 a suit the dictionary lacks is added under its key',
          table['equipment']['34900'] == {'EN': {'name': 'BrandNewSuit'}, 'CHS': {'name': '崭新套装'}})
    check('1 a suit the provider names otherwise gets its name and keeps its English name',
          table['equipment']['33700'] == {'EN': {'name': 'Bunny in Wonderland'}, 'CHS': {'name': '雪兔梦游仙境'}})
    check('1 the rest is the very same entry', table['equipment']['31000'] is INSTALLED['equipment']['31000']
          and table['character'] is INSTALLED['character'])
    check('1 the installed dictionary is not written to', json.dumps(INSTALLED, ensure_ascii=False, sort_keys=True) == installed_json)
    check('1 a dictionary that already has every suit is returned as it is', data.translations(table, provider) is table)
    check('1 without game data the dictionary is left as installed', data.translations(INSTALLED, Provider(folder, suits={})) is INSTALLED)
    reading = scanner(Matcher([1, 5, 15]), INSTALLED)
    service = reading.drive_disk_scanner.parser.translation_service
    data.prepare(reading, provider)
    extended = service.translation_dict
    data.prepare(reading, provider)
    check('1 prepare extends once and keeps it', extended is service.translation_dict and '34900' in extended['equipment'])
    service.translation_dict = INSTALLED                      # the scanner reloaded its dictionary
    data.prepare(reading, provider)
    check('1 a dictionary the scanner reloaded is extended again', service.translation_dict is not INSTALLED
          and service.translation_dict['equipment']['34900']['CHS']['name'] == '崭新套装')

    # 2. portraits. Installed: Anby, Soldier 11, Anton. The provider adds Starlight Billy (62) and Robin (1661).
    bare = Matcher([1, 5, 15])
    quiet = Provider(folder, avatars={})
    data.prepare(scanner(bare, INSTALLED), quiet)
    check('2 no avatars: nothing is asked for and only the installed portraits are used',
          not quiet.asked and [k for k, _ in data.owner_templates(bare).items] == ['Anby', 'Soldier 11', 'Anton'])
    check('2 no avatars: an installed agent reads as before', owner.read_owner(detail_with(portrait(15)), bare) == ('worn', 'Anton'))

    matcher = Matcher([1, 5, 15])
    cache_before = dict(matcher.icon_cache)
    provider.asked.clear()
    data.prepare(scanner(matcher, INSTALLED), provider)
    check('2 the references and the missing agents are asked for, nothing else',
          provider.asked == [['IconRoleCircle01', 'IconRoleCircle05', 'IconRoleCircle62', 'IconRoleCircle1661']], provider.asked)
    check('2 not downloaded yet: a new agent stays unknown', owner.read_owner(detail_with(portrait(1661)), matcher)[0] == 'unknown')
    write_portrait(folder, 62, portrait(62))
    write_portrait(folder, 1661, portrait(1661))
    data.prepare(scanner(matcher, INSTALLED), provider)
    check('2 no reference downloaded: the provider\'s portraits are not used', len(data.owner_templates(matcher).items) == 3
          and owner.read_owner(detail_with(portrait(1661)), matcher)[0] == 'unknown')
    write_portrait(folder, 1, portrait(101))                 # the store serves other pictures than the scanner ships
    write_portrait(folder, 5, portrait(5))
    data.prepare(scanner(matcher, INSTALLED), provider)
    check('2 a reference that disagrees: the provider\'s portraits are not used',
          owner.read_owner(detail_with(portrait(1661)), matcher)[0] == 'unknown')
    write_portrait(folder, 1, portrait(1))
    provider.asked.clear()
    data.prepare(scanner(matcher, INSTALLED), provider)
    check('2 everything downloaded: nothing more is asked for', provider.asked == [], provider.asked)
    check('2 verified: a new agent is read by its store name', owner.read_owner(detail_with(portrait(1661)), matcher) == ('worn', 'Robin')
          and owner.read_owner(detail_with(portrait(62)), matcher) == ('worn', 'Starlight - Billy'))
    check('2 verified: an installed agent reads as before', owner.read_owner(detail_with(portrait(15)), matcher) == ('worn', 'Anton')
          and owner.read_owner(detail_with(portrait(1)), matcher) == ('worn', 'Anby'))
    check('2 a badge like no portrait stays unknown', owner.read_owner(detail_with(portrait(999)), matcher)[0] == 'unknown')
    check('2 an empty badge is the bag', owner.read_owner(detail_with(np.full((31, 31, 3), 30, np.uint8)), matcher) == ('bag', ''))
    check('2 the scanner\'s own matcher is untouched', matcher.icon_cache == cache_before
          and all(matcher.icon_cache[k] is v for k, v in cache_before.items()))
    write_portrait(folder, 62, portrait(15))                 # the store's picture for a new agent looks like Anton
    data.prepare(scanner(matcher, INSTALLED), provider)
    keys = [k for k, _ in data.owner_templates(matcher).items]
    check('2 a provider portrait too like another agent\'s is not used, and that agent still reads as before',
          'Starlight - Billy' not in keys and 'Robin' in keys
          and owner.read_owner(detail_with(portrait(15)), matcher) == ('worn', 'Anton'), keys)
    write_portrait(folder, 62, portrait(62))
    twin = Matcher([1, 5, 15])
    twin.translation_dict['character']['1661'] = {'code': 'Robin', 'icon': 'IconRole70'}
    twin.icon_cache['IconRoleCircle70.webp'] = portrait(70)   # the scanner has Robin under another picture
    data.prepare(scanner(twin, INSTALLED), provider)
    check('2 an agent the scanner already has a portrait of gets no second one',
          [k for k, _ in data.owner_templates(twin).items].count('Robin') == 1)

print(f'PASS ocr component ({PASSED} checks)')
