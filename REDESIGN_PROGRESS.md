# Plainsong redesign progress

**Repository:** [POKUNZ/Plainsong](https://github.com/POKUNZ/Plainsong)  
**Current remediation branch:** `redesign/qa-fixes` (branched from `redesign/milestone-4-metadata-intelligence`)  
**Direction:** local-first music library and player; modern, minimal, album-focused interface inspired by Monochrome.  
**Rule:** do not modify the application implementation until the legacy baseline and compatibility constraints are understood.

## Milestones

| Milestone | Scope | Status |
| --- | --- | --- |
| M0 | Source audit, baseline verification, project documentation and README | Documentation baseline recorded; independent upstream checkpoint verification remains open |
| M1 | Visual identity and reusable design system | Original browser QA passed; BUG-01–04 fixes implemented; targeted retest pending |
| M2 | Main interface and navigation redesign | Original browser QA passed for tested scenarios; post-remediation regression pending |
| M3 | Local library experience | Original browser QA passed for tested scenarios; manual restore smoke check completed; full regression and backup/restore integrity pending |
| M4 | Metadata intelligence (embedded tags, MusicBrainz / Cover Art Archive) | Earlier reader checks passed; expanded fixtures and import guard await browser retest; external matching pending |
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
- [x] Implement first-pass fixes for BUG-01 (desktop grid), BUG-02 (rating column alignment), BUG-03 (mobile panel offset), and BUG-04 (mobile search layout) on `redesign/qa-fixes`.
- [ ] Re-run ego-browser responsive checks at 1101, 1200, 1280, 760, 600, 390, and 360 px. See `QA_RETEST.md` for exact cases.

## M2 checklist

- [x] Reorganize the sidebar into a clearer discovery/navigation group and playlist section.
- [x] Simplify navigation labels and improve selected/hover states.
- [x] Group header tools and visually separate utility actions from search.
- [x] Refresh main content spacing, page hierarchy, cards, player, and now-playing surfaces.
- [x] Preserve existing route names, delegated action attributes, and player/queue markup.
- [x] Verify navigation, search, Explore, playback, queue, sound controls, dialogs, and legacy keyboard shortcuts in Chromium.
- [x] Exercise desktop, tablet, and phone widths; record responsive defects for follow-up.
- [ ] Rerun regression checks after QA fixes; implementation changes are not yet browser-verified.

## M3 checklist

- [x] Inspect existing local library views, grouping keys, track list renderer, and delegated event handlers before changing the UI.
- [x] Add live filtering for album and artist collections.
- [x] Add sorting by name, collection size, and most recently added content.
- [x] Add accessible result counts and explicit no-match states.
- [x] Keep existing album/artist route actions and local track records unchanged.
- [x] Add responsive styling for the new collection controls.
- [x] Verify import, persistence, album/artist grouping, filtering, sorting, ratings, likes, history, playlists, and smart playlists in Chromium.
- [x] Perform a manual backup/restore smoke check: preview showed 13 songs / 13 audio files; restore completed and the 13-song library appeared afterward. See `QA_RETEST.md`.
- [ ] Verify backup/restore integrity (audio bytes, metadata, queue, history, settings, playlists), WAV import, drag-and-drop, folder import, and other explicitly outstanding paths.
- [ ] Rerun library regression checks after QA fixes; implementation changes are not yet browser-verified.

## M4 checklist

- [x] Audit the existing ID3v2/ID3v1 reader, import fallback order, and IndexedDB track record shape.
- [x] Add a separate read-only metadata reader for FLAC Vorbis Comments, Ogg Vorbis/Opus comments, and common MP4/M4A metadata atoms.
- [x] Keep metadata parsing failure non-fatal so playable audio can still be imported.
- [x] Bound metadata reads so large audio payloads are not routinely loaded into memory for tag inspection.
- [x] Add an offline browser smoke-test page with generated FLAC, Ogg Opus, and MP4/M4A metadata fixtures.
- [x] Run the metadata smoke tests in a browser: 4/4 passed.
- [x] Verify real MP3, FLAC, OGG/Opus, and M4A files, including an 11.3 MB tail-moov M4A.
- [x] Verify malformed parser inputs return an empty metadata object without throwing.
- [x] Add a browser decode check before saving imported files; reject zero-byte and unreadable inputs with a skipped-file count (BUG-05 remediation implemented).
- [ ] Verify the import guard against all 11 corrupt fixtures and re-import the seven valid real-file fixtures; see `QA_RETEST.md`.
- [x] Complete a static source audit of the legacy ID3 reader and FLAC/Ogg/MP4 metadata parser; record confirmed TXXX/USLT lyrics gap and additional edge-case coverage needs in `METADATA_AUDIT.md`.
- [x] Add ID3 TXXX/USLT lyrics decoding for `USLT`/`LYRICS` descriptions, with UTF-8 and UTF-16 fixture coverage (browser run pending).
- [x] Add M4A genre (`©gen`), release date (`©day`), composer (`©wrt`), and disc (`disk`) atom extraction; preserve these fields in imported track records.
- [x] Extend the generated M4A fixture with expectations for genre, date, composer, and disc.
- [x] Add declared UTF-16BE decoding for MP4/M4A text atoms and cover it in the generated M4A fixture.
- [x] Add generated Ogg OpusTags continuation coverage across two pages.
- [x] Add a generated FLAC PICTURE extraction/MIME fixture.
- [x] Add a malformed MP4 atom non-throwing fixture.
- [ ] Run all ten generated metadata checks in Chromium; source fixture additions are not browser-verified yet.
- [ ] Re-run the seven valid real-file checks and verify added M4A fields survive import and backup/restore.
- [ ] Verify TXXX lyrics through actual MP3 import and the Now Playing Lyrics panel.
- [ ] Review remaining parser edge cases (Ogg multi-segment lacing/truncation, FLAC artwork limits, MP4 unusual encodings and atom placement).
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

### Bug remediation status

All five fixes have been implemented on `redesign/qa-fixes`, but none should be marked fully resolved until the targeted browser retest passes. BUG-03 and BUG-04 received limited visual spot-checks in user screenshots; exact viewport measurements and full interaction checks are still missing. See [`QA_RETEST.md`](QA_RETEST.md) for the current per-bug status and repeatable test matrix.

| ID | Severity | Summary | Code status | Verification |
| --- | --- | --- | --- | --- |
| BUG-01 | High | Closed Now Playing panel reserves a 356 px desktop grid column | Fix implemented | Pending targeted verification |
| BUG-02 | Medium | Rating/time headers misalign with track rows at 601–760 px | Fix implemented | Pending targeted verification |
| BUG-03 | Medium–Low | Mobile Now Playing panel overlaps the bottom player bar | Fix implemented | Manual visual spot-check only; pending targeted verification |
| BUG-04 | Low | Mobile header search shrinks and clips its placeholder | Fix implemented | Manual visual spot-check only; pending targeted verification |
| BUG-05 | Medium–Low | Import flow accepts corrupt/non-audio files | Fix implemented | Pending corrupt/valid fixture retest |

### Outstanding test coverage

WAV import, drag-and-drop, folder import, end-to-end backup/restore, saving Edit info/Edit cover, embedded lyrics display in the Now Playing panel, offline/network failures, forced-colors, 200% zoom, other browsers, physical mobile touch behaviour, full screen-reader coverage, and libraries above 500 tracks remain NOT TESTED.

## Current blockers

1. Upstream reports P7 promoted and records a completed fresh-extract matrix (4,008/4,011, with exactly three historical failures). The receipt supersedes the pre-promotion wording in the archived ledger. The actual 29,166,161-byte ZIP is not present in the inspected Git tree or Releases list, so this fork has not independently verified the archive.
2. This connected GitHub workflow does not provide a local shell/test runner with Node, Playwright, Chromium and the required test utilities. Browser QA was therefore performed separately through OpenCode/ego-browser; the detailed QA artefacts remain outside the repository.
3. Upstream root `progress.md` says Phase 8 is complete, but the P7 receipt says Phase 8 was not done and current source search found no Document Picture-in-Picture implementation.
4. No LICENSE file was found in the inspected upstream or fork root. Redistribution and release permission must be clarified before packaging a public release.
5. Five browser QA bugs have code remediations, but targeted verification is still pending; do not treat them as resolved before the retest.

## Next action

First-pass remediations for BUG-01 through BUG-05 are committed on `redesign/qa-fixes`. A manual backup/restore smoke check and visual app checks were performed on 27 December 2026; these do not replace the targeted defect retests. Next, follow `QA_RETEST.md`: rerun each bug at its specified viewport or fixture set, then perform M1–M3 regression and the expanded M4 metadata checks. Do not begin M5 until the fixes pass and the outstanding verification scope has been reviewed.

## Working decisions

- Keep local files as the primary music source. No SoundCloud/TIDAL/Qobuz streaming backend is planned.
- Treat Monochrome as a visual/interaction reference, not a code or backend dependency.
- Keep MusicBrainz and Cover Art Archive integration as future work until implemented and tested.
- Preserve the existing IndexedDB schema, backup format, per-track write queue, playlist write helpers, epoch guards and local-only audio processing unless a separately tested change is approved.
- Keep original upstream attribution and identify this repository as an independent fork.
