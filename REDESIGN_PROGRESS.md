# Plainsong redesign progress

**Repository:** [POKUNZ/Plainsong](https://github.com/POKUNZ/Plainsong)  
**Working branch:** `redesign/milestone-4-metadata-intelligence`  
**Direction:** local-first music library and player; modern, minimal, album-focused interface inspired by Monochrome.  
**Rule:** do not modify the application implementation until the legacy baseline and compatibility constraints are understood.

## Milestones

| Milestone | Scope | Status |
| --- | --- | --- |
| M0 | Source audit, baseline verification, project documentation and README | In progress |
| M1 | Visual identity and reusable design system | Implemented; visual verification pending |
| M2 | Main interface and navigation redesign | Implemented; interaction verification pending |
| M3 | Local library experience | Implemented; browser verification pending |
| M4 | Metadata intelligence (embedded tags, MusicBrainz / Cover Art Archive) | In progress; embedded reader foundation implemented, verification and external matching pending |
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
- [x] Implement the neutral visual token layer in `main/style.css` while preserving existing semantic property names.
- [x] Apply the new tokens to shared UI primitives.
- [ ] Verify custom accent/LED colors, theme switching, focus states, and responsive layouts in a browser.

## M2 checklist

- [x] Reorganize the sidebar into a clearer discovery/navigation group and playlist section.
- [x] Simplify navigation labels and improve selected/hover states.
- [x] Group header tools and visually separate utility actions from search.
- [x] Refresh main content spacing, page hierarchy, cards, player, and now-playing surfaces.
- [x] Preserve existing route names, delegated action attributes, and player/queue markup.
- [ ] Verify navigation, search, playlist actions, theme switching, and responsive breakpoints in a browser.
- [ ] Review screenshots at desktop, tablet, and phone widths and refine any overflow.

## M3 checklist\n\n- [x] Inspect existing local library views, grouping keys, track list renderer, and delegated event handlers before changing the UI.\n- [x] Add live filtering for album and artist collections.\n- [x] Add sorting by name, collection size, and most recently added content.\n- [x] Add accessible result counts and explicit no-match states.\n- [x] Keep existing album/artist route actions and local track records unchanged.\n- [x] Add responsive styling for the new collection controls.\n- [ ] Verify album and artist filtering/sorting with real library data in a browser.\n- [ ] Review desktop, tablet, and phone layouts; verify empty and one-item collections.\n\n## M4 checklist

- [x] Audit the existing ID3v2/ID3v1 reader, import fallback order, and IndexedDB track record shape.
- [x] Add a separate read-only metadata reader for FLAC Vorbis Comments, Ogg Vorbis/Opus comments, and common MP4/M4A metadata atoms.
- [x] Keep metadata parsing failure non-fatal so playable audio can still be imported.
- [x] Bound metadata reads so large audio payloads are not routinely loaded into memory for tag inspection.
- [x] Add an offline browser smoke-test page with generated FLAC, Ogg Opus, and MP4/M4A metadata fixtures.
- [ ] Run the metadata smoke tests in a browser and verify real MP3, FLAC, OGG/Opus, and M4A files.
- [ ] Review parser edge cases (large artwork, fragmented Ogg packets, MP4 atom placement, malformed tags).
- [ ] Design a compliant MusicBrainz request path with a meaningful User-Agent and rate limiting.
- [ ] Implement MusicBrainz recording/release matching and Cover Art Archive lookup with reviewable candidates.
- [ ] Add local metadata lookup caching without changing the IndexedDB schema until backup/restore compatibility is verified.

## Current blockers

1. Upstream reports P7 promoted and records a completed fresh-extract matrix (4,008/4,011, with exactly three historical failures). The receipt supersedes the pre-promotion wording in the archived ledger. The actual 29,166,161-byte ZIP is not present in the inspected Git tree or Releases list, so this fork has not independently verified the archive.
2. This connected GitHub workflow does not provide a local shell/test runner with Node, Playwright, Chromium and the required test utilities. No fork-side test result is claimed.
3. Upstream root `progress.md` says Phase 8 is complete, but the P7 receipt says Phase 8 was not done and current source search found no Document Picture-in-Picture implementation.
4. No LICENSE file was found in the inspected upstream or fork root. Redistribution and release permission must be clarified before packaging a public release.

## Next action

M1–M3 implementation is present in this branch lineage, but browser verification remains pending. M4 has started with a separate metadata-reader module and offline smoke-test fixtures; no MusicBrainz or Cover Art Archive matching is implemented yet. Keep the frozen upstream checkpoint evidence separate and do not claim an independent matrix pass.

## Working decisions

- Keep local files as the primary music source. No SoundCloud/TIDAL/Qobuz streaming backend is planned.
- Treat Monochrome as a visual/interaction reference, not a code or backend dependency.
- Keep MusicBrainz and Cover Art Archive integration as future work until implemented and tested.
- Preserve the existing IndexedDB schema, backup format, per-track write queue, playlist write helpers, epoch guards and local-only audio processing unless a separately tested change is approved.
- Keep original upstream attribution and identify this repository as an independent fork.
