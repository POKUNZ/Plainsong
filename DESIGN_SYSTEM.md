# Plainsong redesign — design system

**Milestone:** M1 — visual identity and reusable design system  
**Current visual identity:** Catppuccin Mocha (dark) / Catppuccin Latte (light)  
**Status:** M1 accepted; Catppuccin theme tokens are implemented on the M6 branch and awaiting user browser verification.

## Design intent

Plainsong is a personal music library first. The interface should make a collection of albums, tracks, artwork, metadata, and playlists feel like one coherent space—not imitate a streaming catalogue or add decoration for its own sake.

The redesign keeps the useful behaviour already present in the inherited application and changes the way the experience is organized and presented. Work is incremental: audit existing behaviour, preserve what works, improve disconnected areas, and verify each milestone before moving on.

## Visual identity — Catppuccin

The application uses the official Catppuccin palette family:

- **Mocha** is the dark theme and primary visual identity.
- **Latte** is the coordinated light theme.
- **Mauve** (#cba6f7 in Mocha) is the default interactive accent.
- Semantic colors such as green, yellow, and red use Catppuccin's pastel tones.
- Album artwork remains a major source of color; surfaces and controls stay restrained.

Core Mocha references:

| Role | Token | Hex |
| --- | --- | --- |
| Base | --bg | #1e1e2e |
| Mantle | --panel | #181825 |
| Surface 0 | --raise | #313244 |
| Surface 1 | --line | #45475a |
| Text | --fg | #cdd6f4 |
| Subtext 0 | --dim | #a6adc8 |
| Mauve | --accent | #cba6f7 |
| Green | --led-g | #a6e3a1 |
| Yellow | --led-y | #f9e2af |
| Red | --led-r | #f38ba8 |

## Interaction and layout principles

- **Collection before catalogue.** Keep the user's own library, albums, playlists, and playback context central.
- **Readable hierarchy.** Track title, artist, album, and playback state should be easy to scan; secondary metadata stays quieter.
- **Purposeful controls.** Buttons need clear hover, focus, active, and disabled states.
- **Quiet surfaces.** Use surface contrast and borders before relying on heavy shadows or gradients.
- **Responsive by design.** Preserve the desktop workspace while allowing the queue/player and navigation to adapt to narrower screens.
- **No feature regression.** Visual changes must not alter IndexedDB, backup data, playback state, metadata, playlist logic, or external-service behaviour.
- **Reduced motion.** Keep transitions short and respect prefers-reduced-motion.

## Token contract

The existing application consumes these semantic CSS properties. Keep their names stable because JavaScript reads or writes some of them:

| Existing token | Purpose |
| --- | --- |
| --bg | Main application background |
| --panel | Sidebar and secondary panel surface |
| --raise | Elevated cards, inputs, and controls |
| --line | Borders and separators |
| --fg | Primary text |
| --dim | Secondary text |
| --accent | Main interactive accent |
| --accent-text | Accent foreground for icons/text |
| --on-accent | Text placed on the accent surface |
| --hover | Hover surface |
| --sel | Selected/active surface |
| --led-g, --led-y, --led-r, --led-off | Visualizer colors |
| --shadow | Shared elevation shadow |
| --f-display, --f-body, --f-mono | Typography roles |
| --side-w, --np-w, --bar-h | Existing layout dimensions |

JavaScript in main/index.html reads LED and accent properties for the visualizer and custom color settings. The Colors settings code writes/removes --accent, --accent-text, --on-accent, --sel, and LED properties, and reads --bg, --panel, and --raise to validate contrast. Do not rename or repurpose these properties.

## Theme behaviour

- With no saved theme choice, start in Catppuccin Mocha.
- An explicit user choice of Light selects Catppuccin Latte and is saved in this browser.
- An explicit user choice of Dark selects Mocha.
- An explicit user choice of Light selects Latte.
- Keep custom accent and LED colors browser-local as currently implemented.
- Resetting custom colors must return to the active Catppuccin palette defaults.

## Existing implementation constraints

- Vanilla HTML, CSS, and JavaScript; no CSS framework or runtime theme dependency.
- Keep current font families: Bricolage Grotesque, Instrument Sans, and IBM Plex Mono.
- Preserve existing responsive breakpoints and reduced-motion handling until deliberately reviewed.
- Preserve the existing IndexedDB schema, backup format, and playback logic.

## Acceptance notes

M1 is recorded as completed based on the accepted redesign work and observed desktop checks. The Catppuccin palette refresh is a visual refinement on the active M6 branch; it does not reopen completed feature milestones. The final visual regression and broader responsive checks remain part of M7.
