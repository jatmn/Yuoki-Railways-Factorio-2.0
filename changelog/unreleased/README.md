# Unreleased player notes

Add one `changelog/unreleased/<short-name>.txt` file for each player-facing change.
Do not edit `changelog.txt` or its historical dates.

The release workflow assembles every `*.txt` file here into the newest
`changelog.txt` section, then removes those files. Each refresh stamps today
in `America/Los_Angeles` as `YYYY-MM-DD` on that newest section and on the
top-level `date` in `info.json`. A later refresh overwrites both. Older
sections stay as they were published.

Use Factorio changelog lines: a category indented two spaces and ending with
a colon, then bullets indented four spaces. End the file with a newline.

```text
  Bugfixes:
    - Short description of the player-facing fix.
```

`README.md` and `.gitkeep` are not player notes. Only `*.txt` files are assembled.
