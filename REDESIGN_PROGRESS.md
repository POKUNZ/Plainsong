# Plainsong redesign progress

**Repository:** [POKUNZ/Plainsong](https://github.com/POKUNZ/Plainsong)  
**Working branch:** `redesign/milestone-0-audit`  
**Direction:** local-first music library and player; modern, minimal, album-focused interface inspired by Monochrome.  
**Rule:** do not modify the application implementation until the legacy baseline and compatibility constraints are understood.

## Milestones

| Milestone | Scope | Status |
| --- | --- | --- |
| M0 | Source audit, baseline verification, project documentation and README | In progress |
| M1 | Visual identity and reusable design system | Not started |
| M2 | Main interface and navigation redesign | Not started |
| M3 | Local library experience | Not started |
| M4 | Metadata intelligence (MusicBrainz / Cover Art Archive) | Not started |
| M5 | Metadata editor and library management | Not started |
| M6 | Playback experience | Not started |
| M7 | Regression, optimization and release preparation | Not started |

## M0 checklist

- [x] Create isolated redesign branch.
- [x] Add project README with setup, scope, attribution and licensing caveat.
- [x] Map current application stack and source entry points.
- [x] Inspect IndexedDB/localStorage, local audio, discovery, metadata, playlist and visualizer paths.
- [x] Inspect backup format, detailed ledger and test harness documentation.
- [x] Record the Phase 7 / Phase 8 discrepancy; correct the fork's root phase summary.
- [x] Add `AUDIT.md` with architecture findings and compatibility constraints.
- [ ] Obtain the exact preserved `plainsong-checkpoint-p7-c1.zip` and external identity/verification record.
- [ ] Run the fourteen-suite matrix from a fresh extraction of that exact candidate.
- [ ] Reconcile the result and licensing/redistribution status with the project owner.

## Current blockers

1. The detailed project ledger says the Phase 7 candidate's fresh-extract fourteen-suite matrix is pending. The evidence README requires the exact preserved candidate archive; it is not present in the inspected repository evidence directory.
2. The current connected GitHub workflow does not provide a local shell/test runner with Node, Playwright, Chromium and the required test utilities. No test result is claimed.
3. No LICENSE file was found in the inspected upstream or fork root. Redistribution and release permission must be clarified before packaging a public release.

## Next action

Preserve and verify the exact Phase 7 candidate archive and its external identity record. Then run `main/tests/run_matrix.sh` once against a fresh extraction, with evidence stored outside the project tree. Do not edit the frozen candidate before this gate. Keep the three documented original-suite legacy failures exact; do not weaken the tests.

## Working decisions

- Keep local files as the primary music source. No SoundCloud/TIDAL/Qobuz streaming backend is planned.
- Treat Monochrome as a visual/interaction reference, not a code or backend dependency.
- Keep MusicBrainz and Cover Art Archive integration as future work until implemented and tested.
- Preserve the existing IndexedDB schema, backup format, per-track write queue, playlist write helpers, epoch guards and local-only audio processing unless a separately tested change is approved.
- Keep original upstream attribution and identify this repository as an independent fork.
