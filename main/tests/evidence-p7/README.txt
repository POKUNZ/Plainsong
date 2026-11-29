tests/evidence-p7: index of the Phase 7 evidence for the RELEASE CANDIDATE C1 (NOT promoted; NOT released; the fresh-extract fourteen-suite matrix on the exact candidate is PENDING)
===========================================================================================================================================================================

1. Scope and honesty
- This directory holds only SMALL text/JSON records and exact COPIES of small files from the already recovered Phase 7 proof archives. The large raw proof is NOT duplicated here; it stays in the separate archives listed (name, bytes, SHA-256) in OMITTED-raw-proof-archives-SHA256.tsv. Unlike Phase 6, no companion binary evidence ZIP accompanies this candidate, because no binary file was omitted from it.
- Nothing here is a Phase 7 matrix result. Phase 6 numbers are quoted only where labelled as Phase 6.
- Hash lists in OTHER tests/evidence-*/ directories (for example evidence-p6/full-p6/FROZEN-INPUT-IDENTITIES.sha256, evidence-p3a/candidate-regressions/executables-and-app.sha256, the OMITTED-*-SHA256 lists) are HISTORICAL records of the bytes tested at that earlier time. They are not claims about the current files. The current file hashes are only in the root SHA256SUMS.txt (self-excluding: every file except itself, "hash  ./path").
- PRE-CANDIDATE-TREE-1970.sha256 is the hash map (1,970 files) of the audited WIP5 tree BEFORE the candidate documentation edits; the candidate adds/changes only: BACKUP_FORMAT.md, PLAINSONG_LEDGER.md, progress.md, tests/README.md, SHA256SUMS.txt, the new p7-changes.diff and this directory (the exact list with before/after hashes is in the external packaging verification file, not in this zip).

2. The nine frozen inputs the Phase 7 gates tested (FROZEN-INPUT-IDENTITIES.sha256; equal to the current files at packaging time, checked by the packaging step)
   index.html, style.css, tests/phase7.test.js (harness 23ac2ae1...50ae), tests/mutants_7.py (generator 9367e67b...334d), tests/make_viz_archives.py, tests/mutant_verdict_7.py, tests/test_mutant_verdict_7.py, tests/run_mutants_7.sh, tests/run_matrix.sh. The generated catalog is catalog/mutants.json (ccc19c0a...cc3a) with the 163-file hash map catalog/catalog-163-files.sha256 (mutants.json + 81 variant directories of two files each); the variants themselves are not copied (the unified run's own catalog compared equal to them, see unified81/runner-catalog-vs-frozen.txt).

3. Gates, all on the frozen WIP5 bytes above (each folder holds the verbatim small records; the raw archives are external)
- full-p7/: ONE full unmutated phase7.test.js run, UTC 2026-11-15T23:15:29Z to 23:19:15Z, exit 0, validity VALID-PASS-162 (complete, scenarios 0..7 selected and finished, none aborted, 162 unique names, 0 failed) in full-p7/p7full.json and full-p7/validity.txt.
- unified81/: ONE strict run_mutants_7.sh over ALL 81 mutants (MUT_ONLY and ONLY unset), UTC 2026-11-15T23:19:15Z to 2026-11-16T00:04:57Z, wrapper exit 0: runner self-controls 109/109, 8 valid scenario controls, 81 mutants, 81 DETECTED, 0 survived, 0 ERROR (unified81/ev/mutants-summary.txt, unified81/ev/runner-controls.log, unified81/ev-analysis.txt). xtrace epoch timestamps on 2163 of 2164 lines (unified81/xtrace-timestamps.txt; the full trace is in the external partU).
- focused-y7/: the earlier focused proof (ONE run, MUT_ONLY=Y7-off-not-restartable, exit 0): Y7 DETECTED by the repaired oracle (focused-y7/analysis.txt: control 11 frames/11 frequency reads/0 time-domain reads, mutant 0/0/0). A focused proof, not pooled with anything else.
- Everything before that (the first all-81 run 63/81, the WIP3 focused run with A4 surviving, the WIP4 run 80/81 with Y7 surviving) FAILED, is history and is never pooled with the passing gates; see ../../progress.md and the archive list.
- external-sha-records/: copies of the external SHA/bytes text files that accompanied each archive.

4. Baseline and legacy results
- BASELINE-19-FILES-SHA256.txt: the 19 baseline paths (tests/original 13, tests/fixtures 3, tests/fixtures-wav 3; 12 unique hashes) must stay byte-identical; they equal the promoted P6 zip bytes.
- EXPECTED-LEGACY-FAILURES-from-p6-final-extract.txt: the three ORIGINAL suites that fail by design, with their exact failing check names, exit codes (p2b-original 1, p1-original 0, p2a-original 1) and result hashes quoted from the REAL Phase 6 raw matrix. They must stay exact FAILs; the planned Phase 7 matrix must show the same three and zero unexpected failures.

5. Planned later gate (NOT done): ONE fresh-extract run of the default fourteen-suite tests/run_matrix.sh on this exact unchanged candidate, after the candidate ZIP has been preserved externally; no repack or edit afterwards; result in a separate external file.

6. Limits and rules
- Headless Chromium via Playwright on one machine only; no real screen reader, touch device, audio device or other browser; synthetic WAV fixtures only; no real accounts. See the ledger "Phase 7 result".
- No secrets, tokens, credentials or kv key values are in this directory (a scan found only check names that mention that no secret or token appears in an export). Unchanged rules: the Last.fm signing secret stays behind a protected boundary, the ListenBrainz token is excluded from backups, anything secret lives under a `secret:` kv key which backups exclude, advanced audio processing is local-only, and crossfade needs a second local deck first.
- tests/__pycache__/mutant_verdict_7.cpython-313.pyc is generated bytecode that is part of the audited tree inventory; it is retained unchanged (explicit decision), is not source and is not tested content.
- P6 stays the promoted release; Phase 8, Git and live account linking were never started.
