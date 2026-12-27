# Plainsong

**A local-first music library and player.**

Plainsong is a browser-based music player built around your own collection. It is designed to let you import audio from your device, organize a local library, create playlists, and listen through a persistent player.

This repository is an independent fork of [Schmovement/Plainsong](https://github.com/Schmovement/Plainsong), maintained separately by [POKUNZ](https://github.com/POKUNZ).

## Original project and permission

Plainsong originated in the project created by [Schmovement](https://github.com/Schmovement/Plainsong).

The original author has granted permission for this fork to be independently developed, modified, and published. The original project and its contributors retain attribution for their respective work.

This repository is not the official upstream project. Features, changes, releases, and support in this fork are maintained independently and should not be mistaken for official upstream releases.

## Features

The application is local-first and includes functionality for:

- Importing audio files from your device.
- Browsing and organizing a local music library.
- Creating playlists and managing a playback queue.
- Track playback controls and library preferences.
- Optional music discovery integrations provided by the upstream code.

Feature availability depends on the current source version and browser support.

## Screenshots

The screenshots below show the **current redesigned Plainsong interface (M1–M6)**. This is the interface before the next round of UI/UX redesign and refinement planned for **M10 — UI/UX Polish, Responsive Design & Accessibility**.

The screenshots are provided as a reference to the current state and should not be considered the final M10 interface.

> Album artwork and titles remain the property of their respective rights holders and are displayed solely for interface demonstration purposes. The full screenshot gallery is stored on the [**M7 redesign branch**](https://github.com/POKUNZ/Plainsong/tree/redesign/milestone-7-playlist-integration), but the screenshots there still show the pre-M10 interface; they do not represent the upcoming M10 redesign.

| Library — Songs | Library — Albums |
|:---:|:---:|
| ![Library songs](https://raw.githubusercontent.com/POKUNZ/Plainsong/redesign/milestone-7-playlist-integration/screenshots/library-songs.webp) | ![Library albums](https://raw.githubusercontent.com/POKUNZ/Plainsong/redesign/milestone-7-playlist-integration/screenshots/library-albums.webp) |

![Now Playing](https://raw.githubusercontent.com/POKUNZ/Plainsong/redesign/milestone-7-playlist-integration/screenshots/now-playing.webp)

## Run locally

You can serve the app with any static HTTP server. With Python:

1. Clone this repository:

   ```bash
   git clone https://github.com/POKUNZ/Plainsong.git
   cd Plainsong/main
   ```

2. Start a local server:

   ```bash
   python3 -m http.server 8000
   ```

3. Open [http://localhost:8000](http://localhost:8000) in a modern browser.

No build or dependency installation is required by the current source.

## Development Contributions

- **M1–M3 — UI/UX redesign:** the visual identity, design system, main interface, navigation, and local-library experience were redesigned by POKUNZ on top of Schmovement's existing codebase.
- **M4–M6 — Feature development:** implementation work was carried out by POKUNZ, guided by feature clarifications from Schmovement and additional requirements and ideas defined by POKUNZ.
- **M5–M7 — QA support:** OpenCode assisted with testing and QA. This describes the testing support, not authorship of the implementation.

The project builds on Schmovement's original work; this contribution summary distinguishes the inherited foundation, POKUNZ's redesign and feature work, and external QA assistance.

## Development

This `main` branch is the baseline branch of the fork. Redesign implementation and milestone-specific work are developed on separate `redesign/*` branches so experimental changes can be reviewed before any integration into `main`.

### Milestone Progress

The initial development phase, **M0–M6, is complete**. Development is continuing through M7–M11.

- **M0 — Project Audit & Documentation:** completed.
- **M1 — Visual Identity & Design System:** completed.
- **M2 — Main Interface & Navigation Redesign:** completed.
- **M3 — Local Library Experience:** completed.
- **M4 — Embedded Metadata Reader:** completed.
- **M5 — Metadata Editor & Library Management:** completed.
- **M6 — Playback Experience:** completed.
- **M7 — Playlist Import & Local Library Integration:** in progress.

### Upcoming Development Roadmap

The following milestones are planned:

- **M8 — External Playlist Integration:** expand playlist support through external integrations.
- **M9 — Library Reliability & Data Integrity:** improve library consistency, reliability, and data handling.
- **M10 — UI/UX Polish, Responsive Design & Accessibility:** refine the interface and improve usability across screen sizes and accessibility needs.
- **M11 — Final Regression QA, Optimization & Release:** complete regression testing, optimize the application, and prepare the release.

M8–M11 are planned milestones, not completed features. Their scope and implementation status may evolve during development.

For the active redesign roadmap, implementation notes, and verification status, see the [current redesign branch](https://github.com/POKUNZ/Plainsong/tree/redesign/milestone-7-playlist-integration) and its [README](https://github.com/POKUNZ/Plainsong/blob/redesign/milestone-7-playlist-integration/README.md).

## Licensing

Permission from the original author to develop, modify, and publish this independent fork is **not the same as an open-source license** such as MIT or GPL.

No general open-source license is declared for the inherited upstream code in this repository. This README does not relicense the original project or grant blanket permission to unrelated third parties to reuse, redistribute, or create derivative works from it. Anyone seeking rights beyond the permission granted specifically for this fork should contact the relevant copyright holder(s).

No `LICENSE` file is being added until the applicable licensing terms and rights for the original code and fork contributions are explicitly settled. Third-party services and their content remain subject to their own terms and policies.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines on bug reports, testing, documentation, and proposed changes.

## Credits

- Original project: [Schmovement/Plainsong](https://github.com/Schmovement/Plainsong)
- Independent fork: [POKUNZ/Plainsong](https://github.com/POKUNZ/Plainsong)
