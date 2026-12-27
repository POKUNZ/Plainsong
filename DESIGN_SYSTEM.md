# Plainsong redesign — design system

**Milestone:** M1 — visual identity and reusable design system  
**Branch:** `redesign/milestone-1-design-system`  
**Status:** specification in progress; application CSS has not yet been changed.

## Design intent

Plainsong should feel like a focused personal music library, not a streaming catalogue. The visual direction takes cues from Monochrome's restrained, dark, album-led presentation without copying its implementation, branding, or service model.

- **Quiet, monochrome foundation.** Use neutral surfaces and typography; let album artwork provide most of the color.
- **Clear hierarchy.** Make artist, album, track title, and playback state easy to scan. Keep secondary metadata subdued.
- **Library first.** Navigation, collection browsing, playlists, and the persistent player remain the primary structure.
- **Purposeful controls.** Use consistent hit areas, clear hover/focus/active states, and accessible contrast.
- **Responsive by design.** Preserve the desktop three-column workspace while allowing the queue/player and navigation to collapse sensibly on narrower screens.
- **No feature regression.** M1 is a presentation layer milestone. It must not alter IndexedDB, backup data, playback state, metadata, playlist logic, or external-service behaviour.

## Visual rules

1. Prefer near-black, charcoal, graphite, and off-white over saturated surfaces.
2. Keep one restrained accent for selection and important actions. Album art remains the dominant source of color.
3. Use subtle borders and surface contrast instead of stacking heavy shadows.
4. Use consistent corner radii; reserve pill shapes for compact chips and truly circular icon controls.
5. Use display typography only for prominent headings and the wordmark. Use the body face for controls and content, and monospace for time, technical readouts, and compact metadata.
6. Motion should be short and functional. Respect `prefers-reduced-motion`.
7. Focus indicators must remain visible and must not depend on hover.

## Token contract

The existing application already consumes these semantic CSS properties. Keep their names stable because JavaScript reads or writes some of them (especially the accent and LED roles):

| Existing token | Purpose |
| --- | --- |
| `--bg` | Main application background |
| `--panel` | Sidebar and secondary panel surface |
| `--raise` | Elevated cards, inputs, and controls |
| `--line` | Borders and separators |
| `--fg` | Primary text |
| `--dim` | Secondary text |
| `--accent` | Main interactive accent |
| `--accent-text` | Accent foreground for icons/text |
| `--on-accent` | Text placed on the accent surface |
| `--hover` | Hover surface |
| `--sel` | Selected/active surface |
| `--led-g`, `--led-y`, `--led-r`, `--led-off` | Visualizer colors |
| `--shadow` | Shared elevation shadow |
| `--f-display`, `--f-body`, `--f-mono` | Typography roles |
| `--side-w`, `--np-w`, `--bar-h` | Existing layout dimensions |

JavaScript in `main/index.html` reads `--led-g`, `--led-y`, `--led-r`, `--led-off`, and `--accent` for the visualizer. The Colors settings code writes/removes `--accent`, `--accent-text`, `--on-accent`, `--sel`, and LED properties, and reads `--bg`, `--panel`, and `--raise` to validate contrast. Do not rename or repurpose these properties.

M1 may add a second layer of reusable tokens for spacing, radii, type scale, and motion, but component styles should consume semantic tokens rather than hard-coded colors.

## Existing implementation constraints

- The app is a single-page vanilla HTML/CSS/JavaScript application.
- `main/style.css` contains the current theme, layout, and component styling.
- `main/index.html` contains the application markup and JavaScript.
- Existing theme support includes light/dark preferences and custom accent/LED colors.
- Keep current font families initially: Bricolage Grotesque, Instrument Sans, and IBM Plex Mono. Revisit font loading only if there is a concrete performance or licensing reason.
- Preserve all existing responsive breakpoints and reduced-motion handling until each is deliberately reviewed.
- Do not introduce a CSS framework, build step, or runtime dependency for a visual refresh.

## M1 implementation checklist

- [ ] Establish the neutral dark palette and a coherent light-theme counterpart.
- [ ] Normalize spacing, radius, typography, border, elevation, and motion tokens.
- [ ] Map existing semantic properties to the new token layer without breaking JavaScript consumers.
- [ ] Apply tokens to shared primitives: buttons, icon buttons, inputs, chips, cards, dialogs, and focus states.
- [ ] Check desktop, tablet, and narrow-screen layouts.
- [ ] Verify custom accent/LED settings still apply and reset correctly.
- [ ] Capture before/after screenshots and record any intentionally deferred component work.
- [ ] Run targeted visual and interaction regression checks before marking M1 complete.

## Out of scope for M1

- Rebuilding the navigation or page composition (M2).
- Reworking library grids, album shelves, and track rows (M3).
- Adding MusicBrainz or Cover Art Archive integration (M4).
- Changing metadata, IndexedDB, backup, playlists, or playback logic.
- Adding streaming-provider APIs or replacing local-file playback.
