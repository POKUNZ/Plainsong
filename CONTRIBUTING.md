# Contributing to Plainsong

Thanks for your interest in Plainsong. This repository is an independently maintained fork of [Schmovement/Plainsong](https://github.com/Schmovement/Plainsong), developed separately by [POKUNZ](https://github.com/POKUNZ).

Please read this guide before opening an issue or proposing a change.

## Ways to contribute

You can help by:

- Reporting reproducible bugs.
- Suggesting improvements or new features.
- Improving documentation.
- Testing changes and reporting results.
- Reviewing an existing issue or proposed change.

Please search existing issues and discussions before opening a duplicate report.

## Bug reports

A useful bug report should include:

- A clear, descriptive title.
- The browser and operating system used.
- The branch or version tested.
- Steps to reproduce the problem.
- What you expected to happen and what actually happened.
- Screenshots, console errors, or a small test file when they help explain the issue.

Do not attach copyrighted music or other private material unless you have the rights to share it. Prefer synthetic or freely distributable test fixtures.

## Feature suggestions

Explain the problem the suggestion solves, the expected user experience, and any relevant trade-offs. Keep the project's local-first purpose in mind: a feature should not make an external service or account mandatory unless that direction has been discussed first.

## Development setup

The current application is a static browser application. For a basic local run:

1. Clone the repository.
2. Open a terminal in the `main/` directory.
3. Start a local HTTP server:

   ```bash
   python3 -m http.server 8000
   ```

4. Open [http://localhost:8000](http://localhost:8000) in a modern browser.

The current source does not require a Node.js build step. Some development tests may have additional requirements; follow the instructions documented alongside the relevant test suite.

## Branches and changes

- Do not commit directly to `main`.
- Keep proposed work focused; avoid mixing unrelated fixes in one change.
- Use a descriptive branch name, such as `fix/import-validation` or `docs/setup-guide`.
- Check the target branch and its current progress notes before making changes.
- Do not rewrite shared branch history or force-push without maintainer approval.
- Do not remove existing tests or evidence merely to make a test run pass.

For the ongoing redesign, milestone and QA branches are used to keep experimental work separate from the baseline branch. Check the relevant branch README and progress documents before contributing there.

## Code and documentation expectations

- Preserve the existing lightweight HTML, CSS, and JavaScript architecture unless a larger change has been discussed.
- Keep code readable and consistent with nearby patterns.
- Avoid adding dependencies without explaining why they are needed.
- Keep user data local by default and explain clearly whenever a change sends data to an external service.
- Update relevant documentation when behaviour, setup, or project status changes.
- Add or update tests for behavioural changes where practical.
- Never claim a bug is fixed until the relevant behaviour has been tested.

## Testing

Before proposing a change:

1. Run the relevant existing tests, where available.
2. Open the application in a browser and verify the affected workflow.
3. Check the browser console for new errors.
4. Test relevant responsive layouts if the change affects the interface.
5. Record tests that could not be run and explain why.

For UI changes, include screenshots or a short recording when useful. Distinguish clearly between automated checks, static inspection, and real-browser verification.

## Pull requests

A pull request should include:

- A concise explanation of the problem and solution.
- The branch or commit it is based on.
- A list of important files or behaviours changed.
- Tests performed and their results.
- Screenshots for visible UI changes.
- Known limitations or follow-up work.

Keep pull requests focused and be prepared to revise them after review. A pull request is not considered accepted until a maintainer has reviewed and merged it.

## Project identity and attribution

This is an independent fork, not the official upstream repository. Do not present it as an official Schmovement release or imply that the upstream author endorses every change made here.

Preserve existing copyright notices and attribution. Do not remove or replace upstream credits.

## Contribution and licensing note

The original author has granted permission for this fork to be independently developed, modified, and published. That permission should not be interpreted as a blanket open-source license or as confirmation that every third-party contribution may be relicensed or redistributed under arbitrary terms.

Until contribution and licensing terms for third-party code are explicitly clarified, please limit unsolicited contributions to bug reports, feature discussions, testing feedback, and documentation suggestions. Contact the repository maintainer before submitting code intended for inclusion in a public release.

Do not submit code, assets, or documentation that you do not have the right to contribute. By proposing a contribution, you confirm that you have the right to share the material for review; this alone does not grant the project any additional license beyond the rights you explicitly provide and the applicable terms.

## Questions

For questions about contributing, open a discussion or contact the repository maintainer through the repository's GitHub page.
