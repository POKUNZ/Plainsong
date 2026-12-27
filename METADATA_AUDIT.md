# M4 Metadata Reader — Source Audit

**Branch reviewed:** `redesign/qa-fixes`  
**Scope:** source review of `main/metadata-reader.js`, the legacy MP3 ID3 reader in `main/index.html`, and `main/tests/metadata-reader.test.html`.  
**Verification boundary:** this document records source changes and generated fixture coverage. The expanded fixtures have not yet been run in Chromium and do not replace the pending ego-browser remediation QA.

## Current implementation

- MP3 ID3v2/ID3v1 parsing remains in the inline application code in `main/index.html`.
- The separate `metadata-reader.js` module handles FLAC Vorbis Comments and PICTURE blocks, Ogg Vorbis/Opus comments, and selected MP4/M4A `ilst` atoms.
- MP3 TXXX lyrics descriptions `USLT` and `LYRICS` are decoded through a dedicated helper.
- MP4/M4A text atoms support the common UTF-8 path and declared UTF-16BE text payloads.
- Metadata parsing is intentionally non-fatal; malformed or unsupported metadata should not prevent the application from handling the audio file.
- Reads are bounded: FLAC scans up to 16 MiB, Ogg up to 4 MiB, and MP4 scans a 2 MiB head plus a tail window when needed.

## Findings and implementation status

### AUDIT-META-01 — MP3 TXXX-described USLT lyrics

**Status:** Implemented in source; browser verification pending.

The ID3v2 reader delegates TXXX frame decoding to a helper that accepts only `USLT` or `LYRICS` descriptions, respects the frame's text encoding and terminator width, and ignores unrelated user-defined text. Ordinary `USLT` / `ULT` frame handling remains unchanged.

**Fixture coverage:** UTF-8 TXXX lyrics, UTF-16 TXXX lyrics, and a negative unrelated-description fixture. The helper fixtures are included in `main/tests/metadata-reader.test.html`; the Now Playing Lyrics panel still needs end-to-end verification.

### AUDIT-META-02 — MP4/M4A atom coverage and text encoding

**Status:** Partially addressed in source; browser verification pending.

The parser extracts title, artist, album, lyrics, track, cover art, genre (`©gen`), release date (`©day`), composer (`©wrt`), and disc number (`disk`). The import record preserves genre, date, composer, and disc. Album artist is still mapped to the artist field; compilation metadata and a distinct album-artist field are not yet supported.

MP4 text extraction now checks the data atom's type indicator and decodes declared UTF-16BE text atoms, while retaining the UTF-8 path for the common text type. Other legacy encodings and unusual atom conventions remain outside the current test coverage.

**Fixture coverage:** the generated M4A fixture checks UTF-16BE title text plus genre, date, composer, and disc extraction. Malformed atom lengths are also covered by a non-throwing fixture.

### AUDIT-META-03 — Ogg packet assembly and scan limits

**Status:** A multi-page continuation fixture has been added; browser verification pending.

The reader accumulates packets across Ogg pages and lacing segments, but currently scans only the first 4 MiB and does not explicitly validate page sequence, stream serial, or continuation flags.

**Fixture coverage:** a generated OpusTags packet split across two pages now checks that metadata is recovered after packet continuation. Further tests are still recommended for multi-segment lacing with repeated 255-byte segments, truncated pages, chained streams, and comments beyond the configured scan window.

### AUDIT-META-04 — FLAC picture blocks and fixed scan ceiling

**Status:** Basic picture extraction fixture added; browser verification pending. The 16 MiB scan-boundary risk remains open.

The FLAC reader scans at most the first 16 MiB. Very large leading metadata blocks or artwork could push the Vorbis Comment block beyond that boundary. The PICTURE parser currently accepts the first image payload larger than 100 bytes without checking image dimensions or enforcing a separate configurable artwork budget.

**Fixture coverage:** a generated PICTURE block checks MIME preservation and extraction of the image payload. This is a functional fixture, not a stress test of artwork near the 16 MiB scan ceiling.

**Recommended follow-up:** consider block-aware bounded reads and explicit artwork byte/dimension limits before decoding or persisting cover art. Add a large-artwork and near-limit fixture before changing those limits.

### AUDIT-META-05 — MP4/M4A text atom decoding

**Status:** UTF-16BE support implemented in source; browser verification pending.

Previously, all MP4 text payloads were decoded as UTF-8 regardless of the data atom's type indicator. The parser now handles the declared UTF-16BE type and retains UTF-8 decoding for the common type. Other declared text types and unusual legacy encodings need evidence from real files before adding more decoding paths.

## Current generated fixture coverage

The offline test page now contains ten checks:

1. FLAC Vorbis Comments.
2. Ogg Opus comments.
3. Ogg OpusTags packet continued across two pages.
4. FLAC PICTURE block extraction and MIME.
5. MP4/M4A atoms, including UTF-16BE title and descriptive fields.
6. TXXX USLT lyrics in UTF-8.
7. TXXX USLT lyrics in UTF-16.
8. Ignore unrelated TXXX descriptions.
9. Unsupported input returns empty metadata.
10. Malformed MP4 atom returns safely.

These are source-level fixture additions only until the page is run in Chromium. The earlier four-test browser result remains historical evidence for the earlier fixture set; it does not validate these six additional or expanded cases.

The legacy ID3 parser is still private to the inline application script, so the TXXX helper itself is unit-tested here while full MP3 import and Now Playing display require end-to-end browser verification.

## Recommended next steps

1. Run all ten generated checks in Chromium.
2. Re-run the seven real-file metadata checks and confirm the added M4A fields survive import and backup/restore.
3. Verify TXXX lyrics through the actual MP3 import path and Now Playing Lyrics panel.
4. Add further Ogg lacing/truncation fixtures and FLAC artwork boundary tests.
5. Design a compliant MusicBrainz request path with a meaningful User-Agent and rate limiting.
6. Implement MusicBrainz recording/release matching and Cover Art Archive lookup with reviewable candidates.
7. Add local metadata lookup caching only after backup/restore compatibility is verified.

## Scope boundary

No MusicBrainz or Cover Art Archive network integration has been added. The BUG-01 through BUG-05 browser remediation work remains on this branch and still requires the separate ego-browser re-test. Do not mark those bugs or the new metadata fixtures as browser-verified based on this source audit.
