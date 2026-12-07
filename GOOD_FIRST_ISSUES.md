# Seeded good-first-issues for reel-storyboard

These are real, small, scoped issues to file on GitHub once the repo
exists. File them one at a time (not all at once), label each
`good first issue`, and keep each one finishable in a single PR.
Do not file fake issues — each of these is a genuine gap in the
package as shipped in v0.1.0.

1. **Configurable overlap limit** — `overlap_ratio` is checked against
   a fixed 0.60 in `check_storyboard`. Add an `max_overlap` parameter
   (default 0.60) and a `--max-overlap` CLI flag, with a test.
   Labels: `good first issue`, `enhancement`.
2. **On-screen word count should count words, not tokens** — a section
   with on-screen text "don't miss two." counts 3 words today; decide
   whether hyphenated words and contractions count as one word each,
   add tests, and document the choice.
   Labels: `good first issue`, `bug`.
3. **Example storyboard.json in the repo** — `examples/storyboard.json`
   exists, but the README does not point at it clearly. Add a README
   section that walks through running `--check` on it, and a CLI test.
   Labels: `good first issue`, `documentation`.
4. **Empty voiceover section should warn, not just count as overlap 1.0**
   — a section with no voiceover is probably a mistake. Add a check
   that flags empty voiceover lines, with a test.
   Labels: `good first issue`, `bug`.
5. **Pause total on the CLI** — the CLI prints each pause but not the
   total pause time. Print `total_pause_seconds` too, with a test.
   Labels: `good first issue`, `enhancement`.
6. **Section gaps** — `check_storyboard` flags overlaps but not gaps:
   a section that starts 2s after the previous one ends is dead air.
   Add a gap check (with a tolerance), with tests.
   Labels: `good first issue`, `enhancement`.
7. **A third hand-written example storyboard** — add a third example
   (a "morning routine" or "gym" reel, 4–6 sections) that passes all
   the rules, with a test that it passes.
   Labels: `good first issue`, `enhancement`.
8. **`--quiet` should still print the exit reason** — today `--quiet`
   with `--check` prints problems but no summary line. Make it print
   one line ("3 problems" / "OK") and nothing else, with a test.
   Labels: `good first issue`, `enhancement`.
