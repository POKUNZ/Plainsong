# M6 — Playback Experience

**Branch:** `redesign/milestone-5-metadata-editor`  
**Primary targets:** laptop and desktop monitor; iPad/tablet as a secondary responsive check. Phone-specific refinement remains deferred unless a playback regression makes it necessary.

## M6.0 — Now Playing panel and tab-specific layout

- [ ] Keep the **Up next** tab's current listening context: Now Playing artwork/track details, live visualizer, and queue.
- [ ] When **Lyrics** is active, hide or collapse the Now Playing artwork/details and visualizer section so lyrics receive the available panel height.
- [ ] Ensure lyrics are not obscured, clipped, or pushed below an inaccessible scroll region by the visualizer/Now Playing section.
- [ ] Keep lyric scrolling usable and independent from the Up next queue.
- [ ] Switching between Up next and Lyrics must not break playback, queue state, or the selected track.
- [ ] Verify the panel at laptop/desktop sizes and a basic iPad/tablet viewport.
- [ ] Check empty lyrics, long lyrics, timed/scrolling lyrics, and track changes while Lyrics is selected.

## M6.1 — Playback behaviour regression

- [ ] Verify play/pause, seek, volume, mute, and playback speed.
- [ ] Verify previous/next, queue ordering, remove-from-queue, shuffle, and repeat.
- [ ] Verify A–B loop and sleep timer after their move into Settings.
- [ ] Verify visualizer modes (LED bars, Waveform, Spectrogram, Mirror, Off) and confirm they remain available in Up next.
- [ ] Verify keyboard shortcuts and ensure lyric-panel interactions do not trigger unintended playback shortcuts.
- [ ] Verify playback continues correctly when switching tabs, closing/reopening Now Playing, and changing tracks.

## M6.2 — Responsive and accessibility checks

- [ ] Check panel sizing, internal scrolling, and player controls at laptop and 1920×1080 desktop layouts.
- [ ] Perform a basic iPad/tablet layout and touch-interaction check.
- [ ] Check keyboard focus and Escape/close behaviour for the panel and tabs.
- [ ] Respect reduced-motion preferences for visualizer and lyric transitions.

## Evidence and acceptance

Record each browser check as **PASS**, **FAIL**, or **NOT TESTED**, with viewport and reproduction notes.

M6 is complete when the Now Playing panel presents the correct content for each tab, lyrics remain readable and scrollable without being displaced by unrelated content, and the core playback/queue controls continue to work across tab changes and supported target layouts. Source inspection alone is not a PASS.

## Out of scope

- Phone-specific layout polish, unless required to fix a playback regression.
- New streaming providers or changes to the local-first playback architecture.
