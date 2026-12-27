# Plainsong redesign progress

**Repository:** [POKUNZ/Plainsong](https://github.com/POKUNZ/Plainsong)  
**Working branch:** `redesign/milestone-4-metadata-intelligence`  
**Direction:** local-first music library and player; modern, minimal, album-focused interface inspired by Monochrome.  
**Rule:** do not modify the application implementation until the legacy baseline and compatibility constraints are understood.

## Milestones

| Milestone | Scope | Status |
| --- | --- | --- |
| M0 | Source audit, baseline verification, project documentation and README | Documentation baseline recorded; independent upstream checkpoint verification remains open |
| M1 | Visual identity and reusable design system | Browser QA passed; BUG-01 to BUG-04 remain open |
| M2 | Main interface and navigation redesign | Browser QA passed for tested Chromium scenarios |
| M3 | Local library experience | Browser QA passed for tested Chromium scenarios; some import/backup paths remain untested |
| M4 | Metadata intelligence (embedded tags, MusicBrainz / Cover Art Archive) | Embedded reader passed preliminary smoke and real-file QA; BUG-05 import validation and external matching remain open |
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
- [x] Verify custom accent/LED colors, theme switching, focus states, reduced motion, and color settings in Chromium.
- [x] Review responsive layouts and record remaining defects BUG-01 to BUG-04.
- [ ] Fix responsive defects and rerun the relevant browser checks.

## M2 checklist

- [x] Reorganize the sidebar into a clearer discovery/navigation group and playlist section.
- [x] Simplify navigation labels and improve selected/hover states.
- [x] Group header tools and visually separate utility actions from search.
- [x] Refresh main content spacing, page hierarchy, cards, player, and now-playing surfaces.
- [x] Preserve existing route names, delegated action attributes, and player/queue markup.
- [x] Verify navigation, search, Explore, playback, queue, sound controls, dialogs, and legacy keyboard shortcuts in Chromium.
- [x] Exercise desktop, tablet, and phone widths; record responsive defects for follow-up.
- [ ] Rerun regression checks after QA fixes.

## M3 checklist

- [x] Inspect existing local library views, grouping keys, track list renderer, and delegated event handlers before changing the UI.
- [x] Add live filtering for album and artist collections.
- [x] Add sorting by name, collection size, and most recently added content.
- [x] Add accessible result counts and explicit no-match states.
- [x] Keep existing album/artist route actions and local track records unchanged.
- [x] Add responsive styling for the new collection controls.
- [x] Verify import, persistence, album/artist grouping, filtering, sorting, ratings, likes, history, playlists, and smart playlists in Chromium.
- [ ] Verify WAV import, drag-and-drop, folder import, backup/restore, and other explicitly outstanding paths.
- [ ] Rerun library regression checks after QA fixes.

## M4 checklist

- [x] Audit the existing ID3v2/ID3v1 reader, import fallback order, and IndexedDB track record shape.
- [x] Add a separate read-only metadata reader for FLAC Vorbis Comments, Ogg Vorbis/Opus comments, and common MP4/M4A metadata atoms.
- [x] Keep metadata parsing failure non-fatal so playable audio can still be imported.
- [x] Bound metadata reads so large audio payloads are not routinely loaded into memory for tag inspection.
- [x] Add an offline browser smoke-test page with generated FLAC, Ogg Opus, and MP4/M4A metadata fixtures.
- [x] Run the metadata smoke tests in a browser: 4/4 passed.
- [x] Verify real MP3, FLAC, OGG/Opus, and M4A files, including an 11.3 MB tail-moov M4A.
- [x] Verify malformed parser inputs return an empty metadata object without throwing.
- [ ] Fix import validation so corrupt/non-audio files are rejected or skipped (BUG-05).
- [ ] Review parser edge cases (large artwork, fragmented Ogg packets, MP4 atom placement, malformed tags) beyond the cases already exercised.
- [ ] Design a compliant MusicBrainz request path with a meaningful User-Agent and rate limiting.
- [ ] Implement MusicBrainz recording/release matching and Cover Art Archive lookup with reviewable candidates.
- [ ] Add local metadata lookup caching without changing the IndexedDB schema until backup/restore compatibility is verified.
- [ ] Verify embedded lyrics are displayed in the Now Playing Lyrics panel.

## Browser QA checkpoint — 27 December 2026

- Method: real Chromium browser testing via ego-browser against the local HTTP server.
- Branch: `redesign/milestone-4-metadata-intelligence` at `76570a1` during QA.
- Execution: 14 test sequences; 12 PASS and 2 partial/failing.
- M1/M2/M3: passed the tested scenarios, with responsive defects BUG-01 through BUG-04 recorded.
- M4 preliminary: metadata reader passed 4/4 smoke tests and checks against seven real audio files; corrupt-file import defect BUG-05 remains.
- No source changes, commits, pushes, or branch switches occurred during the QA run. The pre-existing working-tree status was unchanged.
- JSON logs, screenshots, scripts, and fixtures were kept outside the repository in the QA temporary directory. See the README QA section for the concise findings and outstanding test scope.

### Open bugs

| ID | Severity | Summary | Main area |
| --- | --- | --- | --- |
| BUG-01 | High | Closed Now Playing panel still reserves a 356 px desktop grid column and squeezes the song list around 1101–1280 px | `main/style.css` |
| BUG-02 | Medium | Song-table header rating/time columns misalign with track rows at 601–760 px | `main/style.css` |
| BUG-03 | Medium–Low | Mobile Now Playing panel overlaps the bottom player bar by 24 px | `main/style.css` |
| BUG-04 | Low | Mobile header search shrinks to approximately 48–83 px | `main/style.css` |
| BUG-05 | Medium–Low | Import flow accepts corrupt/non-audio files even though metadata parsing safely returns an empty object | `main/index.html` import flow |

### Outstanding test coverage

WAV import, drag-and-drop, folder import, end-to-end backup/restore, saving Edit info/Edit cover, embedded lyrics display in the Now Playing panel, offline/network failures, forced-colors, 200% zoom, other browsers, physical mobile touch behaviour, full screen-reader coverage, and libraries above 500 tracks remain NOT TESTED.

## Current blockers

1. Upstream reports P7 promoted and records a completed fresh-extract matrix (4,008/4,011, with exactly three historical failures). The receipt supersedes the pre-promotion wording in the archived ledger. The actual 29,166,161-byte ZIP is not present in the inspected Git tree or Releases list, so this fork has not independently verified the archive.
2. This connected GitHub workflow does not provide a local shell/test runner with Node, Playwright, Chromium and the required test utilities. Browser QA was therefore performed separately through OpenCode/ego-browser; the detailed QA artefacts remain outside the repository.
3. Upstream root `progress.md` says Phase 8 is complete, but the P7 receipt says Phase 8 was not done and current source search found no Document Picture-in-Picture implementation.
4. No LICENSE file was found in the inspected upstream or fork root. Redistribution and release permission must be clarified before packaging a public release.
5. Five browser QA bugs remain open; fix and regression-test them before treating this milestone line as stable.

## Next action

Create a dedicated QA-fix branch from this documented QA checkpoint. Fix BUG-01 through BUG-05 without changing the existing IndexedDB schema or original audio files. After each focused change, rerun ego-browser checks for the affected viewport or import path, then perform M1–M3 regression testing. Do not begin M5 until the current QA defects have been addressed and the outstanding verification scope has been reviewed.

## Working decisions

- Keep local files as the primary music source. No SoundCloud/TIDAL/Qobuz streaming backend is planned.
- Treat Monochrome as a visual/interaction reference, not a code or backend dependency.
- Keep MusicBrainz and Cover Art Archive integration as future work until implemented and tested.
- Preserve the existing IndexedDB schema, backup format, per-track write queue, playlist write helpers, epoch guards and local-only audio processing unless a separately tested change is approved.
- Keep original upstream attribution and identify this repository as an independent fork.
