#!/usr/bin/env python3
"""Phase 7 mutation checks: writes one mutated copy of the app per safeguard (index.html and, where the safeguard is in CSS, style.css with ONE safeguard removed or reverted to an unsafe design) and mutants.json.
  python3 -I mutants_7.py <project-dir> <out-dir>
tests/run_mutants_7.sh serves each mutant and runs the scenario that must notice; a mutant counts as DETECTED only if EVERY check named in must_fail FAILS on it (each is a unique substring of one exact check name
resolved in the unmutated control run of that scenario) and every must_pass check still passes (the defect is the intended one). A mutant the suite does not notice is reported as such, never hidden.
Mutant ids must be canonical-safe ([A-Za-z0-9][A-Za-z0-9-]{0,63}): the generator refuses anything else, and so does the classifier. Nothing here edits the tested project: mutants are written to <out-dir>/<id>/."""
import sys, os, json, shutil, re
proj, out = sys.argv[1], sys.argv[2]
src = open(os.path.join(proj, 'index.html'), encoding='utf-8').read()
css = open(os.path.join(proj, 'style.css'), encoding='utf-8').read()
M = []; BAD = []
ID_RE = re.compile(r'[A-Za-z0-9][A-Za-z0-9-]{0,63}')
def mut(mid, desc, scn, needle, *pairs, must_pass=(), css_pairs=()):
    assert isinstance(scn, int) and not isinstance(scn, bool)
    assert ID_RE.fullmatch(mid) and '\n' not in mid, mid
    assert all(m['id'] != mid for m in M), 'duplicate ' + mid
    s = src; c = css
    for p in pairs:
        old, new, cnt = (p + (1,))[:3]
        if s.count(old) != cnt:
            BAD.append((mid, s.count(old), cnt, old[:90])); return
        s = s.replace(old, new)
    for p in css_pairs:
        old, new, cnt = (p + (1,))[:3]
        if c.count(old) != cnt:
            BAD.append((mid, c.count(old), cnt, 'CSS ' + old[:90])); return
        c = c.replace(old, new)
    assert s != src or c != css, mid
    d = os.path.join(out, mid); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(s)
    open(os.path.join(d, 'style.css'), 'w', encoding='utf-8').write(c)
    M.append({'id': mid, 'desc': desc, 'scenario': scn, 'must_fail': [needle] if isinstance(needle, str) else list(needle), 'must_pass': list(must_pass)})

# ============================================================ W0: defaults, structure, no writes, no graph
mut('D1-load-writes-key', 'loading the page writes the default mode into storage', 0, ['W0 loading the page and opening Now Playing writes nothing', 'W0 the storage trace'],
    ("      if (t === null) return;\n      const m = vzParse(t);", "      try { localStorage.setItem(VZ.KEY, VZ.DEFAULT); } catch (e) { }\n      if (t === null) return;\n      const m = vzParse(t);"),
    must_pass=['W0 the selector is a native fieldset with the visible legend'])
mut('D2-legend-renamed', 'the group legend is not "Visualizer"', 0, 'W0 the selector is a native fieldset with the visible legend',
    ('<legend>Visualizer</legend>', '<legend>Visuals</legend>'), must_pass=['W0 by default exactly one radio is checked'])
mut('D3-default-not-leds', 'the page starts with Waveform checked instead of LED bars', 0, 'W0 by default exactly one radio is checked',
    ("mode: 'leds', state: 'default', problem: '', saved: true, msg: '' };", "mode: 'scope', state: 'default', problem: '', saved: true, msg: '' };\n    VZ.DEFAULT = 'scope';"),
    must_pass=['W0 the selector is a native fieldset with the visible legend'])
mut('D4-graph-built-at-boot', 'the audio graph is created at load just by showing the selector', 0, 'W0 no audio graph exists before the first local song is played',
    ("      VZ.mode = m; VZ.state = m === VZ.DEFAULT ? 'default' : 'custom';\n    }", "      VZ.mode = m; VZ.state = m === VZ.DEFAULT ? 'default' : 'custom';\n    }\n    try { setTimeout(() => ensureGraph(), 50); } catch (e) { }"),
    must_pass=['W0 the selector holds exactly five native radio inputs'])
mut('D5-status-not-live', 'the message line is no longer a polite status region', 0, 'W0 with nothing playing the state line says',
    ('id="vizMsg" role="status" aria-live="polite"', 'id="vizMsg" aria-live="off"'), must_pass=['W0 the selector holds exactly five native radio inputs'])
mut('D6-idle-text-wrong', 'the idle state line says something else', 0, 'W0 with nothing playing the state line says',
    ("if (!S.cur) return 'Nothing playing.';", "if (!S.cur) return 'Idle.';"), must_pass=['W0 the selector is a native fieldset with the visible legend'])
mut('D7-extra-analyser-call-site', 'a second requestAnimationFrame(meterFrame) call site (a second loop) is added', 0, 'W0 the source still has exactly one analyser',
    ("function startMeter() { vzSyncState();", "function startMeter() { requestAnimationFrame(() => { }); requestAnimationFrame(meterFrame); vzSyncState();"),
    must_pass=['W0 the selector is a native fieldset with the visible legend'])

# ============================================================ W1: exact canvas output per mode
mut('R1-scope-draws-levels', 'Waveform is drawn from the spectrum bands instead of the time-domain samples', 1, 'W1 Waveform: the accent line passes',
    ("const v = Math.max(-1, Math.min(1, M.wv[i] * 1.8))", "const v = Math.max(-1, Math.min(1, M.lv[i % N] * 1.8))"),
    must_pass=['W1 Mirror outline'])
mut('R2-scope-wrong-gain', 'Waveform amplitude gain is 0.5 instead of 1.8', 1, 'W1 Waveform: the accent line passes',
    ("M.wv[i] * 1.8)", "M.wv[i] * 0.5)"), must_pass=['W1 Mirror outline'])
mut('R3-scope-no-centerline', 'Waveform has no unlit-color centerline', 1, 'W1 Waveform: the unlit-color centerline is visible',
    ("ctx.lineTo(w, Math.round(mid) + .5); ctx.stroke();", "ctx.lineTo(w, Math.round(mid) + .5);"), must_pass=['W1 Waveform: the accent line passes'])
mut('R4-scope-line-green', 'the Waveform trace uses the LED green instead of the accent', 1, ['W1 Waveform uses only the accent and the unlit color', 'W1 Waveform: the accent line passes'],
    ("ctx.strokeStyle = c.a; ctx.lineWidth = Math.max(2, 2 * d);", "ctx.strokeStyle = c.g; ctx.lineWidth = Math.max(2, 2 * d);"), must_pass=['W1 Mirror outline'])
mut('R5-mirror-no-outline', 'Mirror has no accent outline (fill only)', 1, 'W1 Mirror outline',
    ("ctx.strokeStyle = c.a; ctx.lineWidth = Math.max(1.5, 1.5 * d); ctx.stroke();", "void 0;"), must_pass=['W1 Mirror: the peak ticks'])
mut('R6-mirror-not-mirrored', 'the lower half of Mirror is drawn on the upper side (no mirror)', 1, 'W1 Mirror: for every band tall enough',
    ("for (let i = N - 1; i >= 0; i--) ctx.lineTo(xs(i), mid + M.lv[i] * amp);", "for (let i = N - 1; i >= 0; i--) ctx.lineTo(xs(i), mid - M.lv[i] * amp);"), must_pass=['W1 Mirror: the peak ticks'])
mut('R7-mirror-no-ticks', 'Mirror draws no peak ticks', 1, 'W1 Mirror: the peak ticks',
    ("for (let i = 0; i < N; i++) if (M.pk[i] > .03) {", "for (let i = 0; i < N; i++) if (false) {"), must_pass=['W1 Mirror outline'])
mut('R8-mirror-fill-opaque', 'the Mirror fill is fully opaque instead of 35%', 1, 'W1 Mirror: for every band tall enough',
    ("ctx.globalAlpha = .35; ctx.fillStyle = c.a; ctx.fill();", "ctx.globalAlpha = 1; ctx.fillStyle = c.a; ctx.fill();"), must_pass=['W1 Mirror outline'])
mut('R9-spec-threshold', 'Spectrogram skips every cell below 50% instead of 6%', 1, 'W1 Spectrogram: 103 sampled cells',
    ("if (v < .06) continue;", "if (v < .5) continue;"), must_pass=['W1 Spectrogram baseline'])
mut('R10-spec-colors-reversed', 'Spectrogram maps low levels to red and high to green', 1, 'W1 Spectrogram: 103 sampled cells',
    ("v < .35 ? c.g : v < .7 ? c.y : c.r;", "v < .35 ? c.r : v < .7 ? c.y : c.g;"), must_pass=['W1 Spectrogram baseline'])
mut('R11-spec-no-baseline', 'Spectrogram draws no baseline in the unlit color', 1, 'W1 Spectrogram baseline',
    ("ctx.fillStyle = c.off; ctx.fillRect(0, h - Math.max(1, d), w, Math.max(1, d));", "void 0;"), must_pass=['W1 Spectrogram: 103 sampled cells'])
mut('R12-spec-band0-on-top', 'Spectrogram draws band 0 at the top instead of the bottom', 1, 'W1 Spectrogram: 103 sampled cells',
    ("Math.floor(h - (b + 1) * rh)", "Math.floor(b * rh)"), must_pass=['W1 Spectrogram baseline'])
mut('R13-spec-newest-left', 'Spectrogram puts the newest column at the left', 1, 'W1 Spectrogram: 103 sampled cells',
    ("x = x0 + k * cw;", "x = x0 + (n - 1 - k) * cw;"), must_pass=['W1 Spectrogram baseline'])
mut('R14-spec-opaque', 'Spectrogram cells ignore the level (always fully opaque)', 1, 'W1 Spectrogram: 103 sampled cells',
    ("ctx.globalAlpha = .35 + .65 * v;", "ctx.globalAlpha = 1;"), must_pass=['W1 Spectrogram baseline'])
mut('R15-off-draws-leds', 'Off still draws the LED bars', 1, 'W1 Off: the canvas is completely transparent',
    ("      if (VZ.mode === 'off') return;\n      if (VZ.mode !== 'leds') { paintViz(ctx, w, h); return; }", "      if (VZ.mode !== 'leds' && VZ.mode !== 'off') { paintViz(ctx, w, h); return; }"), must_pass=['W1 Waveform: the accent line passes'])
mut('R16-accent-hardcoded', 'the accent is a constant instead of the (custom) --accent color', 1, ['W1 choosing a custom accent through the Colors dialog', 'W1 the custom accent also drives Mirror'],
    ("off: g('--led-off'), a: g('--accent') };", "off: g('--led-off'), a: '#f0b429' };"), must_pass=['W1 custom LED colors drive Spectrogram'])
mut('R17-led-colors-hardcoded', 'Spectrogram ignores the custom LED colors', 1, 'W1 custom LED colors drive Spectrogram',
    ("M.c = { g: g('--led-g'), y: g('--led-y'), r: g('--led-r'), off:", "M.c = { g: '#3ecf8e', y: '#f0b429', r: '#ef5b5b', off:"), must_pass=['W1 choosing a custom accent through the Colors dialog'])
mut('R18-theme-no-repaint', 'a theme switch does not re-read the colors or repaint', 1, 'W1 switching the theme repaints Waveform at once',
    ("store.set('ps-theme', n); themeIcon(); };", "store.set('ps-theme', n); $('#themeBtn').innerHTML = ico(isDark() ? 'sun' : 'moon'); ccApply(); };"),   # WIP3: ONLY the theme-button click handler stops re-reading the colors and repainting; the boot path (themeIcon) keeps readLeds(), so the first light-theme check still sees the right palette and only the light-to-dark probe can notice
    must_pass=['W1 choosing a custom accent through the Colors dialog'])
mut('R19-dpr-ignored', 'the canvas buffer ignores the device pixel ratio', 1, 'W1 device pixel ratio 2: the canvas buffer',
    ("M.cv.width = Math.max(1, Math.round(r.width * d)); M.cv.height = Math.max(1, Math.round(r.height * d));", "M.cv.width = Math.max(1, Math.round(r.width)); M.cv.height = Math.max(1, Math.round(r.height));"),
    must_pass=['W1 Waveform: the accent line passes'])
mut('R20-leds-unchanged-broken', 'LED bars change: segments above 60% become red', 1, 'W1 LED bars: all 280 segment centers',
    ("s < SEG * .6 ? M.c.g : s < SEG * .85 ? M.c.y : M.c.r;", "s < SEG * .3 ? M.c.g : s < SEG * .85 ? M.c.y : M.c.r;"), must_pass=['W1 Waveform: the accent line passes'])

# ============================================================ W2: live playback, one graph, mode-specific data
mut('L1-scope-reads-frequency-too', 'Waveform reads the frequency data as well as the time-domain data', 2, 'W2 in Waveform mode ONLY time-domain data is read',
    ("      if (freq) G.an.getByteFrequencyData(M.bins);\n      else if (live) {", "      if (live) G.an.getByteFrequencyData(M.bins);\n      if (live && scope) {"), must_pass=['W2 Waveform while really playing: the accent trace swings'])
mut('L2-leds-reads-time-domain', 'every non-Waveform mode also reads the time-domain data', 2, 'W2 in LED bars mode only the frequency data is read',
    ("if (freq) G.an.getByteFrequencyData(M.bins);", "if (freq) { G.an.getByteFrequencyData(M.bins); G.an.getByteTimeDomainData(new Uint8Array(G.an.fftSize)); }"), must_pass=['W2 LED bars while really playing'])
mut('L3-scope-flat', 'Waveform never takes the time-domain samples (stays flat while playing)', 2, 'W2 Waveform while really playing: the accent trace swings',
    ("M.wv[i] = (M.td[Math.min(M.td.length - 1, Math.floor(i * M.td.length / W))] - 128) / 128;", "M.wv[i] = 0;"), must_pass=['W2 prerequisite: a local song is really playing'])
mut('L4-spec-uncapped', 'the Spectrogram history grows without the 120 column cap', 2, 'W2 Spectrogram history is capped at 120 columns',
    ("if (M.hist.length > M.HN) M.hist.shift();", "if (M.hist.length > M.HN * 4) M.hist.shift();"), must_pass=['W2 Mirror while really playing'])
mut('L5-spec-no-history', 'the Spectrogram never records history', 2, ['W2 Spectrogram while really playing: history grows', 'W2 Spectrogram scrolls'],
    ("{ M.hist.push(M.lv.slice()); if (M.hist.length > M.HN) M.hist.shift(); }", "{ }"), must_pass=['W2 Mirror while really playing'])
mut('L6-off-keeps-loop', 'Off keeps scheduling frames', 2, 'W2 Off while really playing',
    ("if (VZ.mode === 'off') { paintMeter(); vzSyncState(); return; }", "if (VZ.mode === 'off') { paintMeter(); vzSyncState(); M.raf = requestAnimationFrame(meterFrame); return; }"), must_pass=['W2 Off analyses nothing'])
mut('L7-off-analyses', 'Off still reads the analyser', 2, 'W2 Off analyses nothing',
    ("if (VZ.mode === 'off') { paintMeter(); vzSyncState(); return; }", "if (VZ.mode === 'off') { if (G) G.an.getByteFrequencyData(M.bins); paintMeter(); vzSyncState(); return; }"), must_pass=['W2 Off while really playing'])
mut('L8-second-analyser', 'a second analyser node is created when a mode is chosen', 2, 'W2 after every mode has been chosen while playing',   # WIP3: the new post-cycle graph check (the earlier one runs before any mode is chosen)
    ("      vzSync(); vzSyncState(); paintMeter(); startMeter();\n      return { ok: true, saved, mode };", "      try { if (G) G.ctx.createAnalyser(); } catch (e) { }\n      vzSync(); vzSyncState(); paintMeter(); startMeter();\n      return { ok: true, saved, mode };"), must_pass=['W2 prerequisite: a local song is really playing'])
mut('L9-leaving-off-no-restart', 'choosing a mode after Off does not restart the loop', 2, 'W2 leaving Off while playing brings the picture back',
    ("      vzSync(); vzSyncState(); paintMeter(); startMeter();\n      return { ok: true, saved, mode };", "      vzSync(); vzSyncState(); paintMeter();\n      return { ok: true, saved, mode };"), must_pass=['W2 Off analyses nothing'])
mut('L10-mirror-lopsided', 'Mirror draws the lower half at half height', 2, 'W2 Mirror is symmetric about the middle',
    ("ctx.lineTo(xs(i), mid + M.lv[i] * amp);", "ctx.lineTo(xs(i), mid + M.lv[i] * amp * .4);"), must_pass=['W2 Mirror while really playing'])

# ============================================================ W3: keyboard, accessibility, contrast, reduced motion, narrow screens
mut('A1-radios-not-grouped', 'the radios do not share one name (no native arrow-key group)', 3, 'W3 the arrow keys move and select inside the group',   # WIP3: the "accessibility tree" needle was dropped: the group name comes from the fieldset legend and each radio's name from its label, neither of which depends on the radios' name attribute, so that check could never fail on this mutant
    ('name="viz" value="scope"', 'name="viz-b" value="scope"'), must_pass=['W3 each choice has visible text'])
mut('A2-legend-hidden', 'the group has no visible legend (hidden)', 3, 'W3 the group legend "Visualizer" is really VISIBLE',   # WIP3: needle is the new visibility check (the accessibility-tree check still names the group from a hidden legend)
    ('<legend>Visualizer</legend>', '<legend hidden>Visualizer</legend>'), must_pass=['W3 the checked state is exposed to assistive technology'])
mut('A3-radio-not-focusable', 'one radio is removed from the tab order and focus (tabindex -1)', 3, 'W3 the radios are really focusable controls',
    ('<input type="radio" name="viz" value="off">', '<input type="radio" name="viz" value="off" tabindex="-1">'), must_pass=['W3 the checked state is exposed to assistive technology'])
mut('A4-shortcuts-leak', 'global shortcuts also fire while a radio has focus', 3, ['W3 those arrow presses did not trigger the global shortcuts', 'W3 letter shortcuts typed while a radio has focus'],
    ("typing = tg.matches && tg.matches('input,textarea,select');", "typing = tg.matches && tg.matches('textarea,select');"), must_pass=['W3 the checked state is exposed to assistive technology', 'W3 each choice has visible text'])   # WIP4: the must_pass "arrow keys move and select inside the group" was REMOVED: this very mutation makes ArrowUp/ArrowDown call preventDefault and so legitimately breaks that check (run1 classified SURVIVED-OTHER). The two replacements are independent of keyboard handling and run before any key is pressed. The patch and both must_fail needles are unchanged.
mut('A5-no-focus-ring', 'the focus ring of the choices is removed', 3, 'W3 keyboard focus shows a visible ring',
    css_pairs=[(".vopt input:focus-visible+span {\n  outline: 2px solid var(--accent-text);\n  outline-offset: 2px\n}", ".vopt input:focus-visible+span {\n  outline: none;\n  outline-offset: 0\n}")], must_pass=['W3 each choice has visible text'])
mut('A6-tiny-targets', 'the choices have no padding (touch target far below 24 px)', 3, 'W3 each choice has visible text and a touch/pointer target',
    css_pairs=[(".vopt span {\n  display: block;\n  padding: 5px 11px;", ".vopt span {\n  display: block;\n  padding: 0;")], must_pass=['W3 the checked state is exposed to assistive technology'])
mut('A7-checked-by-color-only', 'the checked choice is no longer inverted (looks like the others)', 3, 'W3 the checked choice is not shown by color alone',
    css_pairs=[(".vopt input:checked+span {\n  background: var(--fg);\n  color: var(--bg);\n  border-color: transparent", ".vopt input:checked+span {\n  background: var(--raise);\n  color: var(--fg);\n  border-color: var(--line)")], must_pass=['W3 the checked state is exposed to assistive technology'])
mut('A8-low-contrast-labels', 'the label text has too little contrast', 3, 'W3 label text contrast',
    css_pairs=[("  background: var(--raise);\n  font-size: 12px;", "  background: var(--raise);\n  color: #a9afb8;\n  font-size: 12px;")], must_pass=['W3 each choice has visible text'])
mut('A9-reduced-motion-default', 'reduced motion silently changes the default mode to Off', 3, 'W3 reduced motion requested: the selector has no meaningful transition',
    ("VZ.mode = VZ.DEFAULT; VZ.state = 'default'; VZ.problem = ''; VZ.saved = true; VZ.msg = '';", "VZ.mode = (window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches) ? 'off' : VZ.DEFAULT; VZ.state = 'default'; VZ.problem = ''; VZ.saved = true; VZ.msg = '';"),
    must_pass=['W3 the arrow keys move and select inside the group'])

# ============================================================ W4: persistence, invalid values, storage failure
mut('P1-saved-without-readback', 'the write is reported as saved without reading it back', 4, ['W4 writes are silently dropped', 'W4 reads back a different value'],
    ("else { localStorage.setItem(VZ.KEY, VZ.mode); VZ.saved = localStorage.getItem(VZ.KEY) === VZ.mode; }", "else { localStorage.setItem(VZ.KEY, VZ.mode); VZ.saved = true; }"),
    must_pass=['W4 storage entirely denied', 'W4 choosing each of the five modes'])
mut('P2-default-stored', 'choosing LED bars stores "leds" instead of removing the key', 4, ['W4 choosing each of the five modes through the UI (LED bars last', 'W4 after choosing LED bars again, a reload shows LED bars and no stored key'],
    ("if (VZ.mode === VZ.DEFAULT) { localStorage.removeItem(VZ.KEY); VZ.saved = localStorage.getItem(VZ.KEY) === null; }\n        else {", "if (false) { }\n        else {"),
    must_pass=['W4 a saved mode survives a reload'])
mut('P3-reader-lenient-case', 'the reader accepts other-case and padded values', 4, 'W4 each of 17 invalid or stale stored values',
    ("const vzParse = t => (typeof t === 'string' && VZ.MODES.includes(t)) ? t : null;", "const vzParse = t => (typeof t === 'string' && VZ.MODES.includes(t.trim().toLowerCase())) ? t.trim().toLowerCase() : null;"),
    must_pass=['W4 a stored "leds" is valid'])
mut('P4-load-rewrites-invalid', 'an invalid stored value is removed at load (rewritten before the person chose)', 4, 'W4 each of 17 invalid or stale stored values',
    ("if (m === null) { VZ.state = 'ignored';", "if (m === null) { try { localStorage.removeItem(VZ.KEY); } catch (e) { } VZ.state = 'ignored';"), must_pass=['W4 a stored "leds" is valid'])
mut('P5-invalid-silent', 'an invalid stored value is ignored without telling the person', 4, 'W4 each of 17 invalid or stale stored values',
    ("VZ.msg = `The saved visualizer setting could not be read, so ${VZ_LABEL[VZ.DEFAULT]} is used. Choosing a mode replaces it.`; return; }", "VZ.msg = ''; return; }"), must_pass=['W4 a stored "leds" is valid'])
mut('P6-no-visit-only-message', 'a failed write is not reported (no "For this visit only" message)', 4, ['W4 storage entirely denied', 'W4 writes throw a quota error'],
    ("'For this visit only: this browser would not keep the setting.'", "`${VZ_LABEL[mode]} visualizer. Saved in this browser.`"), must_pass=['W4 choosing each of the five modes'])
mut('P7-failed-write-reverts', 'when the write fails the chosen mode is not applied for this visit', 4, 'W4 storage entirely denied',
    ("      VZ.mode = mode; VZ.state = mode === VZ.DEFAULT ? 'default' : 'custom'; VZ.problem = '';\n      const saved = vzPersist();", "      const prev0 = VZ.mode; VZ.mode = mode; VZ.state = mode === VZ.DEFAULT ? 'default' : 'custom'; VZ.problem = '';\n      const saved = vzPersist(); if (!saved) VZ.mode = prev0;"),
    must_pass=['W4 choosing each of the five modes'])
mut('P8-choice-writes-theme', 'choosing a mode also writes the theme key', 4, 'W4 choosing modes never writes or removes ps-colors or ps-theme',
    ("    function vzPersist() {\n      try {", "    function vzPersist() {\n      try { localStorage.setItem('ps-theme', document.documentElement.dataset.theme || 'light'); } catch (e) { }\n      try {"), must_pass=['W4 resetting all colors and switching the theme leave ps-viz'])
mut('P9-theme-switch-clears-viz', 'switching the theme removes the saved visualizer', 4, 'W4 resetting all colors and switching the theme leave ps-viz',
    ("$('#themeBtn').onclick = () => { const n = isDark() ? 'light' : 'dark';", "$('#themeBtn').onclick = () => { try { localStorage.removeItem('ps-viz'); } catch (e) { } const n = isDark() ? 'light' : 'dark';"), must_pass=['W4 choosing modes never writes or removes ps-colors or ps-theme'])
mut('P10-blocked-read-throws', 'a blocked storage read crashes the page start', 4, 'W4 reads are blocked but writes work',
    ("let t = null; try { t = localStorage.getItem(VZ.KEY); } catch (e) { t = null; }", "let t = null; t = localStorage.getItem(VZ.KEY);"), must_pass=['W4 choosing each of the five modes'])
mut('P11-choice-not-applied-until-reload', 'the radios and canvas are only updated on the next load', 4, 'W4 choosing each of the five modes through the UI (LED bars last',
    ("      vzSync(); vzSyncState(); paintMeter(); startMeter();\n      return { ok: true, saved, mode };", "      vzSyncState(); startMeter();\n      return { ok: true, saved, mode };"), must_pass=['W4 a saved mode survives a reload'])

# ============================================================ W5: idle, paused, streamed, no Web Audio
mut('Q1-loop-never-stops', 'the loop keeps running forever (also over silence, streamed audio and pause)', 5, ['W5 streamed audio: the loop is not kept running', 'W5 nothing playing: no animation loop'],
    ("if (document.body.classList.contains('np-open') && (live || active)) M.raf = requestAnimationFrame(meterFrame);", "if (document.body.classList.contains('np-open')) M.raf = requestAnimationFrame(meterFrame);"), must_pass=['W5 streamed audio keeps playing'])
mut('Q2-stream-text-wrong', 'the streamed-audio state line is wrong', 5, 'W5 streamed audio: in every mode',
    ("return 'Streamed audio can’t be analysed here, so the visualizer stays still.';", "return 'Reacting to the music.';"), must_pass=['W5 streamed audio keeps playing'])
mut('Q3-no-audio-text-wrong', 'with no Web Audio the state line still claims it is reacting', 5, 'W5 no Web Audio: no audio graph exists',
    ("      if (!G) return 'This browser can’t analyse audio, so the visualizer stays still.';\n", "\n"), must_pass=['W5 prerequisite: with Web Audio unavailable'])
mut('Q4-pause-keeps-wave', 'a paused Waveform never settles to the middle', 5, 'W5 pausing a local song settles Waveform',
    ("else M.wv[i] *= .85;", "else M.wv[i] *= 1;"), must_pass=['W5 Waveform while playing swings away from the middle'])
mut('Q5-idle-text-wrong', 'the idle state line is wrong', 5, 'W5 nothing playing: each mode shows its idle picture',
    ("if (!S.cur) return 'Nothing playing.';", "if (!S.cur) return 'Idle.';"), must_pass=['W5 nothing playing: no animation loop'])
mut('Q6-spec-records-while-paused', 'the Spectrogram keeps recording columns while paused', 5, 'W5 pausing Spectrogram freezes it',
    ("(live || active)) M.raf = requestAnimationFrame(meterFrame);", "(live || active || VZ.mode === 'spec')) M.raf = requestAnimationFrame(meterFrame);"),
    ("else if (VZ.mode === 'spec' && (live || lvOn)) {", "else if (VZ.mode === 'spec') {"), must_pass=['W5 pausing a local song settles Waveform'])   # WIP3: a paused Spectrogram keeps its loop alive AND keeps pushing columns (before, the second patch alone was equivalent because the loop stopped anyway)
mut('Q7-stream-reads-analyser', 'a streamed song is analysed through the local graph', 5, 'W5 a STREAMED song played AFTER a local song has built the audio graph is still not analysed',   # WIP3: the needle is the new check in which the graph already exists (in the old fresh-page case G is null, so this patch could not change anything)
    ("live = !!G && A === aL && playing,", "live = !!G && playing,"), must_pass=['W5 streamed audio keeps playing'])
mut('Q8-paused-text-wrong', 'the paused state line is wrong', 5, 'W5 pausing a local song settles Waveform',
    ("if (!playing) return 'Paused.';", "if (!playing) return 'Reacting to the music.';"), must_pass=['W5 Waveform while playing swings away from the middle'])

# ============================================================ W6: lifecycle, one loop, playback invariance
mut('Y1-loop-guard-removed', 'the loop starter no longer checks for a pending frame (several loops)', 6, 'W6 through 2 full cycles of all five modes',
    ("function startMeter() { vzSyncState(); if (!M.raf && VZ.mode !== 'off'", "function startMeter() { vzSyncState(); if (VZ.mode !== 'off'"), must_pass=['W6 the song was never interrupted'])
mut('Y2-doubled-frame-request', 'each frame requests two next frames (the loop doubles)', 6, 'W6 through 2 full cycles of all five modes',
    ("(live || active)) M.raf = requestAnimationFrame(meterFrame);", "(live || active)) { requestAnimationFrame(meterFrame); M.raf = requestAnimationFrame(meterFrame); }"), must_pass=['W6 the song was never interrupted'])
mut('Y3-mode-change-seeks', 'choosing a mode restarts the song', 6, 'W6 the song was never interrupted',   # WIP3: the "playback state is unchanged" needle was dropped: that check compares paused/rate/source/EQ/queue/index etc. and deliberately not currentTime, which the "never interrupted" check owns
    ("      vzSync(); vzSyncState(); paintMeter(); startMeter();\n      return { ok: true, saved, mode };", "      try { A.currentTime = 0; } catch (e) { }\n      vzSync(); vzSyncState(); paintMeter(); startMeter();\n      return { ok: true, saved, mode };"), must_pass=['W6 no second graph or connection was ever made'])
mut('Y4-mode-change-resets-speed', 'choosing a mode resets the playback speed', 6, 'W6 playback state is unchanged',
    ("      vzSync(); vzSyncState(); paintMeter(); startMeter();\n      return { ok: true, saved, mode };", "      try { setRate(1); } catch (e) { }\n      vzSync(); vzSyncState(); paintMeter(); startMeter();\n      return { ok: true, saved, mode };"), must_pass=['W6 no second graph or connection was ever made'])
mut('Y5-mode-change-builds-node', 'choosing a mode builds an extra audio node', 6, 'W6 no second graph or connection was ever made',
    ("      vzSync(); vzSyncState(); paintMeter(); startMeter();\n      return { ok: true, saved, mode };", "      try { if (G) G.ctx.createAnalyser(); } catch (e) { }\n      vzSync(); vzSyncState(); paintMeter(); startMeter();\n      return { ok: true, saved, mode };"), must_pass=['W6 the song was never interrupted'])
mut('Y6-loop-never-reschedules-live', 'the loop draws one frame and never schedules the next (a dead loop)', 6, ['W6 every scheduled meterFrame ran', 'W6 while the song really plays, every non-Off mode dwell'],
    ("(live || active)) M.raf = requestAnimationFrame(meterFrame);", "false) M.raf = requestAnimationFrame(meterFrame);"), must_pass=['W6 the song was never interrupted'])
mut('Y7-off-not-restartable', 'back from Off the loop never restarts', 6, 'W6 back to LED bars while still playing',
    ("      vzSync(); vzSyncState(); paintMeter(); startMeter();\n      return { ok: true, saved, mode };", "      vzSync(); vzSyncState(); paintMeter(); if (mode !== 'leds') startMeter();\n      return { ok: true, saved, mode };"), must_pass=['W6 Off while playing'])
mut('Y8-off-keeps-analysing', 'Off keeps reading the analyser while the song plays', 6, 'W6 Off while playing',
    ("if (VZ.mode === 'off') { paintMeter(); vzSyncState(); return; }", "if (VZ.mode === 'off') { if (G) G.an.getByteTimeDomainData(new Uint8Array(G.an.fftSize)); paintMeter(); vzSyncState(); return; }"), must_pass=['W6 the song was never interrupted'])
mut('Y9-mode-change-counts-play', 'choosing a mode counts as a play', 6, 'W6 play-count statistics are untouched by the visualizer',
    ("      vzSync(); vzSyncState(); paintMeter(); startMeter();\n      return { ok: true, saved, mode };", "      try { const t = T(S.cur); if (t) t.plays = (t.plays || 0) + 1; } catch (e) { }\n      vzSync(); vzSyncState(); paintMeter(); startMeter();\n      return { ok: true, saved, mode };"), must_pass=['W6 no second graph or connection was ever made'])

# ============================================================ W7: backup boundary, restore, hostile archives, credentials
mut('B1-viz-in-backup-allowlist', 'the backup allow-list also exports ps-viz', 7, ['W7 the backup boundary is unchanged', 'W7 a backup made while Waveform is chosen'],
    ("lsAllow: ['ps-theme']", "lsAllow: ['ps-theme', 'ps-viz']"), must_pass=['W7 the export dialog text does not mention the visualizer'])
mut('B2-restore-accepts-unknown-ls-key', 'a restore no longer refuses a backup whose browser-storage section carries a key outside the allow-list (so a hostile ps-viz entry is read)', 7, ['W7 hostile bad-psviz-with-theme', 'W7 hostile bad-psviz-only'],
    ("if (!BACKUP.lsAllow.includes(k)) throw dbad('localstorage', 'The file carries a browser-storage key Plainsong doesn’t restore, so it won’t be read.', [k]);", "void 0;"),
    must_pass=['W7 control ok-theme-only-regenerated', 'W7 the independent generator wrote'])
mut('B3-restore-removes-viz', 'a restore removes the browser-local visualizer choice', 7, 'W7 restoring that backup completes',   # WIP3: the "radios and canvas still show Mirror" needle was dropped: removing the STORED key does not change the in-memory radios, so only the restore check (which reads ps-viz back) can see this fault
    ("      store.set('ps-theme', v);\n      const kept", "      store.set('ps-theme', v); try { localStorage.removeItem('ps-viz'); } catch (e) { }\n      const kept"), must_pass=['W7 the backup boundary is unchanged'])
mut('B4-restore-loads-viz', 'a restore re-applies the default visualizer on screen (the id is kept; the stored choice is untouched)', 7, 'W7 after the restore the radios and the canvas still show Mirror',
    ("      store.set('ps-theme', v);\n      const kept", "      store.set('ps-theme', v); VZ.mode = VZ.DEFAULT; VZ.state = 'default'; vzSync(); paintMeter();\n      const kept"), must_pass=['W7 the backup boundary is unchanged', 'W7 restoring that backup completes'])   # WIP3: replaces the old B4 (a bare localStorage.getItem, which no check could observe): the restore now really changes the visible choice in memory, which is what the radios/canvas check exists to catch
mut('B5-export-includes-credentials', 'the export no longer skips secret: keys', 7, 'W7 credentials stay out of the backup',
    ("(x.key.startsWith(BACKUP.secretPrefix) ? kvExcluded : kvOut).push(x);", "kvOut.push(x);"), must_pass=['W7 the backup boundary is unchanged'])
mut('B6-restore-wipes-credentials', 'a restore removes this browser\'s own saved credentials', 7, 'W7 after the restore this browser',
    ("if (c) { if (!keep.has(c.key) && !isSecretKey(c.key)) c.delete(); c.continue(); return; }", "if (c) { if (!keep.has(c.key)) c.delete(); c.continue(); return; }"), must_pass=['W7 restoring that backup completes'])
mut('B7-export-text-mentions-viz', 'the export dialog text mentions the visualizer', 7, 'W7 the export dialog text does not mention the visualizer',
    ("Keep a copy somewhere outside this browser.", "Your visualizer choice is included. Keep a copy somewhere outside this browser."), must_pass=['W7 the backup boundary is unchanged'])

for b in BAD: print('ANCHOR MISMATCH', b)
if BAD: sys.exit(1)
json.dump(M, open(os.path.join(out, 'mutants.json'), 'w'), indent=1)
print(len(M), 'mutants written')
