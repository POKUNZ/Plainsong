# M4 Metadata Reader — Source Audit

**Branch reviewed:** `redesign/qa-fixes`  
**Scope:** read-only source review of `main/metadata-reader.js`, the legacy MP3 ID3 reader in `main/index.html`, and `main/tests/metadata-reader.test.html`.  
**Important:** this is a static source audit. It is not a new browser run and does not replace the pending ego-browser remediation QA.

## Current implementation

- MP3 ID3v2/ID3v1 parsing remains in the inline application code in `main/index.html`.
- The separate `metadata-reader.js` module handles FLAC Vorbis Comments and PICTURE blocks, Ogg Vorbis/Opus comments, and selected MP4/M4A `ilst` atoms.
- Metadata parsing is intentionally non-fatal; import should still be able to proceed when tags are malformed.
- Reads are bounded: FLAC scans up to 16 MiB, Ogg up to 4 MiB, and MP4 scans a 2 MiB head plus a tail window when needed.

## Findings

### AUDIT-META-01 — MP3 TXXX-described USLT lyrics are not supported

**Status:** Confirmed by source inspection; matches the first QA report.

The ID3 parser handles `USLT` / `ULT` frames but has no `TXXX` branch. Some encoders place a lyrics payload in a user-defined text frame (`TXXX`) whose description is `USLT`. Such files will not populate `out.lyrics` even though ordinary `USLT` frames work.

**Recommended fix:** parse TXXX's encoded description and value using the frame's text encoding and null-terminator width; when the description (case-insensitive) is `USLT` or `LYRICS`, use its value as lyrics. Do not treat arbitrary TXXX values as lyrics.

**Required test:** synthetic ID3v2 fixtures for UTF-8 and UTF-16 descriptions, plus an ordinary USLT control fixture. Verify the lyrics survive import and display in the Now Playing Lyrics panel.

### AUDIT-META-02 — MP4/M4A atom coverage is intentionally narrow

**Status:** Partially addressed in source; browser verification pending.

The parser now extracts genre (`©gen`), release date (`©day`), composer (`©wrt`), and disc number (`disk`) in addition to title, artist, album, track number, cover art, and lyrics. Album artist is still mapped to the artist field; compilation metadata is not yet supported. The import record now preserves the four added descriptive fields for later display/editing.

**Implemented:** added `©gen`, `©day`, `©wrt`, and `disk` extraction plus generated fixture expectations. The import record preserves genre, date, composer, and disc. Compilation metadata and a distinct album-artist field remain future work. Keep embedded source values separate from any future MusicBrainz-enriched values.

### AUDIT-META-03 — Ogg packet assembly and scan limits need edge-case tests

**Status:** Risk identified by source inspection; not established as a user-visible failure.

The reader assembles Ogg packets across lacing segments and pages, but currently scans only the first 4 MiB and does not explicitly validate page sequence/stream serial or continuation flags. Typical comment headers occur early, but malformed or unusual files should be covered by fixtures.

**Recommended tests:** packet spanning multiple pages, lacing value 255 continuation, truncated page, chained streams, and comments beyond the configured scan window. Ensure malformed data returns partial metadata or an empty object without throwing.

### AUDIT-META-04 — FLAC metadata scan has a fixed 16 MiB ceiling

**Status:** Risk identified by source inspection; not established as a failure.

The FLAC reader reads at most the first 16 MiB. Very large leading metadata blocks or artwork could push the Vorbis Comment block beyond that boundary. The PICTURE parser also accepts the first image payload larger than 100 bytes without checking image dimensions or a configurable artwork budget.

**Recommended fix:** use block-aware bounded reads and impose explicit artwork size/dimension limits before decoding or persisting cover art. Add a large-artwork fixture and a comment-block-near-limit fixture.

### AUDIT-META-05 — MP4/M4A atom decoding assumes UTF-8 text payloads

**Status:** Risk identified by source inspection.

The MP4 text atoms are decoded with UTF-8 regardless of the data atom's type indicator. This is suitable for common UTF-8/UTF-8-compatible tags but may not decode all legacy or unusual encodings correctly.

**Recommended tests:** standard UTF-8 data atoms, UTF-16 or other declared text types if encountered in supported files, multiple data atoms, and malformed atom lengths.

## Test coverage gap

The current `metadata-reader.test.html` contains four generated smoke checks: FLAC comments, Ogg Opus comments, MP4/M4A atoms, and unsupported input. It does not directly test the legacy MP3 ID3 parser because that parser is currently private to the inline application script.

Add a dedicated ID3 fixture test path before expanding metadata formats. Prefer extracting the ID3 parser into a small testable module only if that can be done without destabilizing the existing application script and import flow.

## Recommended order

1. Add ID3 TXXX/USLT regression fixtures and fix the confirmed lyrics gap.
2. Extend MP4 atom coverage (genre, date, composer, disc) with fixtures and a documented field mapping.
3. Add Ogg multi-page/continuation and malformed-container fixtures.
4. Add FLAC large-artwork and boundary fixtures; enforce safe artwork budgets.
5. Re-run the existing four smoke tests and the seven real-file checks in a browser.
6. Verify imported metadata and embedded lyrics in the actual library and Now Playing UI.

## Scope boundary

No application source code was changed as part of this audit. The BUG-01 through BUG-05 browser remediation work remains on this branch and still requires the separate ego-browser re-test. Do not mark any of those bugs resolved based on this document.
