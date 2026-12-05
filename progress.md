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
- **Compatibility report:** The original 14-suite matrix recorded 4,008/4,011 checks, including three documented legacy failures. Separate successor verification remains incomplete.

## Phase 8 — Document Picture-in-Picture and Fallback
- **Floating playback window:** Add synchronized Document Picture-in-Picture playback with fallback paths; a headed Chrome/X11 smoke test confirmed it stays visible with the main window minimized and recovers after native close.
- **Verification:** Focused suite 29/29; mutation gate 5/5 with classifier controls 8/8; Phase 7 regression 162/162; 14-suite matrix 4,008/4,011, with only the three documented obsolete legacy failures. Safari and mobile remain unverified.
