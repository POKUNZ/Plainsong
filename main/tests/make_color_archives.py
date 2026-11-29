#!/usr/bin/env python3
"""Phase 6: builds internally consistent (CRC / manifest refreshed) variants of a real backup whose `data/localstorage.json` carries the browser-local colour key `ps-colors`.
  python3 -I make_color_archives.py <valid-backup.zip> <out-dir>
writes <out-dir>/<id>.zip and <out-dir>/cases.json = [{id, desc, file, expect: 'ACCEPT'|'REFUSE', needle}]. Stdlib only, no app code.
The verdicts are fixed HERE from the documented format (BACKUP_FORMAT.md: `localstorage.json` may contain only allow-listed keys, and the allow-list is exactly ['ps-theme']; colours are browser-local and never part of a backup),
never read back from the app. Every archive is rebuilt through the same pipeline, so the ACCEPT control proves that the REFUSE cases differ from a restorable archive ONLY by the `ps-colors` entry:
nothing else (manifest counts, per-file bytes/crc32, payloadBytes) is inconsistent. A REFUSE archive must be refused and must change nothing."""
import sys, os, json, zipfile, zlib, collections

src, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
z = zipfile.ZipFile(src)
GOOD = collections.OrderedDict((i.filename, z.read(i.filename)) for i in z.infolist())
hexcrc = lambda d: '%08x' % (zlib.crc32(d) & 0xffffffff)
REC = '{"v":1,"accent":"#2255cc","g":"#00ff00","y":"#ffff00","r":"#ff00ff","off":"#102030"}'   # a perfectly valid record of the app's own format
NEEDLE = 'browser-storage key'                                                                     # what the allow-list refusal says (BACKUP_FORMAT.md: refusal code `localstorage`)


def build(cid, ls):
    e = collections.OrderedDict(GOOD)
    # the app writes this file as JSON with one-space indent and a final newline; keys ascending
    e['data/localstorage.json'] = (json.dumps(collections.OrderedDict(sorted(ls.items())), ensure_ascii=False, indent=1) + '\n').encode('utf-8')
    man = json.loads(e['manifest.json'])
    man['counts']['localStorage'] = len(ls)
    for f in man['files']:
        if f['path'] in e:
            f['bytes'] = len(e[f['path']]); f['crc32'] = hexcrc(e[f['path']])
    man['payloadBytes'] = sum(len(d) for n, d in e.items() if n != 'manifest.json')
    e['manifest.json'] = (json.dumps(man, ensure_ascii=False, indent=2) + '\n').encode('utf-8')
    with zipfile.ZipFile(os.path.join(out, cid + '.zip'), 'w', zipfile.ZIP_STORED) as zz:
        for n, d in e.items():
            zi = zipfile.ZipInfo(n, (2026, 11, 11, 0, 0, 0)); zi.compress_type = zipfile.ZIP_STORED; zz.writestr(zi, d)


cases = []
def case(cid, desc, ls, expect, needle=''):
    build(cid, ls); cases.append({'id': cid, 'desc': desc, 'file': cid + '.zip', 'expect': expect, 'needle': needle})

case('ok-theme-only-regenerated', 'control: the same pipeline with only ps-theme (restorable)', {'ps-theme': 'dark'}, 'ACCEPT')
case('bad-pscolors-with-theme', 'ps-theme plus a valid-looking ps-colors record', {'ps-theme': 'dark', 'ps-colors': REC}, 'REFUSE', NEEDLE)
case('bad-pscolors-only', 'only a valid-looking ps-colors record', {'ps-colors': REC}, 'REFUSE', NEEDLE)
case('bad-pscolors-accent-only', 'ps-colors with one colour', {'ps-theme': 'light', 'ps-colors': '{"v":1,"accent":"#2255cc"}'}, 'REFUSE', NEEDLE)
case('bad-pscolors-empty-record', 'ps-colors that is the empty record {"v":1}', {'ps-theme': 'dark', 'ps-colors': '{"v":1}'}, 'REFUSE', NEEDLE)
case('bad-pscolors-garbage', 'ps-colors that is not JSON', {'ps-theme': 'dark', 'ps-colors': 'not json'}, 'REFUSE', NEEDLE)
case('bad-pscolors-empty-text', 'ps-colors that is the empty string', {'ps-theme': 'dark', 'ps-colors': ''}, 'REFUSE', NEEDLE)
case('bad-pscolors-css-payload', 'ps-colors carrying a CSS payload', {'ps-theme': 'dark', 'ps-colors': '{"v":1,"accent":"#2255cc;background:url(javascript:1)"}'}, 'REFUSE', NEEDLE)
case('bad-pscolors-object-value', 'ps-colors whose value is an object, not text', {'ps-theme': 'dark', 'ps-colors': {'v': 1, 'accent': '#2255cc'}}, 'REFUSE')   # refused; the exact message is not fixed by the format
case('bad-pscolors-null-value', 'ps-colors whose value is null', {'ps-theme': 'dark', 'ps-colors': None}, 'REFUSE')
case('bad-pscolors-uppercase-key', 'the key "PS-COLORS" (another unknown key)', {'ps-theme': 'dark', 'PS-COLORS': REC}, 'REFUSE', NEEDLE)
case('bad-pscolors-suffix-key', 'the key "ps-colors2" (another unknown key)', {'ps-theme': 'dark', 'ps-colors2': REC}, 'REFUSE', NEEDLE)
json.dump(cases, open(os.path.join(out, 'cases.json'), 'w'), indent=1)
print('wrote %d archives (%d REFUSE, %d ACCEPT)' % (len(cases), sum(c['expect'] == 'REFUSE' for c in cases), sum(c['expect'] == 'ACCEPT' for c in cases)))
