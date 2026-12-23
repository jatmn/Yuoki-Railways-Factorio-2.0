# Releasing YIR - Yuoki Industries - Railways

Use Python 3 and the [pinned Bun release](../.bun-version) for packaging
and release tests. Players need neither tool. From the repository root, allow
Bun’s installer for this command and verify the version on your PATH.

```sh
npm install --global --allow-scripts=bun "bun@$(cat .bun-version)"
bun --version  # Must match .bun-version
```

The previous Python writer fixed timestamps and permissions, but its
compressed bytes varied with the host's zlib implementation. The shared
Bun packaging workflow pins the compressor along with the runtime. Its
experimental `node:zlib` ZIP API preserves the fixed metadata and may
store incompressible entries. Archive sizes and hashes can change at
migration. Compare extracted files and repeat builds before updating Bun.

The **Release Please** workflow maintains a **draft release PR** on `master`.
Continue merging normal changes while that PR is open. For a player-facing
change, add `changelog/unreleased/<short-name>.txt` instead of editing
`changelog.txt`. No release is published until you mark the release PR ready
and merge it.

## First release: 1.4.0

The empty manifest means Release Please has not published this repository yet.
The first proposed version is fixed at 1.4.0, matching the current
author-maintained changelog and metadata, even if more features arrive before
release. Version 1.3.1 was already published on the Mod Portal for Factorio 2.0;
1.4.0 is the Factorio 2.1 update. The bootstrap boundary is
[db331438cb698cb99ed952f2f223b9968872b1ab](https://github.com/jatmn/Yuoki-Railways-Factorio-2.0/commit/db331438cb698cb99ed952f2f223b9968872b1ab),
the last default-branch commit at version 1.3.0 before the current
version's changes. Earlier history is excluded. The PR summary includes only
recognized Conventional Commits after that boundary; it does not reconstruct
older nonconventional commit messages. Published player-facing notes always
come from the matching authored changelog section.
After the first release, Release Please uses its published release and manifest
to calculate subsequent versions from Conventional Commits. There is no
permanent `release-as` override to remove.

Release Please updates `info.json`, `.github/version.txt` and
`.github/.release-please-manifest.json` in its PR. `skip-changelog` stays on
so Release Please does not write a second changelog. Player notes are only the
fragments under `changelog/unreleased/`. The release workflow assembles those
files into `changelog.txt`. Its PR body summarizes Conventional Commits;
published GitHub release notes use only the matching newest section of the
committed `changelog.txt`.

## Write changelog entries

For a player-facing change, add a new file named for the change under
`changelog/unreleased/`. Use two spaces before the category, four before each
bullet and six before a continuation line. A file named `coke-energy.txt`
could contain the following:

```text
  Bugfixes:
    - Reduced Industrial Coks to 16 MJ to match its coal ingredients.
```

Leave `Version:` and `Date:` headers and `changelog.txt` to the release
workflow. Do not reformat older sections. Separate files let independent
changes merge without conflicting on the changelog. Changes that players do
not need to see can omit a fragment. `changelog/unreleased/README.md` and
`.gitkeep` are placeholders, not player notes. See
[changelog/unreleased/README.md](../changelog/unreleased/README.md).

## Maintainer sequence

1. Merge normal PRs using Conventional Commit titles (`fix:`, `feat:`, etc.).
   Authors add `changelog/unreleased/<short-name>.txt` for player-facing notes.
2. Wait for the release workflow to assemble those fragments under the proposed
   version in `changelog.txt` and remove the consumed files on the release PR.
   Each refresh stamps today in the configured timezone (`America/Los_Angeles`
   unless `tools/release-metadata.json` sets another) as `YYYY-MM-DD` on that
   newest section and on the top-level `date` in `info.json`, adding the key
   when it is missing. The release workflow does not pass a date. A later
   refresh overwrites both. When `--notes-from` already has this release version
   as its newest changelog section, the stamp replaces that date in place and
   folds fragment lines into the section. A source `info.json`, when that file
   is present, must name that same section. A local run does not fold fragments
   into the published section. A newer version prepends a section. A 99-dash
   separator counts only at the start of a line. Older released sections stay
   as they were published, including historical `D.M.YYYY` dates such as
   `29.11.2026` on 1.4.1. They are not backfilled or reformatted. A release
   with no fragments gets an explicit "No player-facing changes" note. Folding
   a fragment into that section removes that exact placeholder line and keeps
   every other line. If writing `info.json` fails after `changelog.txt` was
   replaced, the previous changelog bytes are put back.
   Release Please is configured with top-level `"always-update": true`, so an
   open release PR's branch is rebuilt from `master` on every push to `master`,
   including a same-day `docs:` or `chore:` merge that adds a changelog fragment
   without changing the generated pull request body. Finalize then runs and
   deletes those fragments on the release branch. If a run still finds the
   release branch behind that `master` commit, it leaves the PR as it is.
   `git merge-base` exit 1 is that stale-branch notice. Any other non-zero
   status fails the job. Fragments and the pending date are stamped on the next
   refresh that moves the release branch onto that master commit. An older run
   whose commit is no longer the tip of `master` stops before it copies notes
   or pushes. The run for the newer `master` commit prepares them. Copying
   notes skips `changelog/unreleased/README.md` and `.gitkeep`. Leave every
   fragment on `master` until the release PR merges. The finalized release PR
   consumes every fragment from current `master`, and the merged tree should
   contain none.
3. Mark the release PR ready, review checks and merge when ready to publish.
   Keep Release Please's branch, title/body structure and autorelease labels.
4. The workflow creates an unpublished GitHub draft, checks out the exact
   release merge commit, requires tag/manifest/metadata/changelog agreement,
   builds and validates the ZIP, uploads it with `SHA256SUMS`, and publishes.
   Older changelog sections remain inside the mod but are absent from that
   GitHub release's notes.

Download the release asset **`yi_railway_1.4.0.zip`** (or the corresponding later
version) and copy it unchanged into Factorio's mods directory. GitHub's automatic
**Source code** archives are not the installable asset. For a source checkout,
use the unversioned folder **yi_railway**. See [info.json](../info.json) for the
current mod version, Factorio series and dependency constraints. Install required
dependencies separately; this ZIP does not bundle other mods.
This automation preserves the declared Factorio **2.1** target.

## Release failures and recovery

This process publishes GitHub releases, not Mod Portal releases. The first version
is the current authored version; no existing Mod Portal release is overwritten.

The workflow trusts code merged into `master`, including the release tooling.
Credentials are scoped to API steps, and checkout does not persist them.
Steps share a runner; these scopes do not sandbox malicious merged code.

Build/upload failures leave the release unpublished. Fix transient problems,
then run **Release Please** manually on **master**, with `retry_tag` set to the
existing draft tag (for example `v1.4.0`). This rebuilds its recorded commit,
replaces incomplete assets and publishes only after validation. An already
published release is rejected. Normal runs pause while a versioned release
draft remains unpublished, so they cannot propose another release using that
unfinished release's history. Retry never substitutes newer master-branch code.
A blank manual input resumes normal Release Please operation.

Normal runs and retries have separate workflow admission groups and share one
release job lock. A later push cannot replace an admitted retry waiting for that
lock. Within either admission group, a newer pending run can still replace an
older pending run; this is not a durable queue of every manual request.

Do not manually publish or edit the release while its workflow is running.
The workflow rechecks the draft status, tag and exact build commit before
uploading assets and again before publishing, stopping if they changed.
An existing Git tag must also resolve to that commit, including annotated tags.
A missing tag is normal for a draft; GitHub creates it on publication.
These checks do not lock GitHub's release UI or make the check and write atomic;
workflow concurrency only serializes workflow runs, not manual edits.

### Abandon an unpublished release with a source defect

If the recorded commit cannot build or validate, a retry cannot repair it.
Use this maintainer-controlled recovery to propose a corrected release.
Its version is recalculated from all changes since the last published release;
new feature or breaking changes can increase it beyond the failed version.
The first automated release remains 1.4.0 because of `initial-version`.
Do not use this procedure for a release that was published.
Wait for any active Release Please run to finish and do not dispatch retries
during recovery.

1. Record the failed tag, its merged release PR number and merge SHA. For
   example, inspect the draft with:

   ```sh
   gh release view v1.4.0 --repo jatmn/Yuoki-Railways-Factorio-2.0 \
     --json isDraft,targetCommitish,tagName
   ```

   Require `isDraft: true` and require `targetCommitish` to equal the failed
   release PR's merge SHA. Stop if either differs. The PR is already merged;
   do not try to reopen it.
2. On that failed release PR, remove `autorelease: pending` if present and
   retain/add `autorelease: tagged`. Release Please normally made this label
   transition when it created the draft, before our build ran. Removing any
   leftover pending label prevents it from recreating the abandoned release.
3. Open a normal corrective PR against `master`, containing the source fix and
   restoring `.github/.release-please-manifest.json` to the last **actually
   published** release. For a failed first 1.4.0 release with nothing published,
   replace the file with `{}`. If 1.4.0 was published and 1.4.1 failed, replace
   it with `{".": "1.4.0"}`. Determine that previous version from the published
   GitHub release and its tag, not from the advanced manifest or `info.json`.
   Restore `info.json`'s version, `.github/version.txt`, and `changelog.txt`
   to that same published release. The finalizer treats the newest changelog
   section on `master` as already published and rejects a proposal that is not
   newer, so leaving the abandoned version in those files strands its notes.
   Copy that abandoned section's bullets into
   `changelog/unreleased/<short-name>.txt` and delete the abandoned section.
   Put any further player-facing correction in another fragment. Do not
   hand-edit `changelog.txt` after that. Step 5 assembles those fragments
   under the replacement version.
   Use a `fix:` corrective PR title and review
   and merge the correction. Leave the failed draft in place during this step:
   the normal workflow is expected to stop at its unpublished-draft guard.
4. Recheck that the failed release is still a draft at the recorded SHA, then
   delete only that draft. This workflow does not force-create draft tags, so
   a failed draft normally has no Git tag:

   ```sh
   gh release delete v1.4.0 --repo jatmn/Yuoki-Railways-Factorio-2.0
   ```

   If a tag with that exact name exists, first verify that it resolves to the
   recorded failed SHA with `gh api repos/jatmn/Yuoki-Railways-Factorio-2.0/commits/v1.4.0 --jq .sha`.
   Only when it matches, add `--cleanup-tag` to the delete command above to
   remove both. An unexpected tag target requires investigation, not deletion.
5. Run **Release Please** manually on **master** with `retry_tag` **blank**.
   The retired PR's labels prevent replay; the restored manifest makes Release
   Please propose a new draft PR from the previous published boundary, or the
   original bootstrap boundary for the first release. Inspect the replacement
   PR's calculated version. For example, after published 1.4.0 and failed 1.4.1,
   a new `feat:` can make the replacement 1.5.0. The workflow assembles the
   fragments restored in step 3 under the proposed version and stamps the
   configured-timezone day. Do not hand-edit that date.
   Verify that the PR's manifest, `info.json`, version file and changelog agree;
   rerun release preparation on the PR checkout.
   Recheck this agreement after further normal merges update the proposal.
   Mark ready and merge only when the correction is ready.
   That new release PR merge supplies the new immutable packaging commit.

Deleting only the draft is insufficient: leaving the advanced manifest can
skip the intended version or reuse the wrong history. No published release or
tag is removed by this procedure. The [GitHub CLI release-delete documentation](https://cli.github.com/manual/gh_release_delete)
describes the optional tag cleanup.

Local release preparation, on a release PR checkout where the manifest already
contains the proposed version:

```sh
python3 tools/test_prepare_release.py
python3 tools/release_metadata.py --notes-from /path/to/master-snapshot
python3 tools/prepare_release.py --tag v1.4.1
```

`tools/release_metadata.py` is the shared Factorio command (`finalize`,
`--date`, `--now`, `--notes-from`, `--config`). It assembles
`changelog/unreleased/*.txt` through `tools/changelog.py`. Paths and the
timezone default to this Release Please layout; `tools/release-metadata.json`
sets `America/Los_Angeles`. The release workflow calls
`tools/release_metadata.py --notes-from` and does not pass a day, so the
timezone in that config file is the one that is used. `--date` overrides the
day and must be a real `YYYY-MM-DD` (`2026-W01-1` and `20261207` are rejected).
`--now` supplies a timezone-aware instant when `--date` is omitted. A
local retry without `--notes-from` copies a prepared `YYYY-MM-DD` into
`info.json` and does not pick a new day. When that section has no copyable
day, the retry removes a stale `info.json` date and leaves the changelog text
as written. It does not fold fragments into that published section. Before
`changelog.txt` or `info.json` is replaced, and before fragments are deleted,
finalize checks the generated changelog with the package line and duplicate
rules. A stable package rejects a newest section with no `Date:` line or an
impossible `YYYY-MM-DD`. Legacy Factorio date text, such as `29.11.2026` or
`06. 12. 2026`, still passes when `info.json` has no date. This repository
does not publish to the Mod Portal.

The `tools/package.py` / `tools/validate_package.py` commands
build development ZIPs without requiring a merged release manifest. Those ZIPs
omit `changelog/unreleased/` and use the committed `changelog.txt`.

## Verified requirements and sources

- [Factorio 2.1.24 mod structure](https://lua-api.factorio.com/2.1.24/auxiliary/mod-structure.html):
  ZIP filename `{name}_{version}.zip`, one enclosing mod folder with
  `info.json`, matching name/version, mandatory name/version/title/author,
  version components in 0–65535 and an explicit major/minor `factorio_version` matching the intended game series.
  The enclosing folder's name is unrestricted by Factorio; our builder uses
  `yi_railway_<version>/` consistently. Dependencies in `info.json` also apply.
- [Factorio changelog format](https://lua-api.factorio.com/2.1.24/auxiliary/changelog-format.html):
  the in-game history uses 99-dash separators, version lines, two-space
  categories and four-space bullet entries. Existing historical text is
  preserved, including `D.M.YYYY` dates on already released sections. Release
  preparation checks the current section and version. Stable packaging requires
  a `Date:` line on the newest section. A real `YYYY-MM-DD` there must be a
  calendar day and must match `info.json`. An impossible value such as
  `2026-02-30` is rejected. A blank `Date:` line is treated as missing and is
  also rejected. Another Factorio date, such as `29.11.2026` or `06. 12. 2026`,
  can stay on that newest section and does not require `info.json` to gain a
  date. It must not be paired with an `info.json` date. Older sections are not
  required to have a `YYYY-MM-DD` date and are not backfilled. It does not
  claim to lint every historical entry.
- [Release Please bootstrap and manifest configuration](https://github.com/googleapis/release-please/blob/main/docs/manifest-releaser.md)
  and [configuration schema](https://github.com/googleapis/release-please/blob/main/schemas/config.json):
  initial version, bootstrap boundary, draft PR/release settings and JSON updates.

ZIP validation checks tracked membership, exact source bytes, required notices,
CRC and checksum. It does not replace Factorio engine, save or graphics testing
for gameplay changes. This workflow publishes GitHub assets, not Mod Portal uploads.
