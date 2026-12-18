# Contributing

Use Python 3 and [Bun 1.5.0](https://github.com/oven-sh/bun/releases/tag/bun-v1.5.0)
for packaging and release tests. Python selects and validates the sources.
The Bun writer uses the experimental `node:zlib` ZIP API to preserve the
previous writer's fixed timestamps and permissions. Compression changes
the ZIP checksum. The mod itself needs neither tool.

Use a topic branch and a focused pull request against `master`. Do not bump
`info.json`, publish a release, or change gameplay as part of unrelated tooling
work.

## Player-facing notes

Add one `changelog/unreleased/<short-name>.txt` file per player-facing change.
Do not edit `changelog.txt`. The release workflow assembles those files into
the newest changelog section and stamps the Pacific release day on that
section and on `info.json`.

Use Factorio changelog lines and end the file with a newline:

```text
  Bugfixes:
    - Short description of the player-facing fix.
```

Changes that players do not need to see can omit a fragment. See
[changelog/unreleased/README.md](changelog/unreleased/README.md) and
[the release process](docs/releases.md).

## Checks

Review the diff and run `git diff --check`. From the repository root:

```sh
python3 tools/test_package.py
python3 tools/test_prepare_release.py
python3 tools/test_pullfrog_command.py
python3 tools/package.py
python3 tools/validate_package.py
```

Use a Conventional Commit title. Describe the resulting behavior and the
checks you ran.
