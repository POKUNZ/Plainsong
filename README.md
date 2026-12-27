# Plainsong

**A local-first music library and player.**

Plainsong is a browser-based music player built around your own collection. Import audio from your computer, organize your library, build playlists, and listen through a persistent player — with optional discovery from Audius and the Internet Archive.

This repository is an **independently maintained fork** of [Schmovement/Plainsong](https://github.com/Schmovement). It is not the official upstream project. The original author has granted permission for this fork to be independently developed, modified, and published.

> **Project direction:** this fork reshapes the experience around a personal, local music collection. The visual system uses **Catppuccin Mocha**, with Catppuccin Latte as the light-mode counterpart. The palette is a visual choice; it does not introduce a runtime dependency.

---

## Why this fork exists

Plainsong already had a working player, library, playlists, and backup flow. Rebuilding those pieces from zero would throw away useful work without solving the more interesting problem: making the pieces feel like one application. This fork audits what is already there, keeps the behaviours worth keeping, and reshapes how a personal collection is browsed, understood, and played.

The emphasis is deliberately different from a feature-by-feature patch log. The redesign is organized around the experience of living with a music library: albums and their artwork, readable track information, dependable local storage, metadata that survives editing and backup, and a Now Playing view that gives the music room. Work is split into milestones so that presentation changes do not quietly rewrite playback, IndexedDB, or backup behaviour.

The upstream project documents its feature phases and remains the source of the inherited application. This fork documents a separate line of work: an audited redesign, its implementation decisions, user-verified acceptance checkpoints, and the regression still left to do. Existing upstream work is credited rather than presented as newly authored here.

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

Screenshots will be added after the redesign has a stable, representative interface.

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
| 7 | M3U/M3U8 playlist import and local library matching | **In Progress** |\n| 8 | Final regression QA, optimization, and release preparation | Not started |

The roadmap describes intended work, not a promise that every item is already available.

### Completed milestones — M1–M6

M1–M4 were completed during one concentrated day of development. M5–M6 were completed during the same overall development period, with assistance from Schmovement and QA support from OpenCode. M6 includes the tab-specific Lyrics / Up next layout, playback experience checks, bulk track removal, and album removal. The detailed plan is retained in [M6_PLAN.md](M6_PLAN.md).

### Current milestone — M7 Playlist Import

M7 introduces local M3U/M3U8 playlist import. The standalone playlist parser has been implemented and passed **19/19 browser-based tests**, covering basic parsing, metadata, edge cases, and parser security boundaries. The Library interface now includes an Import Playlist entry and a dedicated M3U/M3U8 file input. The end-to-end import workflow is still in progress and is not yet complete.

Next steps:

1. Read and parse a user-selected M3U/M3U8 file.
2. Match playlist references against tracks already present in the local Library.
3. Identify matched, ambiguous, and missing tracks without arbitrarily selecting duplicates.
4. Present an import preview before making changes.
5. Let the user confirm the playlist name and save the resulting playlist.
6. Verify cancellation, persistence, storage failures, and backup/restore interaction in the browser.

The planned workflow uses existing local Library tracks; it does not download external audio references.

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
- **Library table:** the supplied laptop/desktop screenshots show the visible title, rating, and time columns aligned and readable at the tested layout.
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

M0–M6 are completed. M0 accepted the upstream P7 baseline based on a verified checkpoint archive and its published test receipt; the fourteen-suite matrix was not rerun independently. M1–M3 passed their original tested Chromium scenarios, with remaining regression coverage tracked separately for M8. Follow-up user-run checks visually passed the desktop BUG-01/02 cases shown and confirmed BUG-05 rejects four corrupt files. M4's embedded metadata reader is complete: MP3, FLAC, OGG, Opus, and M4A support passed 4/4 smoke tests and was exercised with seven real music files; unusually malformed tags can be corrected with an external tag editor such as Mp3tag. M5 is complete following user-run browser verification of Settings open/close, playback speed, A–B loop, removal of the legacy Sound button, Edit Info, Edit Cover, Remove from Library, backup/restore, and the 1920×1080 laptop layout. EQ persistence across reload was considered non-essential and was not a completion blocker. Sleep Timer was removed from the application. M6 — Playback Experience is complete following user-confirmed browser acceptance of the tab-specific Lyrics layout, playback behaviour, responsive checks, bulk track removal, and album removal. M1–M4 were completed during one concentrated day of development; M5–M6 were completed during the same overall development period with assistance from Schmovement and QA support from OpenCode. M7 — Playlist Import is the active milestone: the M3U/M3U8 parser and initial Library UI entry are in place, and the parser passed 19/19 browser tests. End-to-end file reading, local-track matching, import preview, confirmation, persistence, and integration QA remain to be completed. M8 is reserved for final regression QA, optimization, and release preparation. Phone-specific responsive refinement remains a separate future enhancement and is not part of M7. The visual direction is Catppuccin Mocha, with Catppuccin Latte as the light-mode counterpart. See [REDESIGN_PROGRESS.md](REDESIGN_PROGRESS.md), [M5_PLAN.md](M5_PLAN.md), and [M6_PLAN.md](M6_PLAN.md).

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines on bug reports, testing, documentation, and proposed changes.
