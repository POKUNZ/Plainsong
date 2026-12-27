# M7 — External Playlist Integration

**Branch:** `redesign/milestone-7-playlist-integration`  
**Base:** `redesign/milestone-6-playback-experience`  
**Status:** Planning  
**Primary target:** YouTube Music playlist URL import.  
**Product boundary:** Plainsong remains a local-first player. M7 imports playlist metadata only; it does not download, proxy, or stream YouTube audio.

## Goal

Let a user provide a YouTube Music playlist URL and turn its track list into a normal Plainsong playlist, using the user's existing local music library as the playback source.

## Intended user workflow

1. User opens the playlist-import flow and pastes a supported YouTube Music playlist URL.
2. Plainsong validates and normalizes the URL before attempting retrieval.
3. The integration retrieves playlist metadata (track title, artist, and useful playlist details where available).
4. Plainsong attempts to match each external entry against tracks already in the local library.
5. User reviews the match results before creating the local playlist.
6. Plainsong creates a local playlist containing matched tracks and clearly reports entries that could not be matched.

## Scope

- URL validation and supported playlist URL formats.
- Feasibility review and selection of a compliant, maintainable metadata-access method.
- Playlist metadata retrieval, including title and track title/artist where available.
- Matching against local library metadata without changing existing track metadata.
- Reviewable match results: matched, unmatched, ambiguous, and duplicate entries.
- Creation of a local Plainsong playlist from confirmed matches.
- Clear handling for private, deleted, unavailable, empty, or partially retrievable playlists.
- Loading, progress, empty, success, and error states.
- No destructive changes to existing tracks, playlists, metadata, or IndexedDB records.

## Explicitly out of scope

- Downloading or extracting audio from YouTube / YouTube Music.
- Playing YouTube streams inside Plainsong.
- Account login, private playlist access, or handling user cookies unless a later security and policy review explicitly approves a design.
- Automatic modification of local track metadata to force a match.
- Phone-specific responsive redesign; this remains a separate future enhancement.
- Final whole-application regression and release sign-off, which belong to M8.

## M7 phases

### M7.0 — Feasibility and access-method decision

- [ ] Inspect current playlist data model and playlist creation path.
- [ ] Review official YouTube Data API capabilities, quota/key requirements, and applicable terms.
- [ ] Evaluate whether public YouTube Music playlist URLs can be supported reliably without unofficial scraping or credential collection.
- [ ] Record the selected access method, limitations, and user-facing setup requirements.
- [ ] Stop and revise scope if the only viable method depends on fragile scraping, private credentials, or policy-incompatible access.

### M7.1 — Import flow and URL validation

- [ ] Add an entry point for importing an external playlist.
- [ ] Accept and validate supported YouTube Music playlist URLs.
- [ ] Reject malformed and unsupported URLs with actionable messages.
- [ ] Keep network access isolated from local playback and library storage.

### M7.2 — Playlist metadata retrieval

- [ ] Retrieve playlist title and track metadata through the approved access method.
- [ ] Handle pagination and partial results where supported.
- [ ] Handle unavailable, private, deleted, empty, and rate-limited playlists.
- [ ] Do not retrieve or store audio data.

### M7.3 — Local library matching and review

- [ ] Match external entries against local title and artist metadata.
- [ ] Distinguish exact/strong matches, ambiguous matches, and unmatched entries.
- [ ] Detect duplicate external entries and define whether they are preserved or collapsed; make the behaviour visible.
- [ ] Let the user review the proposed local playlist before committing.
- [ ] Do not silently rewrite local metadata.

### M7.4 — Local playlist creation

- [ ] Create a Plainsong playlist using the existing playlist model and persistence path.
- [ ] Add only user-confirmed local matches.
- [ ] Report matched, unmatched, and duplicate counts.
- [ ] Preserve existing playlists and library records.

### M7.5 — M7 acceptance testing

- [ ] Valid public playlist URL imports successfully.
- [ ] Malformed and unsupported URLs are rejected safely.
- [ ] Unavailable/private/deleted playlist states are clear and non-destructive.
- [ ] Partial retrieval and pagination behave predictably.
- [ ] Exact, ambiguous, unmatched, and duplicate entries are represented correctly.
- [ ] User cancellation creates no playlist and changes no library data.
- [ ] Successful import creates a usable local playlist that survives reload.
- [ ] Existing playlists, track metadata, audio blobs, and backup/restore remain unaffected.
- [ ] Network failure and rate limiting produce recoverable errors.

## Technical constraints

- Preserve the current vanilla HTML/CSS/JavaScript architecture unless feasibility evidence justifies a narrowly scoped alternative.
- Reuse existing playlist creation and persistence functions; do not create a parallel playlist storage system.
- Keep imported external metadata separate from local track records.
- Treat remote playlist data as untrusted input; validate fields and avoid injecting remote strings as HTML.
- Do not embed API secrets in committed client-side source. If an API key is required, document its exposure and restriction model before asking the user to configure one.
- No changes to `main` or merges without explicit approval.

## Decisions still required

The access method is intentionally undecided. The first task is a feasibility review of official API support and its practical limitations. Do not implement scraping or request YouTube account credentials as a shortcut.

## Handoff to M8

M7 completion means the external playlist import feature passes its own acceptance tests. M8 remains responsible for cross-milestone regression, optimization, accessibility and responsive review within the agreed device scope, documentation cleanup, and release preparation.
