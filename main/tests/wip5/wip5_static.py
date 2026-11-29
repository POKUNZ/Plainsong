# WIP5 STATIC review only (no browser, no suite, no runner, no mutant run). Run: python3 -I -B tests/wip5/wip5_static.py
import ast, csv, hashlib, json, os, re, subprocess, sys, tempfile
from collections import Counter
P = '/home/claude/p7'; B = '/home/claude/p7-wip5-before'; U1 = '/home/claude/p7-wip4-unified1'
HERE = os.path.dirname(os.path.abspath(__file__)); log = []
def say(*a): s = ' '.join(str(x) for x in a); print(s); log.append(s)
def h(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
def sh(cmd): r = subprocess.run(cmd, capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
say('node --check phase7.test.js rc', sh(['node', '--check', P + '/tests/phase7.test.js'])[0])
for f in ['mutants_7.py', 'mutant_verdict_7.py', 'test_mutant_verdict_7.py', 'make_viz_archives.py']:
    ast.parse(open(P + '/tests/' + f, encoding='utf-8').read()); say('ast.parse ok', f)
for f in ['run_mutants_7.sh', 'run_matrix.sh']: say('bash -n', f, 'rc', sh(['bash', '-n', P + '/tests/' + f])[0])
pat = re.compile(r"\brec\(\s*(?:`((?:[^`\\]|\\.)*)`|'((?:[^'\\]|\\.)*)'|\"((?:[^\"\\]|\\.)*)\")\s*,")
def names(path):
    out = []
    for m in pat.finditer(open(path, encoding='utf-8').read()):
        t = next(g for g in m.groups() if g is not None); out.append(t.replace("\\'", "'").replace('\\"', '"').replace('\\\\', '\\'))
    return out
nb = names(B + '/phase7.test.js'); na = names(P + '/tests/phase7.test.js'); sb, sa = set(nb), set(na)
removed = [x for x in nb if x not in sa]; added = [x for x in na if x not in sb]
say('rec() literal names before/after:', len(nb), len(na)); [say('  REMOVED/CHANGED:', x[:140]) for x in removed]; [say('  ADDED/CHANGED:', x[:140]) for x in added]
assert len(removed) == 1 and len(added) == 1 and added[0].startswith(removed[0].split(':')[0] + ':') and added[0].startswith('W6 back to LED bars while still playing: the lit LEDs return')
old = [r['name'] for r in json.load(open(U1 + '/full/p7full.json'))['results']]
new = [added[0] if x == removed[0] else x for x in old]
assert len(old) == 162 and len(new) == 162 and len(set(new)) == 162 and removed[0] in old
say('expected check names: WIP4 full run', len(old), '-> WIP5', len(new), 'unique', len(set(new)), dict(sorted(Counter(re.match(r'(W\d|network|inventory)', n).group(1) for n in new).items())))
mj = json.load(open(HERE + '/../../../p7-wip5-cat/mutants.json')); bad = 0
for m in mj:
    sc = 'W%d' % m['scenario']; pool = [n for n in new if n.startswith(sc + ' ') or n.startswith(sc + ':')]
    for nd in m['must_fail'] + m['must_pass']:
        hits = [n for n in pool if nd in n]
        if len(hits) != 1: bad += 1; say('NEEDLE PROBLEM', m['id'], len(hits), nd[:100])
say('mutants', len(mj), 'needles checked', sum(len(m['must_fail']) + len(m['must_pass']) for m in mj), 'unresolved/ambiguous', bad); assert bad == 0
y7 = [m for m in mj if m['id'] == 'Y7-off-not-restartable'][0]; say('Y7 obligations unchanged:', json.dumps({k: y7[k] for k in ('scenario', 'must_fail', 'must_pass')}))
body = open(P + '/tests/phase7.test.js', encoding='utf-8').read()
for tok in ["bkL", "d.frames >= 5", "d.fd >= 5", "d.td === 0", "document.querySelector('#viz input[value=\"leds\"]').click(); return s"]: say('needle in harness:', tok, tok in body); assert tok in body
open(HERE + '/static-review.log', 'w').write('\n'.join(log) + '\n')
