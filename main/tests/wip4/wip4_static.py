# WIP4 STATIC review only (no browser, no suite, no runner). Run: python3 -I -B tests/wip4/wip4_static.py   (writes next to itself)
import ast, csv, hashlib, json, os, re, subprocess, sys
from collections import Counter
P = '/home/claude/p7'; B = '/home/claude/p7-wip4-before'; OLDCAT = '/home/claude/p7-wip3-cat'; NEWCAT = '/home/claude/p7-wip4-cat'; RUN1 = '/home/claude/p7-wip3-run1'; OUT = P + '/tests/wip4'
log = []
def say(*a): s = ' '.join(str(x) for x in a); print(s); log.append(s)
def h(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
def sh(cmd): r = subprocess.run(cmd, capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
# 1. syntax checks
say('node --check phase7.test.js:', sh(['node', '--check', P + '/tests/phase7.test.js'])[0])
for f in ['mutants_7.py', 'mutant_verdict_7.py', 'test_mutant_verdict_7.py', 'make_viz_archives.py']:
    try: ast.parse(open(P + '/tests/' + f, encoding='utf-8').read()); say('ast.parse', f, 'ok')
    except Exception as e: say('ast.parse', f, 'FAILED', e)
for f in ['run_mutants_7.sh', 'run_matrix.sh']: say('bash -n', f, sh(['bash', '-n', P + '/tests/' + f])[0])
# 2. check names before/after (regex over rec('...') literals; template names are handled through the run1 control names)
pat = re.compile(r"\brec\(\s*(?:`((?:[^`\\]|\\.)*)`|'((?:[^'\\]|\\.)*)'|\"((?:[^\"\\]|\\.)*)\")\s*,")
def names(path):
    out = []
    for m in pat.finditer(open(path, encoding='utf-8').read()):
        t = next(g for g in m.groups() if g is not None); out.append(t.replace("\\'", "'").replace('\\"', '"').replace('\\\\', '\\'))
    return out
nb = names(B + '/frozen/tests/phase7.test.js'); na = names(P + '/tests/phase7.test.js'); sb, sa = set(nb), set(na)
removed = [x for x in nb if x not in sa]; added = [x for x in na if x not in sb]
say('harness rec() literal names before/after:', len(nb), len(na)); [say('  REMOVED/CHANGED:', x) for x in removed]; [say('  ADDED/CHANGED:', x) for x in added]
old = [r['name'] for r in json.load(open(RUN1 + '/full/p7full.json'))['results']]
new = [x for x in old if x not in removed] + added
cnt = Counter(re.match(r'(W\d|network|inventory)', n).group(1) for n in new)
say('expected check names (run1 control names, minus renamed, plus renamed):', len(old), '->', len(new), 'unique', len(set(new)), dict(sorted(cnt.items())))
assert len(old) == 162 and len(new) == 162 and len(set(new)) == 162
# 3. needle resolution for all 81 mutants (substring must hit exactly one name of the mutant's scenario)
mj = json.load(open(NEWCAT + '/mutants.json')); bad = 0
for m in mj:
    sc = 'W%d' % m['scenario']; pool = [n for n in new if n.startswith(sc + ' ') or n.startswith(sc + ':')]
    for nd in m['must_fail'] + m['must_pass']:
        hits = [n for n in pool if nd in n]
        if len(hits) != 1: bad += 1; say('NEEDLE PROBLEM', m['id'], len(hits), nd[:100])
say('mutants', len(mj), 'needles checked:', sum(len(m['must_fail']) + len(m['must_pass']) for m in mj), 'unresolved or ambiguous:', bad)
# 4. old (WIP3) vs new catalog
oj = json.load(open(OLDCAT + '/mutants.json')); assert [m['id'] for m in oj] == [m['id'] for m in mj]
note = {'A4-shortcuts-leak': 'WIP4 metadata repair: must_pass "W3 the arrow keys move and select inside the group" (broken by the mutation itself: Up/Down preventDefault) replaced by two keyboard-independent isolation checks; patch and both must_fail needles unchanged. The first needle\'s CHECK (same prefix "W3 those arrow presses did not trigger the global shortcuts") now measures playback/volume at each of the six presses instead of the net.'}
rows = [['id', 'scenario', 'definition_status', 'wip3_must_fail', 'wip4_must_fail', 'wip3_must_pass', 'wip4_must_pass', 'wip3_variant_index_sha', 'wip4_variant_index_sha', 'wip3_variant_style_sha', 'wip4_variant_style_sha', 'wip4_note']]; chg = []
for o, n in zip(oj, mj):
    i = o['id']; vo = [h(f'{OLDCAT}/{i}/{f}') for f in ('index.html', 'style.css')]; vn = [h(f'{NEWCAT}/{i}/{f}') for f in ('index.html', 'style.css')]
    c = (o != n) or vo != vn
    if c: chg.append(i)
    rows.append([i, n['scenario'], 'CHANGED' if c else 'unchanged', ' || '.join(o['must_fail']), ' || '.join(n['must_fail']), ' || '.join(o['must_pass']), ' || '.join(n['must_pass']), vo[0], vn[0], vo[1], vn[1], note.get(i, '')])
csv.writer(open(OUT + '/catalog-mapping-81-WIP3-to-WIP4.tsv', 'w', newline=''), delimiter='\t').writerows(rows)
say('81 ids, same order; definitions changed:', chg, '; every variant index/style sha identical to WIP3:', all(r[7] == r[8] and r[9] == r[10] for r in rows[1:]))
say('catalog mutants.json sha256: WIP3', h(OLDCAT + '/mutants.json'), 'WIP4', h(NEWCAT + '/mutants.json'))
open(OUT + '/static-review.log', 'w').write('\n'.join(log) + '\n')
