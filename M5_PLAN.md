# M5 — Metadata Editor & Library Management

**Branch:** `redesign/milestone-5-metadata-editor`  
**Base:** `redesign/qa-fixes`  
**Target devices:** laptop and desktop monitor first; iPad/tablet as a secondary responsive check. Phone-specific refinement is deferred.  
**Compatibility rule:** preserve the existing IndexedDB stores, track IDs, audio blobs, queue, playlists, and backup format unless a separately reviewed migration is justified.

## Existing functionality found during the M5 source audit

M5 is not starting from zero. The current application already contains:
- A per-track **Edit info** dialog for title, artist, album, and genre.
- A per-track **Edit cover** flow with image validation, resizing, revert-to-original support, and local persistence.
- A **Remove from library** action that also cleans up associated library state.
- A per-track serialized write queue and guards against concurrent backup/restore operations.
- Metadata fields parsed by M4 that are not yet exposed in the info editor, including date, composer, track number, and disc number.

These existing paths should be audited and tested before they are rewritten.

## M5 work packages

### M5.0 — Settings information architecture
- [x] Add a dedicated Settings entry in the desktop header.
- [x] Remove the Sound tab from Now Playing; retain Up next and Lyrics.
- [x] Move equalizer controls and playback speed, A–B loop, and sleep timer into Settings, grouped into Audio & Sound and Playback.
- [ ] Browser-verify the Settings dialog and all moved controls at laptop/desktop sizes; perform a basic iPad/tablet check.
- [ ] Review whether visualizer mode selection belongs in Settings or should remain in Now Playing.

### M5.1 — Audit and harden existing editors
- [x] Browser-check Edit info menu/modal, all eight visible fields, save, reload persistence, and Revert to originals.
- [ ] Complete backup/restore verification for edited metadata.
- [ ] Trace remaining validation, refresh, and failure paths (invalid input, no-op save, storage failure, concurrent backup/restore).
- [x] Browser-check Edit cover image selection, save, reload persistence, and Revert to original.
- [ ] Complete image validation/size-limit and backup/restore checks.
- [ ] Verify edits update song rows, album/artist grouping, search, queue/Now Playing, and media-session metadata where applicable.
- [ ] Verify cancel/Escape, no-op save, invalid input, storage failure, and concurrent backup/restore behaviour.
- [ ] Keep source audio bytes and embedded tags unchanged.

### M5.2 — Expand editable metadata
- [x] Expose the M4 fields already imported: release date, composer, track number, and disc number (source implementation added; browser verification pending).
- [x] Extend the one-time original metadata snapshot to include the expanded fields while retaining legacy four-field snapshots (source implementation added; browser verification pending).
- [x] Add positive-whole-number validation for track/disc inputs and refuse invalid values without truncation (source implementation added; browser verification pending).
- [ ] Keep the existing track record shape and backup compatibility; do not add an IndexedDB schema migration without evidence it is required.

### M5.3 — Library management
- [x] Source-harden remove-from-library failure handling: restore the in-memory song if the IndexedDB track delete fails; report incomplete blob/playlist cleanup instead of silently claiming full success.
- [x] Browser-check one-track removal and persistence after reload; playback remained functional afterwards.
- [ ] Verify effects on playlists, queue, current playback when removing the active track, and stored audio blobs.
- [ ] Verify metadata and cover edits survive reload and backup/restore.
- [ ] Improve destructive-action confirmation and user feedback only where testing identifies a concrete gap.
- [ ] Consider multi-select or bulk actions only after single-track operations are reliable and the interaction design is clear.

### M5.4 — Verification and documentation
- [ ] Add focused regression fixtures/checks for every new metadata field and edit path.
- [ ] Browser-test on laptop/desktop widths first (including 1920×1080), then a tablet/iPad-sized viewport.
- [ ] Record exact PASS/FAIL/NOT TESTED evidence in the QA tracker.
- [ ] Update README/progress docs only after observed behaviour supports the claims.

## Out of scope for this milestone
- Phone-specific layout polish (deferred; not a release blocker for the current laptop/monitor target).
- Writing metadata back into the original audio files. Edits remain library-side only.
- MusicBrainz / Cover Art Archive network matching (tracked under M4 follow-up).
- Replacing the IndexedDB architecture or changing the backup format without a separate compatibility review.

## Acceptance criteria
M5 is complete when a user can reliably edit and revert the supported metadata and cover art for a local track, remove tracks without corrupting related library state, see updates reflected throughout the UI, and retain those changes across reload and backup/restore. Browser evidence is required; source inspection alone is not a PASS.
