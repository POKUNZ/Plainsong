#!/usr/bin/env python3
"""Phase 6 mutation checks: writes one mutated copy of the app per safeguard (index.html with ONE safeguard removed or reverted to an unsafe design, style.css unchanged) and mutants.json.
  python3 -I mutants_6.py <project-dir> <out-dir>
tests/run_mutants_6.sh serves each mutant and runs the scenario that must notice; a mutant counts as DETECTED only if EVERY check named in must_fail FAILS on it (each is a unique substring of one exact check name
resolved in the unmutated control run) and every must_pass check still passes (the defect is the intended one). A mutant the suite does not notice is reported as such, never hidden."""
import sys, os, json, shutil
proj, out = sys.argv[1], sys.argv[2]
src = open(os.path.join(proj, 'index.html'), encoding='utf-8').read()
M = []; BAD = []
def mut(mid, desc, scn, needle, *pairs, must_pass=()):
    assert isinstance(scn, int) and not isinstance(scn, bool)
    s = src
    for p in pairs:
        old, new, cnt = (p + (1,))[:3]
        if s.count(old) != cnt:
            BAD.append((mid, s.count(old), cnt, old[:90])); return
        s = s.replace(old, new)
    assert s != src, mid
    d = os.path.join(out, mid); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(s)
    shutil.copy(os.path.join(proj, 'style.css'), os.path.join(d, 'style.css'))
    M.append({'id': mid, 'desc': desc, 'scenario': scn, 'must_fail': [needle] if isinstance(needle, str) else list(needle), 'must_pass': list(must_pass)})

HEX = "const ccHex = v => typeof v === 'string' && /^#[0-9a-fA-F]{6}$/.test(v) ? v.toLowerCase() : null;"
# ---- strict validation (K1 / K5)
mut('H1-short-hex-accepted', 'a color may be 3 to 8 hex digits (#fff, #ffffffff)', 1, ['K1: ccHex accepts exactly', 'K1: ccSet refuses every invalid color'],
    (HEX, "const ccHex = v => typeof v === 'string' && /^#[0-9a-fA-F]{3,8}$/.test(v) ? v.toLowerCase() : null;"), must_pass=['K1: after the generated runs a reset leaves no color property inline'])
mut('H2-hex-unanchored', 'the color pattern is not anchored (a payload around a hex value passes)', 1, ['K1: ccHex accepts exactly', 'K1: ccSet refuses every invalid color'],
    (HEX, "const ccHex = v => typeof v === 'string' && /#[0-9a-fA-F]{6}/.test(v) ? v.toLowerCase() : null;"), must_pass=['K1: after the generated runs a reset leaves no color property inline'])
mut('H3-no-lowercase-normalization', 'the color helper returns the text as given instead of the lower-case form', 5, 'K5 the API accepts "#ABCDEF" but normalizes',
    (HEX, "const ccHex = v => typeof v === 'string' && /^#[0-9a-fA-F]{6}$/.test(v) ? v : null;"))
mut('H4-store-raw-text', 'ccSet stores the text as typed (upper-case) instead of the normalized value', 5, 'K5 the API accepts "#ABCDEF" but normalizes',
    ("CC.rec[role] = h; CC.state = 'custom';", "CC.rec[role] = text; CC.state = 'custom';"))
mut('R1-reader-accepts-uppercase-stored', 'the strict reader accepts upper-case hex in a STORED record', 5, 'K5 refused "stored upper-case hex": the default colors',
    ("else if (ccHex(o[k]) === null || ccHex(o[k]) !== o[k]) problems.push(", "else if (ccHex(o[k]) === null) problems.push("), must_pass=['K5 refused "not JSON": the default colors'])
mut('R2-reader-ignores-unknown-keys', 'unknown keys in a stored record are ignored', 5, ['K5 refused "valid role plus an unknown key": the default colors', 'K5 refused "__proto__ key": the dialog says'],
    ("problems.push(`unknown key ${k}`);", "void 0;"), must_pass=['K5 refused "not JSON": the default colors'])
mut('R3-reader-ignores-version', 'the record version is not checked', 5, 'K5 refused "wrong version": the default colors',
    ("if (o.v !== 1) problems.push('v must be 1');", ""), must_pass=['K5 refused "not JSON": the default colors'])
mut('R4-reader-no-length-cap', 'the 400-character cap on a stored record is removed', 5, 'K5 refused "valid record whose only fault is length (whitespace padded past 400)": the default colors',
    ("if (typeof t !== 'string' || t.length > CC.MAX) return bad(", "if (typeof t !== 'string') return bad("), must_pass=['K5 refused "not JSON": the default colors'])
mut('R5-eager-rewrite-of-bad-record', 'a refused record is removed from storage while loading', 5, 'K5 refused "not JSON": the page did not rewrite',
    ("if (r.problems.length) { CC.state = 'ignored'; CC.problem = r.problems[0]; return; }", "if (r.problems.length) { CC.state = 'ignored'; CC.problem = r.problems[0]; try { localStorage.removeItem(CC.KEY); } catch (e) { } return; }"), must_pass=['K5 refused "not JSON": the default colors'])
mut('R6-read-at-load-unguarded', 'a blocked read of the color record at load is not caught', 5, 'K5 reads blocked at load: the app starts',
    ("try { t = localStorage.getItem(CC.KEY); } catch (e) { t = null; }", "t = localStorage.getItem(CC.KEY);"))
mut('R7-unknown-role-accepted', 'ccSet accepts an unknown role', 1, 'K1: ccSet refuses every invalid color and every unknown role',
    ("if (!CC.ROLES.includes(role)) return { ok: false, msg: 'Unknown color.' };\n      const h = ccHex(text);", "const h = ccHex(text);"), must_pass=['K1: ccHex accepts exactly'])
# ---- derived accent (K1 / K2)
mut('D1-no-accent-text', 'a custom accent does not set --accent-text', 2, 'K2 accent set: every color property is the custom value',
    ("st.setProperty('--accent-text', v.text); ", ""), must_pass=['K2 start: every color property'])
mut('D2-no-on-accent', 'a custom accent does not set --on-accent', 2, 'K2 accent set: every color property is the custom value',
    ("st.setProperty('--on-accent', v.on); ", ""), must_pass=['K2 start: every color property'])
mut('D3-no-sel', 'a custom accent does not set --sel', 2, 'K2 accent set: every color property is the custom value',
    ("st.setProperty('--sel', v.sel);", ""), must_pass=['K2 start: every color property'])
mut('D4-on-accent-always-white', '--on-accent is always white', 1, 'K1 light: for 300 accents',
    ("const on = ccContrast(hex, '#ffffff') >= ccContrast(hex, '#000000') ? '#ffffff' : '#000000';", "const on = '#ffffff';"), must_pass=['K1: ccHex accepts exactly'])
mut('D5-accent-text-not-shaded', '--accent-text is the accent itself, never shaded for contrast', 1, ['K1 light: for 300 accents', 'K1 dark: for 300 accents'],
    ("while (worst(txt) < 4.5 && k < 50) { k++;", "while (false) { k++;"), must_pass=['K1: ccHex accepts exactly'])
mut('D6-contrast-threshold-3', 'the accent-text contrast target is lowered from 4.5 to 3', 1, ['K1 light: for 300 accents'],
    ("while (worst(txt) < 4.5 && k < 50) { k++;", "while (worst(txt) < 3 && k < 50) { k++;"), must_pass=['K1: ccHex accepts exactly'])
# D7 note: with the default light surfaces --bg is the darkest of the three, so the worst contrast of a dark-shaded text is always against --bg and the mutant is EQUIVALENT in the light theme; in the dark theme (white-ward shading) the worst surface is --raise, so only the DARK check can see it. The first catalog named the light check (it passed, SURVIVED-OTHER in the unified-46 run of 12 Nov); the dark check is the correct intended assertion.
mut('D7-contrast-vs-bg-only', 'accent-text contrast is checked against --bg only, not --panel and --raise', 1, 'K1 dark: for 300 accents',
    ("return ['--bg', '--panel', '--raise'].map(k => g(k)).filter(Boolean);", "return ['--bg'].map(k => g(k)).filter(Boolean);"), must_pass=['K1: ccHex accepts exactly', 'K1 light: for 300 accents'])
mut('D8-shade-wrong-direction', 'in the dark theme the accent text is shaded toward black instead of white', 1, 'K1 dark: for 300 accents',
    ("txt = ccShade(hex, (dark ? 1 : -1) * k * .02);", "txt = ccShade(hex, -1 * k * .02);"), must_pass=['K1 light: for 300 accents'])
# ---- reset and theme behaviour (K2 / K3)
mut('T1-theme-change-no-reapply', 'a theme change does not re-derive the custom accent', 3, ['K3 dark: the accent is re-derived against the DARK backgrounds', 'K3 OS scheme light→dark'],
    ("themeIcon() { $('#themeBtn').innerHTML = ico(isDark() ? 'sun' : 'moon'); ccApply(); readLeds(); paintMeter(); }", "themeIcon() { $('#themeBtn').innerHTML = ico(isDark() ? 'sun' : 'moon'); readLeds(); paintMeter(); }"), must_pass=['K3 light with accent+green customised'])
mut('T2-os-listener-removed', 'the OS color-scheme listener is removed', 3, 'K3 OS scheme light→dark',
    ("matchMedia('(prefers-color-scheme: dark)').addEventListener('change', themeIcon);", ""), must_pass=['K3 light with accent+green customised'])
mut('T3-reset-hardcodes-light-palette', 'reset writes the light-theme palette inline instead of removing the overrides', 3, 'K3 Reset all while dark returns exactly the dark defaults',
    ("for (const role of CC.ROLES) for (const p of CC_PROPS[role]) st.removeProperty(p);", "for (const role of CC.ROLES) for (const p of CC_PROPS[role]) st.setProperty(p, { '--accent': '#f0b429', '--accent-text': '#8a5600', '--on-accent': '#1d1500', '--sel': 'rgba(240, 180, 41, .2)', '--led-g': '#2fb67c', '--led-y': '#e2a417', '--led-r': '#e0524f', '--led-off': '#d2d9e3' }[p]);"), must_pass=['K3 light with accent+green customised'])
mut('T4-reset-leaves-sel', 'resetting the accent leaves its --sel override behind', 2, 'K2 after resetting accent: exactly the properties',
    ("accent: ['--accent', '--accent-text', '--on-accent', '--sel'], g:", "accent: ['--accent', '--accent-text', '--on-accent'], g:"), must_pass=['K2 start: exactly the properties'])
mut('T5-set-does-not-persist', 'ccSet claims success but never writes the record', 2, 'K2 accent set: localStorage "ps-colors" is exactly',
    ("return { ok: true, saved: ccPersist(), color: h };", "return { ok: true, saved: true, color: h };"), must_pass=['K2 start: localStorage'])
mut('T6-no-focus-after-reset', 'after a single Reset the focus is lost', 2, 'K2 reset g: focus moves to its picker',
    ("const inp = $('#cc_' + role, d); if (inp) inp.focus(); });", "});"), must_pass=['K2 reset g: the status line says so'])
mut('T7-no-focus-after-reset-all', 'after Reset all the focus is lost', 2, 'K2 Reset all: status, focus and disabled state',
    ("note.textContent = ''; say(r, 'All colors are back to the defaults.'); $('#cc_accent', d).focus(); });", "note.textContent = ''; say(r, 'All colors are back to the defaults.'); });"))
mut('T8-reset-never-disabled', 'Reset buttons are never disabled', 0, 'K0: opening the dialog shows five pickers holding the CURRENT defaults',
    ("if (rb) rb.disabled = !custom;", "if (rb) rb.disabled = false;"), must_pass=['K0: closing the dialog returns focus'])
# T9 history: the first catalog had 'T9-close-no-focus-return' (the app's own opener.focus() removed). It SURVIVED in the unified-46 run of 11 Nov, because Chromium's native <dialog> close already returns focus to the previously focused element: that mutant is EQUIVALENT in this browser, not a test gap. It is replaced by a mutant that actually changes the observable behaviour (focus sent to the wrong control).
mut('T9-close-focus-to-wrong-control', 'closing the dialog sends focus to another header button instead of the Colors button', 0, 'K0: closing the dialog returns focus to the Colors button',
    ("d.removeAttribute('aria-labelledby'); if (opener && opener.isConnected && opener.focus) opener.focus(); }, { once: true });", "d.removeAttribute('aria-labelledby'); if (opener && opener.isConnected && opener.focus) document.querySelector('#themeBtn').focus(); }, { once: true });"), must_pass=['K0: opening the dialog shows five pickers'])
mut('T10-reset-all-keeps-bad-record', 'Reset all does not remove a refused record from storage', 5, 'K5 "Reset all colors" on a refused record removes it',
    ("return { ok: true, saved: ccPersist() };", "return { ok: true, saved: Object.keys(CC.rec).length ? ccPersist() : true };"), must_pass=['K5 refused "not JSON": the default colors'])
# ---- LED canvas (K8) and restore (K6)
mut('L1-theme-change-no-led-reread', 'a theme change repaints the meter but does not re-read the LED colors', 8, ['K8 theme button to dark (nothing customised)', 'K8 OS scheme light→dark'],
    ("ccApply(); readLeds(); paintMeter(); }", "ccApply(); paintMeter(); }"), must_pass=['K8 after setting g:'])
mut('L2-set-no-led-repaint', 'choosing an LED color does not refresh the LED colors', 8, 'K8 after setting g:',
    ("ccApply(); readLeds(); paintMeter();\n      return { ok: true, saved: ccPersist(), color: h };", "ccApply();\n      return { ok: true, saved: ccPersist(), color: h };"), must_pass=['K8 the meter canvas is rendered'])
mut('L3-reset-no-led-repaint', 'a reset does not refresh the LED colors', 8, ['K8 after resetting only green', 'K8 after Reset all'],
    ("ccApply(); readLeds(); paintMeter();\n      return { ok: true, saved: ccPersist() };", "ccApply();\n      return { ok: true, saved: ccPersist() };"), must_pass=['K8 after setting g:'])
mut('B1-colors-in-backup-allowlist', 'the backup allow-list also exports ps-colors', 6, ['K6 the backup boundary is unchanged', 'K6 the backup made while all five colors were customised'],
    ("lsAllow: ['ps-theme']", "lsAllow: ['ps-theme', 'ps-colors']"))
mut('B2-restore-no-theme-refresh', 'a restore changes the theme but does not re-derive the colors', 6, 'K6 after the restore the THEME is the backup',
    ("document.documentElement.dataset.theme = v; themeIcon();\n", "document.documentElement.dataset.theme = v;\n"), must_pass=['K6 the backup boundary is unchanged'])
# ---- honest persistence (K5)
mut('P1-saved-without-readback', 'the write is reported as saved without reading it back', 5, ['K5 dropped write: applied for this visit', 'K5 first write fails: status says visit-only'],
    ("localStorage.setItem(CC.KEY, t); CC.saved = localStorage.getItem(CC.KEY) === t; }", "localStorage.setItem(CC.KEY, t); CC.saved = true; }"), must_pass=['K5 quota error: both colors'])
mut('P2-status-always-saved', 'the status line always says "Saved in this browser."', 5, ['K5 dropped write: applied for this visit', 'K5 quota error: both colors', 'K5 localStorage denied entirely: the color applies'],
    ("status.textContent = r.saved ? what + ' Saved in this browser.' : what + ' For this visit only: this browser would not keep the setting.';", "status.textContent = what + ' Saved in this browser.';"))
mut('P3-failure-counts-as-saved', 'a storage exception is treated as a successful save', 5, ['K5 quota error: both colors', 'K5 removal blocked: Reset all', 'K5 localStorage denied entirely: the color applies'],
    ("} catch (e) { CC.saved = false; }\n      return CC.saved;", "} catch (e) { CC.saved = true; }\n      return CC.saved;"))
# ---- accessibility (K7)
mut('A1-dialog-unnamed', 'the dialog element itself is not named', 7, 'K7 the <dialog> ITSELF is a modal dialog named "Colors"',
    ("d.setAttribute('aria-labelledby', 'ccTitle');", ""), must_pass=['K7 each color picker is a native color input'])
mut('A2-stale-name-kept', 'the shared dialog element keeps a previous name when reused', 7, 'K7 another dialog opened through the shared element',
    ("d.removeAttribute('aria-labelledby'); d.removeAttribute('aria-label'); d.innerHTML = html;", "d.innerHTML = html;"), must_pass=['K7 the <dialog> ITSELF is a modal dialog named "Colors"'])
mut('A3-name-not-removed-on-close', 'closing the Colors dialog leaves its name on the shared element', 7, 'K7 closing the dialog removes the "Colors" name',
    ("d.addEventListener('close', () => { d.removeAttribute('aria-labelledby'); if (opener", "d.addEventListener('close', () => { if (opener"), must_pass=['K7 the <dialog> ITSELF is a modal dialog named "Colors"'])
mut('A4-status-not-live', 'the status line is not a polite live region', 7, 'K7 results are announced through a polite status region',
    ('<p id="ccStatus" class="cc-status" role="status" aria-live="polite"></p>', '<p id="ccStatus" class="cc-status"></p>'), must_pass=['K7 the <dialog> ITSELF is a modal dialog named "Colors"'])
mut('A5-reset-unnamed', 'the Reset buttons lose their accessible names', 7, 'K7 each Reset is a real button',
    ('aria-label="Reset ${CC_LABEL[r]} to its default color"', 'aria-label=""'), must_pass=['K7 each color picker is a native color input'])
mut('A6-label-detached', 'the color pickers lose their label association', 7, 'K7 each color picker is a native color input with exactly one visible label',
    ('<label for="cc_${r}">', '<label>'), must_pass=['K7 each Reset is a real button'])
# ---- added after the WIP2 review: hostile archive refusal, volume compatibility
mut('B3-restore-accepts-unknown-ls-key', 'a restore no longer refuses a backup whose browser-storage section carries a key outside the allow-list (so a hostile ps-colors entry is read)', 6, ['K6 hostile bad-pscolors-with-theme', 'K6 hostile bad-pscolors-only'],
    ("if (!BACKUP.lsAllow.includes(k)) throw dbad('localstorage', 'The file carries a browser-storage key Plainsong doesn’t restore, so it won’t be read.', [k]);", "void 0;"), must_pass=['K6 control ok-theme-only-regenerated', 'K6 the independent generator wrote', 'K6 prerequisite for the hostile checks'])
mut('V1-reset-touches-volume', 'a color reset also resets the volume to its default', 4, 'K4 Reset all left the non-default volume',
    ("      return { ok: true, saved: ccPersist() };\n    }\n    function ccDefaultHex", "      S.vol = .8; applyVol();\n      return { ok: true, saved: ccPersist() };\n    }\n    function ccDefaultHex"), must_pass=['K4 prerequisite: a non-default volume'])
mut('V2-set-touches-volume', 'choosing a color also changes the volume', 4, 'K4 setting all five colors and the theme changed neither the volume',
    ("CC.rec[role] = h; CC.state = 'custom';", "CC.rec[role] = h; S.vol = 1; applyVol(); CC.state = 'custom';"), must_pass=['K4 prerequisite: a non-default volume'])
for b in BAD: print('ANCHOR MISMATCH', b)
if BAD: sys.exit(1)
json.dump(M, open(os.path.join(out, 'mutants.json'), 'w'), indent=1)
print(len(M), 'mutants written')
