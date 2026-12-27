# Plainsong redesign progress

**Repository:** [POKUNZ/Plainsong](https://github.com/POKUNZ/Plainsong)  
**Current development branch:** `redesign/milestone-6-playback-experience` (branched from `redesign/milestone-5-metadata-editor`)  
**Direction:** local-first music library and player; modern, minimal, album-focused interface inspired by Monochrome.  
**Primary responsive targets:** laptop and desktop monitor (including 1920×1080); iPad/tablet as secondary. Phone-specific refinement is deferred.

## Milestones

| Milestone | Scope | Status |
| --- | --- | --- |
| M0 | Source audit, baseline verification, project documentation and README | Documentation baseline recorded; independent upstream checkpoint verification remains open |
| M1 | Visual identity and reusable design system | Implemented; desktop visual checks pass for the observed layouts; full regression remains open |
| M2 | Main interface and navigation redesign | Implemented; core desktop flows previously passed; post-remediation regression remains open |
| M3 | Local library experience | Implemented; real FLAC/M4A imports and album grouping observed working; full persistence and backup/restore integrity remain open |
| M4 | Metadata intelligence (embedded tags, MusicBrainz / Cover Art Archive) | Embedded metadata foundation implemented; real FLAC and AAC-in-M4A samples imported with metadata and artwork; expanded fixtures and lyrics remain pending; external matching not started |
| M5 | Metadata editor and library management | **In progress — metadata editor expanded; Audio & Sound / Playback controls moved into a dedicated Settings dialog (browser verification pending)** |
| M6 | Playback experience | **In progress — M6.0 implemented; basic Lyrics-panel layout confirmed in the local browser; remaining acceptance checks open** |
| M7 | Regression, optimization and release preparation | Not started |


## M6 initial scope — 27 December 2026

The first M6 issue was the Now Playing side panel showing the artwork/details/visualizer section while the **Lyrics** tab was selected. M6.0 has now been implemented: **Up next** retains its existing composition, while **Lyrics** hides the artwork, metadata, meter, and visualizer area. The user confirmed that the Lyrics panel displays correctly in the local browser after the JavaScript selector issue was corrected. The Settings header icon was also changed to a sliders-style SVG; Settings functionality was left unchanged. Playback preservation, session restoration, full responsive coverage, tablet checks, and the remaining M6 acceptance items have not yet been verified. See [`M6_PLAN.md`](M6_PLAN.md).

## M6 user-run browser checkpoint — 27 December 2026

- [x] M6.0 implementation synced to the local branch and the app loaded without the earlier JavaScript syntax error.
- [x] The Settings header icon renders as a sliders-style icon after the branch update.
- [x] User confirmed that the Lyrics panel layout works in the local browser.
- [ ] Verify Up next restoration, repeated tab switching, playback continuity, and queue/current-track preservation.
- [ ] Verify session restoration/reload, long/empty/timed lyrics, and track changes while Lyrics is selected.
- [ ] Complete laptop/desktop viewport coverage, iPad/tablet check, and accessibility/focus checks.

These are limited user-run observations, not full M6 acceptance or release sign-off. See [`M6_PLAN.md`](M6_PLAN.md) for the remaining checklist.

## M5 user-run browser checkpoint — 27 December 2026

- [x] Edit Info dialog opened and all eight fields were visible with the selected track's metadata.
- [x] Edit Info save, reload persistence, and Revert to originals were confirmed by the user.
- [x] Edit Cover flow opened; image selection, save, reload persistence, and Revert to original were confirmed by the user.
- [x] Remove from Library confirmation was inspected; one selected track was removed and remained absent after reload.
- [x] Playback remained functional after removal; Spacebar play/pause was also confirmed working.
- [ ] Settings dialog and moved Audio & Sound/Playback controls still need browser verification.
- [ ] Backup/restore compatibility and broader playlist, queue, current-track, and stored-audio-blob regression remain open.
- [ ] Basic iPad/tablet layout check remains open.

These are user-reported browser observations from the current local M5 branch. They verify the tested paths only and do not constitute full M5 acceptance or release sign-off.

## M5 starting audit

The current application already includes Edit info, Edit cover, and Remove from library. M5 is extending these existing paths rather than recreating them. The Sound tab has also been removed from Now Playing; Equalizer and playback controls now live in a dedicated Settings dialog. The Edit info dialog now exposes title, artist, album, genre, release date, composer, track number, and disc number. Original snapshots and the strict backup reader were extended additively; legacy four-field `origMeta` snapshots remain accepted. This is source implementation only until the browser edit/revert and backup/restore checks pass. See [`M5_PLAN.md`](M5_PLAN.md).

## M5 Settings information architecture update

- [x] Add a dedicated Settings entry in the desktop header.
- [x] Remove Sound from the Now Playing tabs; keep Up next and Lyrics focused on listening context.
- [x] Move Equalizer presets/bands and playback controls (speed, A–B loop, sleep timer) into Settings, grouped as Audio & Sound and Playback.
- [ ] Browser-check Settings dialog, equalizer preset/custom controls, playback controls, focus return, and desktop/iPad layouts.
- [x] Harden remove-from-library source handling so a failed IndexedDB delete restores the in-memory track and incomplete blob/playlist cleanup is surfaced to the user; browser verification remains pending.
- [ ] Decide whether the visualizer selector should also move into Settings after usability review; the live visualizer remains in Now Playing for now.

## QA checkpoint — 27 December 2026

### Desktop/laptop observations from user-run browser checks

- [x] BUG-01 desktop layout: Now Playing closed state no longer leaves the large empty right-side column in the observed laptop/monitor screenshots.
- [x] BUG-02 library columns: rating/time alignment appeared correct in the observed desktop/tablet-width screenshots.
- [x] BUG-05 corrupt import: four deliberately invalid files (zero-byte MP3, text masquerading as MP3, WAV, and M4A) were skipped; the UI reported “Added 0 songs, 4 unreadable or invalid files skipped”.
- [x] Real FLAC sample: Alter Bridge tracks imported with title, artist, album, cover art, and durations visible.
- [x] Real AAC-in-M4A sample: 17 tracks imported with Alter Bridge artist, One Day Remains (Deluxe Edition) album, cover art, and durations visible.
- [ ] Exact original QA matrix and full M1–M3 regression rerun remain outstanding.
- [ ] Ten expanded generated metadata-reader fixtures in Chromium remain outstanding.
- [ ] Seven-file real metadata matrix, TXXX lyrics end-to-end, and metadata fields through backup/restore remain outstanding.

These are user-observed manual checks at laptop/desktop-focused viewports, not a claim that every original QA case has passed.

### Deferred mobile checks

BUG-03 (mobile Now Playing overlap) and BUG-04 (mobile search width) are deferred because phone-specific layout is not the current target. They remain tracked, not fixed/verified for release. iPad/tablet remains a secondary target and should still receive a basic layout check.

## Bug tracker summary

| ID | Issue | Current status |
| --- | --- | --- |
| BUG-01 | Closed Now Playing panel reserves a desktop grid column | Manual desktop PASS (observed); exact viewport matrix pending |
| BUG-02 | Rating/time headers misalign at narrow widths | Manual visual PASS in observed layout; exact 620/700/760 matrix pending |
| BUG-03 | Mobile Now Playing overlaps player | Deferred; not verified |
| BUG-04 | Mobile search clips placeholder | Deferred; not verified |
| BUG-05 | Corrupt/non-audio imports accepted | Manual PASS for four invalid samples; full 11-fixture matrix pending |

## Working decisions

- Keep local files as the primary music source. No SoundCloud/TIDAL/Qobuz streaming backend is planned.
- Treat Monochrome as a visual/interaction reference, not a code or backend dependency.
- Keep MusicBrainz and Cover Art Archive integration as future M4 work.
- Preserve the existing IndexedDB schema and backup format unless compatibility testing demonstrates a necessary change.
- M5 will first audit existing Edit info, Edit cover, and Remove from library flows before adding capabilities.
- Do not touch `main` or merge milestone branches without explicit authorization.
