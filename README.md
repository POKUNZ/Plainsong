# Plainsong

**A local-first music library and player.**

Plainsong is a browser-based music player built around your own collection. Import audio from your computer, organize your library, build playlists, and listen through a persistent player — with optional discovery from Audius and the Internet Archive.

This repository is an **independently maintained fork** of [Schmovement/Plainsong](https://github.com/Schmovement/Plainsong). It is not the official upstream project. The original author has granted permission for this fork to be independently developed, modified, and published.

> **Project direction:** this fork reshapes the experience around a personal, local music collection. The visual system uses **Catppuccin Mocha**, with Catppuccin Latte as the light-mode counterpart. The palette is a visual choice; it does not introduce a runtime dependency.

---

## Why this fork exists

Plainsong already had a working player, library, playlists, and backup flow. Rebuilding those pieces from zero would throw away useful work without solving the more interesting problem: making the pieces feel like one application. This fork audits what is already there, keeps the behaviours worth keeping, and reshapes how a personal collection is browsed, understood, and played.

The emphasis is deliberately different from a feature-by-feature patch log. The redesign is organized around the experience of living with a music library: albums and their artwork, readable track information, dependable local storage, metadata that survives editing and backup, and a Now Playing view that gives the music room. Work is split into milestones so that presentation changes do not quietly rewrite playback, IndexedDB, or backup behaviour.

The upstream project documents its feature phases and remains the source of the inherited application. This fork documents a separate line of work: an audited redesign, its implementation decisions, user-verified acceptance checkpoints, and the regression still left to do. Existing upstream work is credited rather than presented as newly authored here.

## Upstream foundation and fork changes

This fork builds on the original [Schmovement/Plainsong](https://github.com/Schmovement/Plainsong), rather than replacing it from scratch.

- **Inherited from upstream:** the core browser-based player, local audio import, library and playlists, queue/playback controls, equalizer, visualizer, online discovery, lyrics, and backup/restore.
- **Changed or added in this fork:** the Catppuccin visual redesign and interface refinements; expanded local-library and album workflows; broader embedded metadata reading (MP3, FLAC, OGG, Opus, and M4A); metadata editing improvements; safer bulk song and album removal; and the ongoing M3U/M3U8 playlist-import workflow.
- **Approach:** preserve useful upstream behaviour and data compatibility where possible, then improve the experience incrementally through documented milestones and browser verification.

## At a glance

- **Local-first playback** — import audio files or folders from your device.
- **Catppuccin visual system** — Mocha dark theme with a coordinated Latte light theme; no framework or runtime theme dependency.
- **Library management** — browse, search, sort, and filter your collection.
- **Playlists** — create playlists, like tracks, and build rule-based smart playlists.
- **Track details** — edit saved track information and customize cover artwork.
- **Listening controls** — queue, shuffle, repeat, playback speed, volume, and A–B looping.
- **Audio & Sound settings** — equalizer presets and band controls are grouped in Settings; playback speed and A–B looping sit under Playback. The live visualizer remains in Now Playing. Sleep Timer was removed as an intentionally excluded feature.
- **Library safety** — export and restore library backups.
- **Music discovery** — search supported Audius and Internet Archive catalogues.
- **Lyrics** — retrieve available lyrics through LRCLIB.

Feature availability can vary by browser and by the source of a track. The current source audit did not find a Document Picture-in-Picture implementation in `main/index.html`; treat PiP as unverified rather than an available feature in this fork.

## Screenshots

The following screenshots show the **redesigned Plainsong library and player interface implemented during M1–M6**. They were captured from the local browser build and represent the current state of the redesign before the planned M10 UI/UX polish, responsive design, and accessibility improvements. These screenshots are a reference to the current implementation, not the final M10 interface.

> Album artwork and titles remain the property of their respective rights holders and are displayed solely for interface demonstration purposes.

### Dark theme

| Library — Songs | Library — Albums |
| --- | --- |
| ![Library Songs view](screenshots/library-songs.webp) | ![Library Albums view](screenshots/library-albums.webp) |

### Light theme and playback

| Light theme — active track | Library — Songs (Active Playback) |
| --- | --- |
| ![Light theme with active playback](screenshots/light-theme-playback.webp) | ![Library Songs view with active playback](screenshots/now-playing.webp) |

## Current architecture

The current application is intentionally lightweight:

- Vanilla HTML, CSS, and JavaScript.
- A single-page interface in `main/index.html`, with styling in `main/style.css`.
- No Node.js build pipeline or package installation is required by the current source.
- IndexedDB is used for persistent library data and locally imported audio; browser local storage is used for small preferences.
- Audius, the Internet Archive, and LRCLIB are accessed through their public web endpoints.

The current source includes local metadata reading and editing. The M4 branch adds an isolated, read-only parser for FLAC Vorbis Comments, Ogg Vorbis/Opus comments, and common MP4/M4A metadata atoms alongside the existing MP3 ID3 reader. Browser QA has now exercised the parser against generated smoke-test fixtures and real MP3, FLAC, OGG, Opus, and M4A files, including an M4A with its `moov` atom at the end of an 11.3 MB file. **Automatic metadata matching through MusicBrainz and automatic cover lookup through the Cover Art Archive are not implemented yet.**

## Run locally

You can serve the app with any static HTTP server. Python is one simple option.

1. Clone this repository:

   ```bash
   git clone https://github.com/POKUNZ/Plainsong.git
   cd Plainsong/main
   ```

2. Start a local server:

   ```bash
   python -m http.server 8000
   ```

3. Open [http://localhost:8000](http://localhost:8000) in a modern browser.

No build or dependency-install step is needed for the current source.

### Browser notes

A current Chromium-based browser (such as Chrome or Edge) is a sensible starting point for local testing. Persistent library storage depends on IndexedDB being available. Folder import uses the browser's directory-upload input, so support and behaviour can differ between browsers.

If IndexedDB is unavailable or blocked, the app may still open, but imported library data will not persist after the current visit. Keep a backup before clearing browser site data or changing browser profiles.

## Using your local library

1. Open Plainsong through the local server.
2. Choose **Import music** to select audio files, or **Import folder** to select a music folder.
3. Browse your imported collection from the Library view.
4. Use the player controls to play tracks and manage the queue.
5. Create playlists, rate or like tracks, and customize track details as needed.
6. Use **Back up library** regularly to export a copy of your collection data and supported local audio.

Plainsong does not automatically gain access to every folder on your computer. You choose the files or folder through the browser's file picker.

## Project roadmap

The active fork redesign checklist and current blockers are tracked in [REDESIGN_PROGRESS.md](REDESIGN_PROGRESS.md), with the current metadata-editor scope in [M5_PLAN.md](M5_PLAN.md) and playback scope in [M6_PLAN.md](M6_PLAN.md). The visual direction and token contract are documented in [DESIGN_SYSTEM.md](DESIGN_SYSTEM.md). The source and verification findings are documented in [AUDIT.md](AUDIT.md), with the metadata parser review in [METADATA_AUDIT.md](METADATA_AUDIT.md). The embedded reader currently extracts common M4A genre, date, composer, and disc fields alongside its previously supported tags.

The redesign will be developed in milestones so the existing player and library are not discarded without review.

| Milestone | Focus | Status |
| --- | --- | --- |
| 0 | Source audit, baseline verification, project documentation, and README | **Completed** |
| 1 | Visual identity and reusable design system | **Completed** |
| 2 | Main interface and navigation redesign | **Completed** |
| 3 | Local library experience | **Completed** |
| 4 | Metadata intelligence (embedded tags) | **Completed** |
| 5 | Metadata editor and library management | **Completed** |
| 6 | Playback experience | **Completed** |
| 7 | M3U/M3U8 playlist import and local library matching | **In Progress** |
| 8 | External playlist integration (starting with supported YouTube Music workflows) | Planned |
| 9 | Library reliability and data integrity | Planned |
| 10 | UI/UX polish, responsive design, and accessibility | Planned |
| 11 | Final regression QA, optimization, and release preparation | Planned |

The roadmap describes intended work, not a promise that every item is already available.

### Development contributions and completed milestones — M1–M6

- **M1–M3 — UI/UX redesign:** POKUNZ redesigned the visual identity, design system, main interface, navigation, and local-library experience on top of Schmovement's existing codebase.
- **M4–M5 — Feature development:** POKUNZ carried out the implementation work, using feature clarifications from Schmovement together with requirements and ideas defined independently by POKUNZ.
- **M5–M7 — QA:** testing and bug finding by POKUNZ, with browser-based testing support from OpenCode and ego lite. This describes testing support, not authorship of the implementation.

M6 includes the tab-specific Lyrics / Up next layout, playback experience checks, bulk track removal, and album removal. The detailed playback scope is retained in [M6_PLAN.md](M6_PLAN.md).

### Current milestone — M7 Playlist Import

**Goal:** allow users to import an M3U or M3U8 playlist and rebuild it using tracks that already exist in their local Plainsong Library.

#### What has been completed

- Added the standalone `main/playlist-import.js` parser.
- Added a dedicated browser test page at `main/tests/playlist-import-test.html`.
- Passed **19/19 parser browser tests**, covering basic M3U parsing, metadata, path and URL filename handling, duplicates, malformed or incomplete entries, and parser security boundaries.
- Added a dedicated hidden file input for `.m3u` and `.m3u8` files.
- Added an **Import playlist** entry to the Library → Playlists interface.
- Kept playlist references as data at the parser layer; the parser does not fetch external audio.

#### Remaining work

1. Connect the file picker to the parser and read the selected playlist locally.
2. Match each playlist reference against tracks already stored in the local Library.
3. Classify entries as matched, ambiguous, or not found. Never silently choose between multiple tracks with the same filename.
4. Show an import preview, including the number of matched, ambiguous, and missing entries.
5. Let the user confirm or edit the playlist name before saving.
6. Save the playlist safely and verify it remains available after reload.
7. Test cancellation, duplicate entries, storage errors, and interactions with backup, restore, and other imports.

#### Current blockers and risks

There is **no confirmed technical blocker** at this point. The remaining work is implementation and integration QA, not a parser failure.

- The parser and Library entry are not yet connected to a complete end-to-end import flow.
- Local matching must avoid accidentally including cached or remotely discovered tracks; only existing Library tracks should be eligible.
- Duplicate filenames can make a reference ambiguous, so the preview must expose that rather than guess.
- Playlist saving must handle IndexedDB failures and backup/restore write locks without reporting a false success.
- References from an M3U file must never trigger external audio downloads. Any displayed filename or metadata must also be rendered safely.

#### Next actions

The next implementation step is to wire the dedicated file input to the parser, then build local-library matching and the preview dialog. After that, add confirmation and safe persistence, followed by browser tests for cancellation, reload persistence, ambiguous/missing tracks, and storage/restore edge cases.

M7 is not complete until the full import flow has been verified in the application. The 19/19 result applies to the standalone parser only.

### Planned milestones — M8–M11

- **M8 — External Playlist Integration:** investigate and implement supported external playlist workflows, starting with YouTube Music where technically and legally feasible. Define import limitations clearly; do not promise unsupported synchronization or direct audio downloads.
- **M9 — Library Reliability & Data Integrity:** strengthen consistency across tracks, metadata, playlists, backups, restore, and failure recovery.
- **M10 — UI/UX Polish, Responsive Design & Accessibility:** refine visual consistency, laptop/desktop and tablet layouts, deferred phone layouts, keyboard navigation, and accessibility.
- **M11 — Final QA, Optimization & Release:** run full regression testing, address release-blocking defects, optimize performance, finalize documentation, and prepare a release.

These are planned scopes, not claims that the features are already implemented. Their exact acceptance criteria can be refined when each milestone begins.
## Verification status

### Browser QA — 27 December 2026

A browser-based QA pass was run against branch `redesign/milestone-4-metadata-intelligence` using Chromium through ego-browser and a local HTTP server. The test session ran 14 test sequences: **12 passed and 2 were partial/failing**. No source files were changed, no commit or push was made during the QA run, and the branch was not switched.

| Area | Result | Notes |
| --- | --- | --- |
| M1 — Design system | **PASS with layout issues** | Tokens, themes, typography, controls, focus states, reduced motion, and color settings passed. Responsive issues BUG-01 to BUG-04 remain. |
| M2 — Main interface | **PASS** | Navigation, search, Explore, playback, queue, sound controls, dialogs, and legacy keyboard shortcuts passed in the tested Chromium session. |
| M3 — Local library | **PASS** | Import, persistence, album/artist grouping, filtering, sorting, ratings, likes, history, playlists, and smart playlists passed. |
| M4 — Metadata reader (preliminary) | **PASS with an import issue** | Four smoke tests and real MP3/FLAC/OGG/Opus/M4A files passed, including a large tail-moov M4A. Corrupt files are still accepted by the import flow (BUG-05). |
| Responsive layout | **PARTIAL / FAIL** | The five issues below need correction and regression testing. |

#### QA findings

1. **BUG-01 — High: closed Now Playing panel reserves 356 px on desktop.** At widths around 1101–1280 px, the unused panel grid column squeezes the song list and truncates titles severely.
2. **BUG-02 — Medium: song-table header columns misalign at 601–760 px.** The RATING header does not line up with the star-rating controls in track rows.
3. **BUG-03 — Medium–Low: mobile Now Playing panel overlaps the bottom player bar by 24 px.**
4. **BUG-04 — Low: mobile header search collapses to approximately 48–83 px, clipping its placeholder and typed query.**
5. **BUG-05 — Medium–Low: corrupt and non-audio files can be added to the library.** The metadata reader safely returns an empty object for malformed inputs, but the legacy import path does not validate that a selected file is decodable audio before storing it.

A further compatibility note: standard MP3 ID3 `USLT` lyrics were read successfully. Some FFmpeg-generated MP3 files store lyrics in a `TXXX` frame described as `USLT`; that variant is not currently handled by the existing MP3 reader.

#### QA scope still outstanding

The following were not tested in this pass: WAV import, drag-and-drop and folder import, end-to-end backup/restore, saving Edit info and Edit cover changes, embedded-lyrics display in the Now Playing panel, offline/network-failure behaviour, forced-colors mode, 200% zoom, other browsers, physical mobile touch behaviour, full screen-reader coverage, and large libraries above 500 tracks. These are not considered verified.

The QA run produced JSON logs and screenshots in a temporary folder outside the repository. The full detailed report records test steps, evidence, viewport measurements, and reproduction notes. The QA session ended with the app's IndexedDB populated with nine tagged MP3 fixtures and confirmed that the repository's pre-existing working-tree state was unchanged.

**Remediation checkpoint:** first-pass code changes for BUG-01 through BUG-05 are committed on `redesign/qa-fixes`. Subsequent user-run browser checks on the laptop/desktop-focused scope visually passed BUG-01 and BUG-02 at the supplied layouts, and BUG-05 rejected four deliberately invalid files with the UI reporting `Added 0 songs, 4 unreadable or invalid files skipped`. The exact original viewport matrix, all eleven corrupt fixtures, and full M1–M3 regression remain outstanding. BUG-03 and BUG-04 are deferred with phone-specific layout work; they are not counted as mobile passes.

#### Manual visual spot checks — 27 December 2026

The current responsive acceptance scope is **laptop and desktop monitor first**, with **iPad/tablet as a secondary target**. Small-phone polish is deferred to a later development stage and is not a release blocker for this scope.

- **Laptop / desktop library layout:** manual screenshots show the library using the available content width when Now Playing is closed; the visible tabs, filters, track rows, and player controls appeared usable.
- **Now Playing open/closed:** closing the panel restores the wider library layout. The supplied desktop screenshots did not show the original large blank right-hand area.
- **Library table:** the latest screenshot review shows a possible header-to-row alignment shift. The earlier visual PASS is therefore provisional for this detail and must be rechecked in the browser before alignment is marked verified.
- **Mobile-only BUG-03 and BUG-04:** deferred / out of current acceptance scope. They are not counted as verified mobile passes, but they do not block the laptop/desktop-focused milestone.
- **Mobile emulation (390 × 844):** opened as a reference check only. Further mobile layout polish is intentionally postponed.

For the current laptop/desktop-focused scope, the manual visual checks above are accepted as **PASS at the viewports shown**; this is not a claim that every possible viewport has been tested. BUG-05 also passed a four-file corrupt-import check; the full eleven-fixture matrix and valid-file regression remain open. The earlier OpenCode M1–M3 regression result remains recorded separately from these manual screenshots.

### M0 — audit and upstream baseline

M0 is **Completed**. The audit identified the inherited browser test harness under main/tests/ and separated upstream evidence from tests actually run in this fork. The canonical P7 checkpoint archive supplied for review was checked against the upstream promotion receipt: SHA-256 165d32ceaaddb605b119443667c4d404df49ebdae08f82da27dd766a26a91b6e, size 29,166,161 bytes, and unzip -t reported no archive errors.

The upstream receipt records a fourteen-suite matrix result of 4,008/4,011 checks, with exactly three documented obsolete legacy failures. We accepted that published result as the baseline evidence and did **not** rerun the fourteen-suite matrix independently in this fork. This distinction is intentional: archive identity and integrity were checked here; the test verdict remains attributed to upstream. The receipt supersedes the pre-promotion wording retained in the in-archive ledger and progress notes.

Phase 8 remains disputed: the upstream root `progress.md` describes Document Picture-in-Picture as complete, but the detailed ledger and P7 promotion receipt say no Phase 8 work was done, and the current `main/index.html` search found no Document Picture-in-Picture implementation. This fork therefore treats Phase 8 as **NOT VERIFIED** until the source and evidence are reconciled.

The test harness is development-only. Its documented requirements include Node.js, Playwright, Chrome/Chromium, Python 3, curl, and GNU timeout. The documented matrix runner is `main/tests/run_matrix.sh`. The upstream matrix result is recorded as upstream evidence; this fork has not rerun it locally. See [AUDIT.md](AUDIT.md) for the evidence boundaries.

## Project structure

```text
.
├── README.md
├── AUDIT.md
├── DESIGN_SYSTEM.md
├── REDESIGN_PROGRESS.md
├── M5_PLAN.md
├── progress.md
└── main/
    ├── index.html
    ├── metadata-reader.js
    ├── playlist-import.js
    ├── style.css
    ├── BACKUP_FORMAT.md
    ├── PLAINSONG_LEDGER.md
    ├── progress.md
    └── tests/
        ├── metadata-reader.test.html
        └── playlist-import-test.html
```

The root `progress.md` is the concise feature/phase summary. The detailed implementation ledger and test material live under `main/`.

## Original project, attribution, and permission

Plainsong originated in the project created by [Schmovement](https://github.com/Schmovement/Plainsong). This repository is an independent fork maintained by POKUNZ for continued development, testing, and experimentation.

The original author has granted permission for this fork to be independently developed, modified, and published. The original project and its contributors retain attribution for their respective work. This repository is not the official upstream project, and changes made here should not be mistaken for official upstream releases.


## Licensing

Permission from the original author to develop, modify, and publish this independent fork is **not the same as an open-source license** such as MIT or GPL.

No general open-source license is declared for the inherited upstream code in this repository. This README does not relicense the original project or grant blanket permission to unrelated third parties to reuse, redistribute, or create derivative works from it. Anyone seeking rights beyond the permission granted specifically for this fork should contact the relevant copyright holder(s).

No `LICENSE` file is being added until the applicable licensing terms and rights for the original code and fork contributions are explicitly settled. Third-party services and their content remain subject to their own terms and policies.

## Status

**M0–M6 are completed. M7 is in progress.** M1–M3 were UI/UX redesign work by POKUNZ on top of Schmovement's codebase. M4–M5 implementation was carried out by POKUNZ, guided by Schmovement's feature clarifications and POKUNZ's own requirements and ideas. Testing and bug finding during M5–M7 was done by POKUNZ, with browser-based support from OpenCode and ego lite.

M7 has a working standalone M3U/M3U8 parser with 19/19 browser tests passing, plus the initial Library interface entry and dedicated playlist file input. The end-to-end import flow is not complete: file reading, matching against local Library tracks, ambiguity and missing-track handling, preview, confirmation, persistence, and integration QA remain.

There is no confirmed technical blocker for M7; its outstanding items are implementation and verification tasks. M8 is planned for external playlist integration, M9 for library reliability and data integrity, M10 for UI/UX and accessibility polish, and M11 for final QA, optimization, and release preparation.

The earlier QA boundaries remain important: the upstream fourteen-suite matrix was not rerun independently in this fork; phone-specific responsive refinement is deferred; and untested browser, viewport, and large-library scenarios must not be described as verified. M5 and M6 acceptance details remain documented above and in [M5_PLAN.md](M5_PLAN.md) and [M6_PLAN.md](M6_PLAN.md). The visual direction is Catppuccin Mocha, with Catppuccin Latte as the light-mode counterpart. See [REDESIGN_PROGRESS.md](REDESIGN_PROGRESS.md).
## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines on bug reports, testing, documentation, and proposed changes.
