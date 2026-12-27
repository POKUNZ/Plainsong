# QA Retest Tracker

**Repository:** `POKUNZ/Plainsong`  
**Branch:** `redesign/qa-fixes`  
**Purpose:** Track what has actually been rechecked after the first QA remediation.  
**Rule:** A source change is not a verified fix. Mark a bug `Fixed, verified` only after the targeted browser retest passes.

## Bug status

| ID | Severity | Reported issue | Code status | Verification status | Required retest |
| --- | --- | --- | --- | --- | --- |
| BUG-01 | High | Closed Now Playing panel reserves a 356 px desktop column and squeezes the song list around 1101–1280 px. | Fix implemented | **Pending targeted verification** | Close the panel at 1101, 1200, 1280 and 1440 px. Confirm the song list expands and no blank 356 px column remains. Reopen the panel and confirm the layout still works. |
| BUG-02 | Medium | Rating/time headers misalign with track rows at 601–760 px. | Fix implemented | **Pending targeted verification** | Check 620, 700 and 760 px with several tracks visible. Compare TITLE, ALBUM, RATING and TIME header positions with their row columns. |
| BUG-03 | Medium–Low | Mobile Now Playing panel overlaps the bottom player by 24 px. | Fix implemented | **Manual visual spot-check only; not fully verified** | At 360, 390 and 600 px, open/close Now Playing, scroll the panel to its bottom, and confirm the panel never covers the player or its controls. Record exact viewport widths. |
| BUG-04 | Low | Mobile header search shrinks to approximately 48–83 px and clips its placeholder. | Fix implemented | **Manual visual spot-check only; not fully verified** | At 360 and 390 px, confirm the search control remains usable, has a sensible width, and does not collide with toolbar actions. |
| BUG-05 | Medium–Low | Corrupt/non-audio files were accepted as tracks. | Import decode guard implemented | **Pending targeted verification** | Re-import all 11 corrupt fixtures (including zero-byte and text files); they must be rejected/skipped. Then import the seven valid real-file fixtures and confirm playback, duration and metadata remain correct. |

## Manual checks observed on 27 December 2026

These are useful spot-checks from the user's screenshots and interaction, not a replacement for the full matrix above.

- [x] Backup archive inspection: ZIP contains `blobs/`, `data/`, and `manifest.json`; audio blobs are stored as numbered `.bin` files and track/library records are stored separately as JSON. This is expected for the backup format; the archive is not meant to expose original song filenames as loose audio files.
- [x] Restore preview displayed 13 songs, 13 audio files (133.7 MB), 0 playlists, queue/settings and play history before applying changes.
- [x] User confirmed the replace-library warning and completed the restore flow; the app subsequently displayed a 13-song library.
- [x] Desktop library/player visual smoke check: song list, play/pause control, progress bar and track rows were visible after restore.
- [x] Mobile visual smoke check: bottom navigation, library list, player and Now Playing/visualizer panel were visible in the supplied screenshots.
- [ ] Full backup/restore integrity test: compare representative audio bytes, metadata, queue, history, settings and playlists before backup and after restore. The current manual restore used a library with 13 songs and 0 playlists, so playlist restoration was not exercised.

## Regression and metadata retest

### M1–M3 regression

- [ ] M1: theme switching, accent/LED colors, focus states, keyboard navigation, responsive shell and panel open/close.
- [ ] M2: Home/Explore/Library navigation, search, playback, queue, sound controls, dialogs and legacy keyboard shortcuts.
- [ ] M3: import, persistence after reload, album/artist grouping, filtering, sorting, ratings, likes, history, playlists and smart playlists.
- [ ] Responsive regression: 1440, 1280, 1200, 1101, 760, 700, 620, 600, 390 and 360 px as relevant to each defect.

### M4 metadata

- [ ] Run all ten generated checks in `main/tests/metadata-reader.test.html` in Chromium.
- [ ] Re-import the seven valid real-file fixtures and verify metadata/duration.
- [ ] Verify all 11 corrupt fixtures are rejected by the import flow.
- [ ] Verify MP3 TXXX lyrics through real import and the Now Playing Lyrics panel.
- [ ] Verify M4A genre, date, composer and disc fields survive import and backup/restore.

## Evidence and result format

For each test, record:
- browser and viewport width/height;
- exact action and fixture used;
- PASS / FAIL / NOT TESTED;
- screenshot or log filename;
- if failed, concise reproduction steps and observed vs expected result.

Do not close a bug based only on source inspection or a screenshot at an unrelated viewport width. Keep any new issue open with a reproducible case. Do not begin M5 until BUG-01–BUG-05 and the M1–M3 regression suite have been rechecked.
