# Plainsong fork audit

**Audit branch:** `redesign/milestone-0-audit`  
**Scope:** repository structure, current application source, project ledger, backup specification, and test documentation.  
**Status:** initial static audit; this is not a fresh runtime test or release certification.

## Executive summary

The current Plainsong application is a single-page, browser-based local music library and player. It is built with vanilla HTML, CSS, and JavaScript. The app has meaningful existing functionality and a substantial browser-test harness. The redesign should preserve the current data model and verified behaviours unless a deliberate migration is designed and tested.

The fork's intended direction is a local-first redesign with a cleaner, album-focused interface inspired by modern music clients. It is not a plan to replace local playback with a streaming backend.

## Repository map

| Path | Role |
| --- | --- |
| `README.md` | Fork overview, setup, roadmap, attribution and licensing caveat |
| `AUDIT.md` | Initial static audit and verification reconciliation |
| `progress.md` | Short legacy project phase summary |
| `REDESIGN_PROGRESS.md` | Status of the new fork redesign milestones |
| `main/index.html` | Current application markup and JavaScript |
| `main/style.css` | Current application styling and responsive layout |
| `main/BACKUP_FORMAT.md` | Backup archive format and compatibility rules |
| `main/PLAINSONG_LEDGER.md` | Detailed historical phase ledger and engineering constraints |
| `main/tests/` | Browser test suites, Python helpers, mutation tools and evidence records |
| `main/tests/evidence-p7/` | Phase 7 candidate evidence index and supporting records |

The application source is currently concentrated in `main/index.html` and `main/style.css`. The existing application has no frontend build step or runtime package installation requirement. The test harness has separate development dependencies and instructions in `main/tests/README.md`.

## Current implementation observed in source

| Area | Finding |
| --- | --- |
| Application stack | Vanilla HTML, CSS and JavaScript |
| Persistence | IndexedDB stores tracks, playlists, blobs and key/value data; localStorage is used for browser preferences |
| Local audio | File import, browser-side audio playback, queue and player controls |
| Metadata | Local tag reading includes ID3 parsing and filename fallback; metadata editing exists |
| Cover art | Embedded/custom artwork handling exists |
| Library | Search, sorting/filtering, likes, ratings and playlists |
| Smart playlists | Rule evaluation and queued playlist write helpers are present |
| Audio visualization | Shared analyser/canvas visualizer system and selectable modes are present |
| Online discovery | Audius and Internet Archive search/playback paths are present |
| Lyrics | LRCLIB lookup paths are present |
| Backup/restore | ZIP backup and validated restore flow are documented in `BACKUP_FORMAT.md` and represented in the test harness |
| External metadata enrichment | MusicBrainz and Cover Art Archive integration were not found in the inspected application source |
| Document Picture-in-Picture | No implementation identifiers or matching code paths were found in the inspected `main/index.html` |

The MusicBrainz and Cover Art Archive ideas belong in a future milestone. They must not be described as existing features until implemented and tested.

## Phase and verification reconciliation

The upstream root `progress.md` describes Phase 8 (Document Picture-in-Picture) as completed. However, the detailed ledger still contains pre-promotion Phase 7 wording and says Phase 8 was not started; the P7 promotion receipt explicitly records `not_done_by_this_step: no ... Phase 8`; and a code search of the current upstream `main` branch found no `documentPictureInPicture` or `requestWindow` implementation identifier. The Phase 8 claim is therefore contradictory and is **not accepted as verified** by this fork. The fork's root `progress.md` remains corrected to mark Phase 8 as NOT IMPLEMENTED / NOT VERIFIED pending direct source and evidence reconciliation.

### P7 promotion evidence discovered after the initial audit

Upstream published `main/tests/evidence-p7-post-promotion/P7-PROMOTION-RECEIPT.json` and an external SHA-256 record. The receipt states that `plainsong-checkpoint-p7.zip` is a byte-for-byte copy of `plainsong-checkpoint-p7-c1.zip`, with SHA-256 `165d32ceaaddb605b119443667c4d404df49ebdae08f82da27dd766a26a91b6e` and size 29,166,161 bytes. It records the fresh-extract fourteen-suite matrix as 4,008/4,011 checks, with exactly three obsolete historical failures and wrapper exit code 0. It also records the earlier P7 gates (full suite 162/162, classifier 109/109, unified mutation 81/81).

The receipt supersedes the pre-promotion wording in the archived candidate's ledger/progress/README. Its caveats must travel with the result: the packaged matrix2 validator returned `validation_rc=1` and was externally adjudicated as a timing/name bookkeeping false alarm; an earlier matrix invocation was aborted by VM restart and was not counted; and the three legacy failures are intentionally retained. The fork did not run these tests and must describe them as **upstream-reported evidence**, not its own verification.

The exact 29,166,161-byte checkpoint ZIP is not present in the upstream Git tree's evidence directory, and the repository Releases endpoint returned no release assets. The evidence records are present, but the binary checkpoint itself has not been obtained in this audit. The upstream and fork `main/` directory tree SHA is identical (`fc102e3c8dac109584a8c4641ff9462164844590`), which establishes that the tracked application directory contents currently match; it does not substitute for independently validating the external ZIP.

The test documentation records three known obsolete failures in original legacy suites: original Phase 2B, original Phase 1, and original Phase 2A. The P7 receipt describes their exact observed outcomes and they must remain explicitly documented; do not weaken or silently rewrite the original tests.

## Test harness and required release gate

The test tree includes suites for:

- baseline player behaviour;
- backup, strict archive validation, restore and round trips;
- song metadata editing and custom cover artwork;
- ratings and library sorting/filtering;
- smart playlists;
- custom accent and LED colours;
- visualizer modes and lifecycle invariants;
- mutation runners and classifier controls for selected phases.

The documented matrix is `main/tests/run_matrix.sh`. It runs fourteen suites sequentially, with each suite having a 3,000-second timeout. It can generate substantial temporary data (the test README notes up to roughly 900 MB per suite). It requires Node.js, Playwright, Chrome/Chromium, Python 3, curl, GNU timeout and optionally unzip.

**The next required verification is not a generic run against whatever happens to be on the branch.** The project ledger and Phase 7 evidence instructions require one fresh extraction of the exact, preserved `plainsong-checkpoint-p7-c1.zip` candidate, followed by the default fourteen-suite matrix. No repackaging or edits may occur after that candidate is preserved. The three expected original-suite failures must remain exact, with no unexpected failures. The Phase 7 evidence README says that candidate archive and its external packaging identity are not included in this repository evidence directory; the archive must first be made available and its identity verified.

This GitHub-connected audit session can inspect repository text, but it does not provide a local checkout, a shell environment with the required test dependencies, or the missing external candidate archive. **The matrix has not been run here.** Existing evidence records are historical evidence for their stated candidate bytes, not proof that the current branch was freshly tested.

## Data and compatibility constraints

Before changing storage, metadata, playlists or backup behaviour:

1. Preserve the existing IndexedDB store layout unless a migration is required and explicitly tested.
2. Treat additive track fields as schema changes that must be supported by the strict backup reader and `BACKUP_FORMAT.md`.
3. Keep track writes on the existing per-track write queue and playlist writes on the existing guarded playlist helpers.
4. Keep library-epoch protections around delete/restore continuations.
5. Preserve smart-playlist rules as declarative data; do not persist computed membership as the source of truth.
6. Preserve the backup allow-list and its security boundaries unless a change is justified and tested.
7. Do not put secrets or account tokens into backups.
8. Keep audio processing local-only unless a separate, explicit architecture and privacy review changes that decision.

## Licensing and attribution

No license file was found at the inspected repository root or in the inspected upstream project root. This is not a legal determination about ownership. Until permission and licensing are clarified with the original rights holder, do not claim that the fork is cleared for unrestricted redistribution, relicensing, or binary release. Keep attribution to Schmovement and clearly identify this repository as an independent fork.

## Audit exit criteria

- [x] Identify the current application stack and entry points.
- [x] Identify persistence, local audio, discovery and metadata paths.
- [x] Inspect the backup format and detailed project ledger.
- [x] Locate test suites and their documented run requirements.
- [x] Record the Phase 7 / Phase 8 status conflict and correct the fork's short summary.
- [ ] Obtain and verify the exact preserved Phase 7 candidate archive and its external identity record.
- [ ] Run the default fourteen-suite matrix from a fresh extract of that exact candidate; preserve all raw evidence.
- [ ] Reconcile the Phase 7 candidate with the project owner before any promotion.
- [ ] Clarify licensing/redistribution permission before release planning.
- [ ] Decide whether to preserve the single-page architecture or modularize it during redesign.

**Conclusion:** initial static audit complete. Milestone 0 remains open pending the exact Phase 7 archive and fresh-extract runtime verification, plus the project-owner decisions above.
