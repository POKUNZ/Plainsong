# Plainsong redesign progress

**Repository:** [POKUNZ/Plainsong](https://github.com/POKUNZ/Plainsong)  
**Working branch:** `redesign/milestone-0-audit`  
**Direction:** local-first music library and player; modern, minimal, album-focused interface inspired by Monochrome.  
**Rule:** do not modify the application implementation until the legacy baseline and compatibility constraints are understood.

## Milestones

| Milestone | Scope | Status |
| --- | --- | --- |
| M0 | Source audit, baseline verification, project documentation and README | In progress |
| M1 | Visual identity and reusable design system | In progress |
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
- [x] Inspect the upstream P7 promotion receipt and external SHA-256 record.
- [x] Confirm the upstream and fork `main/` directory tree hashes match.
- [ ] Obtain the external P7 ZIP if available and independently verify its identity.
- [ ] Run a fork-specific fresh-extract regression matrix in a suitable local environment.
- [ ] Reconcile the contradictory Phase 8 claim and licensing/redistribution status.

## M1 checklist

- [x] Create an isolated M1 branch from the reconciled M0 documentation branch.
- [x] Write `DESIGN_SYSTEM.md` with visual principles, token contract, and implementation guardrails.
- [x] Inspect existing theme variables, custom-color JavaScript consumers, fonts, and responsive breakpoints.
- [ ] Implement the neutral visual token layer in `main/style.css` while preserving existing semantic property names.
- [ ] Apply the new tokens to shared UI primitives.
- [ ] Verify custom accent/LED colors, theme switching, focus states, and responsive layouts.

## Current blockers

1. Upstream reports P7 promoted and records a completed fresh-extract matrix (4,008/4,011, with exactly three historical failures). The receipt supersedes the pre-promotion wording in the archived ledger. The actual 29,166,161-byte ZIP is not present in the inspected Git tree or Releases list, so this fork has not independently verified the archive.
2. This connected GitHub workflow does not provide a local shell/test runner with Node, Playwright, Chromium and the required test utilities. No fork-side test result is claimed.
3. Upstream root `progress.md` says Phase 8 is complete, but the P7 receipt says Phase 8 was not done and current source search found no Document Picture-in-Picture implementation.
4. No LICENSE file was found in the inspected upstream or fork root. Redistribution and release permission must be clarified before packaging a public release.

## Next action

Continue with source-based M1 planning and design-system preparation on an isolated redesign branch, using the tracked `main/` source (whose tree hash matches upstream). Keep the frozen upstream checkpoint evidence separate; do not claim an independent matrix pass. Preserve the three historical failures exactly and do not weaken the tests.

## Working decisions

- Keep local files as the primary music source. No SoundCloud/TIDAL/Qobuz streaming backend is planned.
- Treat Monochrome as a visual/interaction reference, not a code or backend dependency.
- Keep MusicBrainz and Cover Art Archive integration as future work until implemented and tested.
- Preserve the existing IndexedDB schema, backup format, per-track write queue, playlist write helpers, epoch guards and local-only audio processing unless a separately tested change is approved.
- Keep original upstream attribution and identify this repository as an independent fork.
