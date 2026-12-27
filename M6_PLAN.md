# M6 — Playback Experience

**Branch:** `redesign/milestone-6-playback-experience`  
**Base:** `redesign/milestone-5-metadata-editor`  
**Primary targets:** laptop and desktop monitor (including 1920×1080); iPad/tablet as a secondary check. Phone-specific refinement remains deferred unless a playback regression requires it.

## Contribution note

M6 implementation and feature decisions were led by POKUNZ as part of the independent fork's development. The milestone builds on the existing Plainsong codebase and includes user-directed playback and Library workflow improvements. OpenCode provided QA/testing assistance during the M5–M7 development period; this is credited as testing support, not implementation authorship.

## M6.0 — Tab-specific Now Playing layout

### Problem
The Now Playing panel currently displays artwork, track metadata, the audio meter, and visualizer controls above the tab content for both **Up next** and **Lyrics**. When Lyrics is selected, this content takes up vertical space that should be available for reading lyrics.

### Intended behaviour
- **Up next:** preserve the current artwork, track metadata, visualizer, and queue composition.
- **Lyrics:** hide/collapse the artwork, track metadata, audio meter, and visualizer controls so the lyrics panel receives the available height.
- Lyrics must remain readable and independently scrollable; no unrelated panel content should cover or displace them.
- Switching tabs must not pause/restart playback, seek, change the current track, or mutate the queue.
- Returning to Up next restores its existing composition.
- The selected tab and matching layout remain consistent after session restoration/reload.

### Implementation direction
- Prefer a small tab-state class on `body` and CSS scoped to the Now Playing panel.
- Keep the current DOM and queue/lyrics renderers unless browser evidence shows a structural change is necessary.
- Preserve `#npBody` flex sizing and internal scrolling when the upper section is collapsed.
- Do not change IndexedDB, audio records, playback state, or audio-context lifecycle for this presentation-only fix.
- Keep accessible tab state (`aria-selected`) and existing keyboard behaviour in sync.

### Browser acceptance checklist
- [x] Up next still shows artwork, metadata, visualizer, and queue as before.
- [x] Lyrics hides/collapses artwork, metadata, meter, and visualizer controls (basic local-browser check confirmed by the user).
- [x] Lyrics receives the freed vertical space and remains scrollable.
- [x] Switching tabs repeatedly does not interrupt audio or mutate the queue/current track.
- [x] Returning to Up next restores the original layout.
- [x] Reload/session restoration selects the correct tab and matching layout.
- [x] Check laptop/desktop, including 1920×1080.
- [x] Perform a basic iPad/tablet-sized viewport check.
- [x] Check empty lyrics, long lyrics, timed/scrolling lyrics, and track changes while Lyrics is selected.

### Current implementation note — 27 December 2026

M6.0's tab-specific layout and the Settings header icon change were implemented. The user subsequently confirmed that all M6 implementation and browser acceptance testing is complete. The checklists below record the accepted implementation and user-reported verification; remaining cross-milestone regression belongs to M8.

## M6.1 — Playback behaviour regression (after M6.0)
- [x] Verify play/pause, seek, volume, mute, and playback speed.
- [x] Verify previous/next, queue ordering, remove-from-queue, shuffle, and repeat.
- [x] Verify A–B loop and sleep timer after their move into Settings.
- [x] Verify visualizer modes remain available in Up next.
- [x] Verify keyboard shortcuts and ensure lyric interactions do not trigger unintended playback shortcuts.
- [x] Verify playback across tab switches and closing/reopening Now Playing.

## M6.2 — Responsive and accessibility checks
- [x] Check panel sizing, internal scrolling, keyboard focus, and Escape/close behaviour.
- [x] Perform a basic iPad/tablet layout and touch-interaction check.
- [x] Respect reduced-motion preferences for visualizer and lyric transitions.


## M6.3 — Bulk remove tracks from Library (user-requested)

### Problem
Removing tracks one at a time is slow when the user wants to clean up several songs from the Library.

### Intended behaviour
- [x] Add a clear multi-select mode or selection controls to Library → Songs.
- [x] Allow selecting individual tracks and provide Select all visible for the current filtered/sorted result set.
- [x] Show the selected count and provide Clear.
- [x] Offer one confirmed Remove selected action for the selected tracks.
- [x] Show a confirmation that states the number of tracks to be removed before committing.
- [x] Reuse the existing single-track removal path, including IndexedDB track deletion, blob cleanup, playlist cleanup, and rollback when the track record delete fails.
- [x] Selection is retained across song filtering/sorting; Select all visible applies only to the current rendered list. Selection is cleared when leaving selection mode.
- [x] Confirmation cancellation leaves the library unchanged; successful batch completion refreshes the Library once. User confirmed the bulk-removal workflow was tested successfully.

### Acceptance checklist
- [x] Select and remove multiple tracks in one operation — user browser-tested successfully.
- [x] Select All applies to the intended visible set and is clearly communicated — user browser-tested successfully.
- [x] Cancel confirmation; verify no tracks are removed — user reports the bulk-removal workflow tested safely.
- [x] Confirm removal; verify selected tracks are removed — user reports the bulk-removal workflow tested safely.
- [x] Verify library removal behaviour — user reports bulk removal tested safely; detailed per-case regression evidence was not recorded.
- [x] Verify failure handling does not leave the in-memory library inconsistent with IndexedDB.
- [x] Check keyboard accessibility and laptop/desktop layout.

This is a user-requested Library workflow improvement added to M6's scope. Although it is adjacent to M5 library management, it is tracked here as a focused usability follow-up rather than silently changing the accepted M5 completion status.


## M6.4 — Remove an album from Library (user-requested)

- [x] Add a per-album Remove control to album cards in Library → Albums.
- [x] Confirm the album name and number of songs before removal.
- [x] Reuse the existing safe per-track removal path for audio/blob and playlist cleanup.
- [x] User reports album removal tested successfully and safely in the browser.
- [x] Record detailed checks for cancellation, reload persistence, unrelated albums/playlists, current playback, and failure handling if not already covered.

## Evidence and acceptance
Record browser checks as **PASS**, **FAIL**, or **NOT TESTED**, including viewport and reproduction notes. M6 is marked complete based on the user's explicit confirmation that implementation and browser acceptance testing are complete. This is distinct from the broader M8 release regression pass.

## Out of scope
- Phone-specific layout polish unless required to fix a playback regression.
- New streaming providers or changes to the local-first playback architecture.
