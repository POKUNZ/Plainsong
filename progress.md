# Plainsong — Patch Notes

## Phase 0 — Baseline Recovery: Core Player Loadout
- **Core loop:** Import and play local audio files or folders, manage an up-next queue, and use persistent playback controls.
- **Discovery and library tools:** Browse online catalogs, including Audius and the Internet Archive; organize music with playlists and likes, then search, sort, and filter the library.
- **Baseline integrity:** Preserve the original app files and record a recoverable, checksum-verified baseline. The Phase 0 Chromium suite passed 38/38 checks.

## Phase 1 — Back Up Your Library
- **Versioned backup drops:** Export library data, playlists, listening state, settings, and original audio in a ZIP archive.
- **Clear run feedback:** Show export progress and useful failure notices, including when an archive is too large.

## Phase 2 — Restore Your Library
- **Safe restore flow:** Validate and preview a backup before applying it.
- **Full collection recovery:** Restore songs, audio, playlists, listening state, and theme settings.

## Phase 3 — Make the Library Yours
- **Song editor:** Change saved-song details such as title, artist, album, and genre while retaining the original metadata for reversal.
- **Cover-art workshop:** Preview and replace custom cover art, or restore the original artwork.

## Phase 4 — Ratings That Fit Your Library
- **Five-star ratings:** Rate songs from one to five stars or clear a rating; likes remain independent.
- **Rating filters:** Sort and filter the library by rating, including songs that have not been rated.

## Phase 5 — Dynamic Smart Playlists
- **Rule-driven playlists:** Build smart playlists from presets or configure matching and sorting rules.
- **Live roster updates:** Playlist membership responds to library activity and song-detail changes.
- **Backup support:** Smart playlists travel with the library through backup and restore.

## Phase 6 — Custom Accent and LED Colors
- **Personalized palette:** Customize accent and LED colors, with a reset option.
- **Local settings:** Color choices stay in the current browser and are excluded from backups.

## Phase 7 — Extra Visualizers and Selector
- **New visualizer modes:** Add Waveform, Spectrogram, Mirror, and Off alongside the existing LED bars.
- **Mode selector:** Switch visualizers and keep the selected mode in the current browser; it is excluded from backups.
- **Compatibility report:** Upstream's later P7 promotion receipt records a fresh-extract 14-suite matrix of 4,008/4,011 checks, with exactly three documented obsolete legacy failures. This is upstream-reported evidence, not an independent test run by this fork.

## Phase 8 — Document Picture-in-Picture and Fallback
- **Status correction during fork audit:** The detailed `main/PLAINSONG_LEDGER.md` records Phase 8 as queued, and the inspected `main/index.html` contains no Document Picture-in-Picture implementation. Treat Phase 8 as **NOT IMPLEMENTED / NOT VERIFIED** in this fork until the discrepancy is resolved.
- **Historical note:** Earlier summary text described a headed Chrome/X11 smoke test and focused verification. Those claims are retained in the project history but were not independently reproduced in this fork audit.
- **Next step:** Reconcile the exact Phase 7 candidate and its pending fresh-extract fourteen-suite matrix before taking on Phase 8.
