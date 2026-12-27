# Plainsong

**A local-first music library and player.**

Plainsong is a browser-based music player built around your own collection. Import audio from your computer, organize your library, build playlists, and listen through a persistent player — with optional discovery from Audius and the Internet Archive.

This repository is an **independently maintained fork** of [Schmovement/Plainsong](https://github.com/Schmovement). It is not the official upstream project. The original author has granted permission for this fork to be independently developed, modified, and published.

> **Project direction:** this fork is being prepared for a redesign inspired by the clarity and minimalism of modern music clients such as Monochrome. The goal is to keep Plainsong local-first: your music collection remains the centre of the experience. Monochrome is a design reference, not a codebase or backend dependency.

---

## At a glance

- **Local-first playback** — import audio files or folders from your device.
- **Library management** — browse, search, sort, and filter your collection.
- **Playlists** — create playlists, like tracks, and build rule-based smart playlists.
- **Track details** — edit saved track information and customize cover artwork.
- **Listening controls** — queue, shuffle, repeat, playback speed, volume, and A–B looping.
- **Sound tools** — equalizer presets and selectable audio visualizers.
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

The current source includes local metadata reading and editing. **Automatic metadata matching through MusicBrainz and automatic cover lookup through the Cover Art Archive are planned ideas, not implemented features in this fork yet.**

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

The active fork redesign checklist and current blockers are tracked in [REDESIGN_PROGRESS.md](REDESIGN_PROGRESS.md). The visual direction and token contract are documented in [DESIGN_SYSTEM.md](DESIGN_SYSTEM.md). The source and verification findings are documented in [AUDIT.md](AUDIT.md).

The roadmap below reflects the project's current status across all milestone branches.

| Milestone | What it covers | Status |
| --- | --- | --- |
| 0 | Review the inherited codebase, check its existing features and tests, and document the starting point. | **Completed** |
| 1 | Define Plainsong's visual direction, design tokens, typography, themes, and reusable interface components. | **Completed** |
| 2 | Reshape the app shell, page structure, navigation, and the way users move between key areas. | **Completed** |
| 3 | Improve how users browse and organize their local tracks, albums, and artists, including library discovery tools. | **Completed** |
| 4 | Read embedded tags from supported audio files and use them to populate track details and available artwork. | **Completed** |
| 5 | Let users correct track information and cover art, manage library items, and preserve changes across sessions and backups. | **Completed** |
| 6 | Refine the listening experience with Now Playing, queue and lyrics views, playback controls, and practical library actions. | **Completed** |
| 7 | Import M3U/M3U8 playlists and connect their entries to tracks already stored in the local library. | **In Progress** |
| 8 | Explore connections to external playlist services, beginning with supported YouTube Music workflows. | Planned |
| 9 | Strengthen storage, backup, restore, and library consistency so user data remains dependable. | Planned |
| 10 | Refine the interface across screen sizes and improve accessibility and interaction details. | Planned |
| 11 | Run final regression checks, address release-blocking issues, optimize, and prepare the project for release. | Planned |

M0–M6 are complete. M7 is currently in progress, while M8–M11 remain planned; these future milestones are not completed features.

## Verification status

This fork's initial static audit found a substantial existing test harness under `main/tests/`, including browser suites for player behaviour, backup/restore, metadata, cover art, ratings, smart playlists, colours, and visualizers.

Upstream later published a P7 promotion receipt dated 2026-11-16. It records a canonical checkpoint SHA-256, a fresh-extract fourteen-suite matrix result of 4,008/4,011 checks, and exactly three documented obsolete legacy failures. The receipt supersedes the pre-promotion wording retained in the in-archive ledger and progress notes. The exact 29,166,161-byte checkpoint ZIP is not present in the upstream Git tree or its Releases list, so this fork has not independently hashed or extracted that archive.

Phase 8 remains disputed: the upstream root `progress.md` describes Document Picture-in-Picture as complete, but the detailed ledger and P7 promotion receipt say no Phase 8 work was done, and the current `main/index.html` search found no Document Picture-in-Picture implementation. This fork therefore treats Phase 8 as **NOT VERIFIED** until the source and evidence are reconciled.

The test harness is development-only. Its documented requirements include Node.js, Playwright, Chrome/Chromium, Python 3, curl, and GNU timeout. The documented matrix runner is `main/tests/run_matrix.sh`. The upstream matrix result is recorded as upstream evidence; this fork has not rerun it locally. See [AUDIT.md](AUDIT.md) for the evidence boundaries.

## Project structure

```text
.
├── README.md
├── AUDIT.md
├── DESIGN_SYSTEM.md
├── REDESIGN_PROGRESS.md
├── progress.md
└── main/
    ├── index.html
    ├── style.css
    ├── BACKUP_FORMAT.md
    ├── PLAINSONG_LEDGER.md
    ├── progress.md
    └── tests/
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

The redesign is being implemented in isolated milestone branches. M1 establishes the visual system, M2 refreshes the application shell, and M3 improves local album and artist browsing with live filtering and sorting. Browser-based visual and interaction verification is still pending; these changes should be treated as implemented but not yet fully verified.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines on bug reports, testing, documentation, and proposed changes.
