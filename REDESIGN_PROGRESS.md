# Plainsong redesign progress

**Repository:** [POKUNZ/Plainsong](https://github.com/POKUNZ/Plainsong)  
**Current development branch:** `redesign/milestone-7-playlist-integration` (branched from the completed M6 checkpoint)  
**Direction:** local-first, album-focused music library and player with a Catppuccin Mocha visual identity and a coordinated Latte light theme.  
**Primary responsive targets:** laptop and desktop monitor (including 1920×1080); iPad/tablet as secondary. Phone-specific refinement is deferred.

## Development contributions

- **M1–M3 — UI/UX redesign:** POKUNZ led the visual identity, design system, main interface/navigation, and local-library redesign, building on Schmovement's existing application codebase. These milestones represent redesign and interface work, not a claim that the underlying application was written from scratch.
- **M4 — Metadata intelligence:** POKUNZ implemented the expanded embedded-metadata reader and related integration work on top of the inherited application, with the scope shaped by the fork's development goals.
- **M5 — Metadata editor and library management:** POKUNZ led the feature implementation and decisions, informed by feature clarifications from Schmovement and additional requirements defined by POKUNZ.
- **M6 — Playback experience:** POKUNZ led the playback and library-workflow implementation, including user-requested bulk track and album removal.
- **M5–M7 — QA support:** OpenCode assisted with testing and QA. This assistance is credited as verification support, not as authorship of the implemented features.

The original application foundation remains credited to Schmovement. This summary distinguishes inherited code, POKUNZ's redesign and feature-development work, and OpenCode's QA contribution.

## Milestones

| Milestone | Scope | Status |
| --- | --- | --- |
| M0 | Source audit, baseline verification, project documentation and README | **Completed — canonical P7 archive hash and ZIP integrity verified; upstream test receipt accepted, matrix not rerun independently.** |
| M1 | Visual identity and reusable design system | **Completed** — visual system and desktop checks accepted; regression coverage tracked separately for M8. |
| M2 | Main interface and navigation redesign | **Completed** — core interface and navigation work accepted; regression coverage reserved for M8. |
| M3 | Local library experience | **Completed** — local library, real FLAC/M4A imports, and album grouping accepted; broader regression reserved for M8. |
| M4 | Metadata intelligence (embedded tags) | **Completed — MP3, FLAC, OGG, Opus, and M4A reader; 4/4 smoke tests and seven real music files verified. Broader malformed-tag cleanup can be handled externally with Mp3tag; MusicBrainz / Cover Art Archive remain future scope.** |
| M5 | Metadata editor and library management | **Completed — user verified Settings, playback speed, A–B loop, editors, removal, backup/restore, and 1920×1080 layout; Sleep Timer removed.** |
| M6 | Playback experience | **In progress — M6.0 implemented; basic Lyrics-panel layout confirmed in the local browser; remaining acceptance checks open** |
| M7 | Regression, optimization and release preparation | Not started |


## M0 baseline verification — 27 December 2026

- [x] Source audit and documentation baseline completed.
- [x] Canonical P7 checkpoint archive received and matched to the upstream receipt.
- [x] SHA-256 verified: 165d32ceaaddb605b119443667c4d404df49ebdae08f82da27dd766a26a91b6e.
- [x] Archive size verified: 29,166,161 bytes; ZIP integrity check passed.
- [x] Upstream P7 test receipt accepted as baseline evidence: 4,008/4,011 checks, including three documented obsolete legacy failures.
- [x] Independent fourteen-suite rerun intentionally not performed; the upstream result remains attributed to upstream.

M0 is **Completed**. Verification scope is recorded explicitly so archive verification is not confused with independently reproducing the upstream test matrix.

## Visual direction update — Catppuccin

The redesign's visual identity is now **Catppuccin Mocha**. The application uses Mocha as its dark palette and Catppuccin Latte as the coordinated light-mode counterpart. Existing semantic CSS variables remain stable so theme changes do not alter player, library, metadata, IndexedDB, or backup behaviour. User-customized accent and LED colors remain supported.


### Catppuccin UI implementation checkpoint — 27 December 2026

- [x] Confirmed the application already uses Catppuccin Mocha semantic tokens by default and Catppuccin Latte tokens for light mode in `main/style.css`.
- [x] Added a visual consistency pass so primary/selected controls use the Catppuccin Mauve accent instead of the older foreground-colored treatment.
- [x] Added theme-aware soft selection, focus-border, and overlay tokens; kept artwork-generated cover colors untouched.
- [x] Added reduced-motion handling for users who request it.
- [ ] User browser verification is still required for dark/light switching, dialogs, player controls, library selection, and responsive layout. Do not mark the visual pass fully accepted until checked locally.

## M6 initial scope — 27 December 2026

The first M6 issue was the Now Playing side panel showing the artwork/details/visualizer section while the **Lyrics** tab was selected. M6.0 has now been implemented: **Up next** retains its existing composition, while **Lyrics** hides the artwork, metadata, meter, and visualizer area. The user confirmed that the Lyrics panel displays correctly in the local browser after the JavaScript selector issue was corrected. The Settings header icon was also changed to a sliders-style SVG; Settings functionality was left unchanged. The user subsequently confirmed that all M6 implementation and browser acceptance testing is complete; see the M6 completion checkpoint below. See [`M6_PLAN.md`](M6_PLAN.md).

## M6 user-run browser checkpoint — 27 December 2026

- [x] M6.0 implementation synced to the local branch and the app loaded without the earlier JavaScript syntax error.
- [x] The Settings header icon renders as a sliders-style icon after the branch update.
- [x] User confirmed that the Lyrics panel layout works in the local browser.
- [ ] Verify Up next restoration, repeated tab switching, playback continuity, and queue/current-track preservation.
- [ ] Verify session restoration/reload, long/empty/timed lyrics, and track changes while Lyrics is selected.
- [ ] Complete laptop/desktop viewport coverage, iPad/tablet check, and accessibility/focus checks.

These earlier notes are historical checkpoints. The user later confirmed all M6 testing complete; remaining cross-milestone regression and release checks are reserved for M8.



## M6 completion checkpoint — 27 December 2026

- [x] User confirmed all M6 implementation and browser acceptance testing is complete.
- [x] Lyrics / Up next layout, playback behaviour, responsive checks, bulk track removal, and album removal accepted by user.

## M6.3 implementation checkpoint — bulk Library removal

- [x] Added Select songs mode to Library → Songs.
- [x] Added per-track checkboxes, selected-count feedback, Select all visible, Clear, and Remove selected.
- [x] Added a single confirmation that states the selected count and explains audio/playlist cleanup.
- [x] Bulk operation reuses the existing `removeTrack` path rather than creating a second deletion mechanism; each selected track retains the existing IndexedDB/blob/playlist cleanup behaviour.
- [x] Added a library-epoch guard so a restore/replacement while the confirmation is open aborts the operation.
- [ ] User confirmed M6 testing complete; detailed per-case evidence is not exhaustively recorded here.

### M6.3 — Bulk Library removal (new user-requested scope)

The user reported that removing several songs currently requires deleting them one by one, which is too time-consuming. Add a bulk-removal workflow to M6: multi-select tracks, Select All for the clearly defined visible set, selected-count feedback, and one confirmed Remove from Library action. Reuse the existing safe M5 removal implementation rather than introducing a second deletion path. Browser acceptance must cover cancellation, successful multi-track removal after reload, unaffected metadata/playlists/tracks, and failure consistency. See `M6_PLAN.md`.


### M6.4 — Album-level removal

Added album removal to Library → Albums. User subsequently confirmed that the bulk-removal and album-removal workflows were tested and behaved safely in the browser. Detailed per-case regression evidence is not recorded here. UI refinement: moved album removal out of the low-visibility cover hover action into an explicit album selector and Remove album button beside the sort control in Library → Albums. The action remains disabled until an album is chosen. It confirms the album name and track count, then reuses the existing `removeTrack` path for each track so the existing storage and playlist cleanup behaviour is retained. User confirmed the album-removal workflow was tested successfully.

## M5 completion checkpoint — 27 December 2026

The user confirmed M5 complete after the following local-browser checks:

- [x] Settings dialog opens and closes.
- [x] Playback speed works.
- [x] A–B loop works.
- [x] Legacy Sound button is absent from Now Playing.
- [x] Edit Info and Edit Cover work.
- [x] Remove from Library works.
- [x] Backup and restore are safe; library and metadata are preserved.
- [x] Laptop layout at 1920×1080 is safe.
- [x] Sleep Timer removed from the application at the user's request.
- [ ] EQ preset/slider persistence after reload was not treated as a meaningful acceptance requirement and is not a blocker.

M5 is accepted as **Completed**. Additional edge-case checks in `M5_PLAN.md` may remain useful as future regression coverage, but they are not blockers for this milestone.

## M5 starting audit

The current application already includes Edit info, Edit cover, and Remove from library. M5 is extending these existing paths rather than recreating them. The Sound tab has also been removed from Now Playing; Equalizer and playback controls now live in a dedicated Settings dialog. The Edit info dialog now exposes title, artist, album, genre, release date, composer, track number, and disc number. Original snapshots and the strict backup reader were extended additively; legacy four-field `origMeta` snapshots remain accepted. This is source implementation only until the browser edit/revert and backup/restore checks pass. See [`M5_PLAN.md`](M5_PLAN.md).

## M5 Settings information architecture update

- [x] Add a dedicated Settings entry in the desktop header.
- [x] Remove Sound from the Now Playing tabs; keep Up next and Lyrics focused on listening context.
- [x] Move Equalizer presets/bands and playback controls (speed and A–B loop) into Settings, grouped as Audio & Sound and Playback.
- [x] Remove Sleep Timer from the application after usability review; it is not part of the accepted M5 scope.
- [x] User verified Settings open/close, playback speed, A–B loop, and the 1920×1080 laptop layout.
- [ ] EQ persistence across reload was intentionally not treated as an M5 blocker.
- [x] Harden remove-from-library source handling so a failed IndexedDB delete restores the in-memory track and incomplete blob/playlist cleanup is surfaced to the user; browser verification remains pending.
- [x] Keep the live visualizer in Now Playing; moving its selector is not required for M5.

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

## M7 direction and working decisions

- M7 focuses on importing external playlist information, beginning with YouTube Music playlist URLs. It does not download or stream audio from YouTube; playback remains based on the user's local library.
- The intended workflow is to read playlist track metadata, match entries against the local library, create a Plainsong playlist, and clearly identify entries that cannot be matched. Duplicate entries, inaccessible/private playlists, and partial results require explicit handling in the M7 plan.
- The access method and any API/key requirements are not yet selected. M7 begins with a feasibility and terms-of-service review before implementation.
- M8 owns final regression QA, optimization, and release preparation.
- Phone-specific responsive refinement is deferred to a separate future enhancement; it is not an M7 blocker. Laptop/desktop remain primary, with tablet as a secondary target.

## Working decisions

- Keep local files as the primary music source. No SoundCloud/TIDAL/Qobuz streaming backend is planned.
- Catppuccin Mocha is the current dark visual identity, with Catppuccin Latte for light mode. Monochrome was an early reference for restrained layout, not the final visual identity or a code/backend dependency.
- Keep MusicBrainz and Cover Art Archive integration as future M4 work.
- Preserve the existing IndexedDB schema and backup format unless compatibility testing demonstrates a necessary change.
- M5 will first audit existing Edit info, Edit cover, and Remove from library flows before adding capabilities.
- Do not touch `main` or merge milestone branches without explicit authorization.
