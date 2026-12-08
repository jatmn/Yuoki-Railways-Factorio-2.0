#!/usr/bin/env python3
"""Exercise release preparation through its CLI and the real ZIP tools."""
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import textwrap
import unittest
from unittest.mock import patch
import zipfile

from release_metadata import LAYOUT, SEPARATOR, finalize, package_metadata, require_stable_dates
from test_package import PackageSourceTests


class ReleaseTests(unittest.TestCase):
    git = PackageSourceTests.git

    def setUp(self):
        PackageSourceTests.setUp(self)
        for tool in ('prepare_release.py', 'release_metadata.py', 'changelog.py', 'release-metadata.json'):
            shutil.copy(Path(__file__).with_name(tool), self.root / 'tools')
        info = json.loads((self.root / 'info.json').read_text())
        info.update(version='1.3.1', date='2026-10-30', factorio_version='2.1',
                    dependencies=['base >= 2.1.0', '? Yuoki >= 1.2.13'])
        (self.root / 'info.json').write_text(json.dumps(info))
        (self.root / '.github').mkdir()
        (self.root / '.github/.release-please-manifest.json').write_text('{".": "1.3.1"}\n')
        (self.root / '.github/version.txt').write_text('1.3.1\n')
        self.notes = 'Version: 1.3.1\nDate: 2026-10-30\n  Fixes:\n    - Restored graphics.\n'
        self.changelog = ('-' * 99 + '\n' + self.notes + '-' * 99
                          + '\nVersion: 1.3.0\nDate: 30. 10. 2026\n  Changes:\n    - Old history.\n')
        (self.root / 'changelog.txt').write_text(self.changelog)
        self.git('add', '.')

    def prepare(self, tag='v1.3.1'):
        return subprocess.run([
            sys.executable, str(self.root / 'tools/prepare_release.py'),
            '--tag', tag, '--output', str(self.output),
        ], cwd=self.root, capture_output=True, text=True)

    def test_installable_zip_and_only_current_authored_notes(self):
        result = self.prepare()
        self.assertEqual(result.returncode, 0, result.stderr)
        with zipfile.ZipFile(self.output / 'yi_railway_1.3.1.zip') as archive:
            self.assertEqual(json.loads(archive.read('yi_railway_1.3.1/info.json'))['version'], '1.3.1')
            self.assertEqual(archive.read('yi_railway_1.3.1/changelog.txt').decode(), self.changelog)
            self.assertFalse(any('/.github/' in name or '/tools/' in name for name in archive.namelist()))
        notes = (self.output / 'release-notes.md').read_text()
        self.assertIn(self.notes, notes)
        self.assertNotIn('Old history', notes)
        before = (self.output / 'yi_railway_1.3.1.zip').read_bytes()
        self.assertEqual(self.prepare().returncode, 0)
        self.assertEqual((self.output / 'yi_railway_1.3.1.zip').read_bytes(), before)

    def test_version_disagreement_and_invalid_versions_stop_before_build(self):
        for tag in ('v1.3.2', 'v1.3.1-rc.1', 'v1.3.65536', '../bad', 'v0.0.0'):
            with self.subTest(tag=tag):
                self.assertNotEqual(self.prepare(tag).returncode, 0)
                self.assertEqual(list(self.output.iterdir()), [])
        for path, content in (
            ('.github/.release-please-manifest.json', '{}'),
            ('.github/version.txt', '1.3.0'),
            ('changelog.txt', self.changelog.replace('Version: 1.3.1', 'Version: 1.3.2')),
        ):
            with self.subTest(path=path):
                original = (self.root / path).read_text()
                (self.root / path).write_text(content)
                self.assertNotEqual(self.prepare().returncode, 0)
                self.assertEqual(list(self.output.iterdir()), [])
                (self.root / path).write_text(original)

    def test_next_release_uses_new_version_and_its_authored_section(self):
        info = json.loads((self.root / 'info.json').read_text())
        info['version'] = '1.3.2'
        info['date'] = '2026-11-04'
        (self.root / 'info.json').write_text(json.dumps(info))
        (self.root / '.github/.release-please-manifest.json').write_text('{".": "1.3.2"}')
        (self.root / '.github/version.txt').write_text('1.3.2')
        (self.root / 'changelog.txt').write_text(
            '-' * 99 + '\nVersion: 1.3.2\nDate: 2026-11-04\n  Fixes:\n    - Next fix.\n'
            + self.changelog)
        result = self.prepare('v1.3.2')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue((self.output / 'yi_railway_1.3.2.zip').exists())
        self.assertEqual(
            (self.output / 'release-notes.md').read_text(),
            '```text\nVersion: 1.3.2\nDate: 2026-11-04\n  Fixes:\n    - Next fix.\n```\n',
        )

    def test_only_the_newest_section_needs_a_matching_date(self):
        # Historical D.M.YYYY text in older sections does not block packaging.
        result = self.prepare()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('Date: 30. 10. 2026', (self.root / 'changelog.txt').read_text())
        legacy = self.changelog.replace('Date: 2026-10-30', 'Date: 30. 10. 2026', 1)
        (self.root / 'changelog.txt').write_text(legacy)
        shutil.rmtree(self.output)
        self.output.mkdir()
        stale = self.prepare()
        self.assertNotEqual(stale.returncode, 0)
        self.assertIn('info.json date does not match', stale.stderr)
        self.assertEqual(list(self.output.iterdir()), [])
        notes = self.root / 'changelog/unreleased'
        notes.mkdir(parents=True)
        (notes / 'README.md').write_text('not a player note\n')
        (notes / 'fix.txt').write_text('  Bugfixes:\n    - Still pending.\n')
        (self.root / 'changelog.txt').write_text(self.changelog)
        pending = self.prepare()
        self.assertNotEqual(pending.returncode, 0)
        self.assertIn('fragments', pending.stderr)

    def test_placeholder_notes_stop_before_build(self):
        for entry in ('', '   ', '\t'):
            with self.subTest(entry=entry):
                (self.root / 'changelog.txt').write_text(
                    self.changelog.replace('Restored graphics.', entry))
                result = self.prepare()
                self.assertNotEqual(result.returncode, 0)
                self.assertIn('must contain authored entries', result.stderr)
                self.assertEqual(list(self.output.iterdir()), [])

    def test_malformed_newest_section_boundaries_stop_before_build(self):
        separator = '-' * 99 + '\n'
        history = 'Version: 1.3.0\n  Changes:\n    - Old history.\n'
        for boundary in ('', '-' * 98 + '\n', '-' * 100 + '\n', '-' * 99 + ' \n'):
            for current in (self.notes, 'Version: 1.3.1\n  Fixes:\n'):
                for tail in ('', separator + 'Version: 1.2.0\n  Changes:\n    - Older.\n'):
                    with self.subTest(boundary=boundary, current=current, tail=tail):
                        (self.root / 'changelog.txt').write_text(
                            separator + current + boundary + history + tail)
                        result = self.prepare()
                        self.assertNotEqual(result.returncode, 0)
                        self.assertIn('another Version header', result.stderr)
                        self.assertEqual(list(self.output.iterdir()), [])
        (self.root / 'changelog.txt').write_text(separator + '\n' + self.notes)
        result = self.prepare()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('Newest changelog section must match', result.stderr)
        self.assertEqual(list(self.output.iterdir()), [])

    def test_separator_like_entries_and_final_section_are_preserved(self):
        separator = '-' * 99 + '\n'
        notes = self.notes + '    - A divider: ' + separator + '    - Keep this entry too.\n'
        for history in ('', separator + 'Version: 1.3.0\n  Changes:\n    - Old history.\n'):
            with self.subTest(history=history):
                changelog = separator + notes + history
                (self.root / 'changelog.txt').write_text(changelog)
                result = self.prepare()
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual((self.output / 'release-notes.md').read_text(),
                                 f'```text\n{notes}```\n')
                with zipfile.ZipFile(self.output / 'yi_railway_1.3.1.zip') as archive:
                    self.assertEqual(archive.read('yi_railway_1.3.1/changelog.txt').decode(),
                                     changelog)

    def test_repository_release_inputs_preserve_release_contract(self):
        root = Path(__file__).resolve().parents[1]
        config = json.loads((root / '.github/release-please-config.json').read_text())
        self.assertIs(config['draft-pull-request'], True)
        self.assertIs(config['draft'], True)
        # Exclude history through the verified previous-version boundary.
        self.assertEqual(config['bootstrap-sha'], 'db331438cb698cb99ed952f2f223b9968872b1ab')
        self.assertEqual(set(config['packages']), {'.'})
        package = config['packages']['.']
        self.assertEqual(package['release-type'], 'simple')
        self.assertEqual(package['initial-version'], '1.4.0')
        self.assertIs(package['include-component-in-tag'], False)
        self.assertIs(package['skip-changelog'], True)
        self.assertEqual(package['version-file'], '.github/version.txt')
        self.assertIn({'type': 'json', 'path': 'info.json', 'jsonpath': '$.version'},
                      package['extra-files'])
        self.assertNotIn('release-as', config)
        self.assertNotIn('release-as', package)
        self.assertIs(config['always-update'], True)
        manifest = json.loads((root / '.github/.release-please-manifest.json').read_text())
        self.assertIsInstance(manifest, dict)
        self.assertIn(set(manifest), (set(), {'.'}))
        version = (root / '.github/version.txt').read_text().strip()
        self.assertEqual(version, json.loads((root / 'info.json').read_text())['version'])
        # Manifest can be empty for bootstrap, or older during abandonment.
        for value in [version, *manifest.values()]:
            self.assertRegex(value, r'^[0-9]+\.[0-9]+\.[0-9]+$')
            self.assertNotEqual(value, '0.0.0')
            self.assertTrue(all(int(part) <= 65535 for part in value.split('.')))
        if manifest:
            self.assertLessEqual(tuple(map(int, manifest['.'].split('.'))),
                                 tuple(map(int, version.split('.'))))
        changelog = (root / 'changelog.txt').read_text()
        # 1.4.1 keeps its published date wherever a later section is inserted.
        self.assertIn('Version: 1.4.1\nDate: 29.11.2026\n', changelog)
        self.assertIn('Date: 4.11.2026\n', changelog)
        self.assertFalse((root / 'tools/sync_release_date.py').exists())
        metadata = json.loads((root / 'tools/release-metadata.json').read_text())
        self.assertEqual(metadata['manifest'], '.github/.release-please-manifest.json')
        self.assertEqual(LAYOUT['manifest'], metadata['manifest'])
        self.assertTrue((root / metadata['manifest']).is_file())
        self.assertFalse((root / '.github/release-please-manifest.json').exists())

    def test_unpublished_draft_stops_normal_workflow_before_release_please(self):
        workflow = (Path(__file__).resolve().parents[1] /
                    '.github/workflows/release-please.yml').read_text()
        # Execute the actual preflight shell with simulated GitHub API output.
        script = textwrap.dedent(workflow.split('run: |\n', 1)[1].split('\n\n', 1)[0])
        expected_args = [
            'api', 'repos/fixture/fixture/releases', '--paginate', '--jq',
            r'.[] | select(.draft and (.tag_name | test("^v[0-9]+\\.[0-9]+\\.[0-9]+$"))) | .tag_name',
        ]
        cli = self.workspace / 'gh'
        cli.write_text(
            f'#!{sys.executable}\n'
            'import os, sys\n'
            f'if sys.argv[1:] != {expected_args!r}:\n'
            '    sys.exit("Unexpected GitHub API request: " + repr(sys.argv[1:]))\n'
            'sys.stdout.write(os.environ["PENDING_DRAFT"])\n'
            'sys.exit(int(os.environ["API_EXIT"]))\n'
        )
        cli.chmod(0o755)
        for pending, api_exit, expected in (('', 0, 0), ('v1.3.1', 0, 1), ('', 42, 42)):
            with self.subTest(pending=pending, api_exit=api_exit):
                result = subprocess.run(
                    ['bash', '-e', '-o', 'pipefail', '-c', script], capture_output=True, text=True,
                    env={**os.environ, 'PATH': str(self.workspace) + os.pathsep + os.environ['PATH'],
                         'PENDING_DRAFT': pending, 'API_EXIT': str(api_exit),
                         'GH_REPO': 'fixture/fixture'},
                )
                self.assertEqual(result.returncode, expected, result.stderr)
                if pending:
                    self.assertIn('retry_tag: v1.3.1', result.stdout)

    def workflow_step(self, name):
        workflow = (Path(__file__).resolve().parents[1] /
                    '.github/workflows/release-please.yml').read_text()
        return workflow.split('      - name: ' + name + '\n', 1)[1].split('\n      - ', 1)[0]

    def test_build_does_not_inherit_release_token(self):
        workflow = (Path(__file__).resolve().parents[1] /
                    '.github/workflows/release-please.yml').read_text()
        # Workflow/job env applies to every step; build must not receive secrets.
        for scope in (workflow.split('    steps:', 1)[0],
                      self.workflow_step('Build and validate the release'),
                      self.workflow_step('Checkout master for player notes')):
            self.assertNotIn('GH_TOKEN:', scope)
            self.assertNotIn('secrets.', scope)
            self.assertNotIn('github.token', scope)
        self.assertNotIn('sync_release_date.py', workflow)
        for name in ('Require unfinished publication to be resumed first',
                     'Locate the unpublished release commit',
                     'Attach the installable mod and publish',
                     'Finalize player notes on the verified release branch',
                     'Push finalized player notes'):
            self.assertIn('          GH_TOKEN: ${{ secrets.RELEASE_PLEASE_TOKEN || github.token }}',
                          self.workflow_step(name).split('        run:', 1)[0])

    def test_stale_release_branch_skips_finalize_without_failing(self):
        workflow = (Path(__file__).resolve().parents[1] /
                    '.github/workflows/release-please.yml').read_text()
        step = workflow.split('      - name: Finalize player notes on the verified release branch\n', 1)[1]
        step = step.split('\n      - name:', 1)[0]
        self.assertIn('if git merge-base --is-ancestor "$GITHUB_SHA" "$head"; then', step)
        self.assertNotRegex(step, r'(?m)^          git merge-base --is-ancestor')
        self.assertIn('changelog/unreleased/README.md | changelog/unreleased/.gitkeep) continue', step)
        copy_at = step.index('git show "$GITHUB_SHA:changelog.txt"')
        self.assertLess(step.rindex('if [ "$master" != "$GITHUB_SHA" ]', 0, copy_at), copy_at)
        push = workflow.split('      - name: Push finalized player notes\n', 1)[1]
        self.assertIn('if [ "$master" != "$GITHUB_SHA" ]', push)
        self.assertLess(push.index('if [ "$master" != "$GITHUB_SHA" ]'),
                        push.index("credential.helper=!gh auth git-credential' push"))
        docs = (Path(__file__).resolve().parents[1] / 'docs/releases.md').read_text()
        self.assertIn('`"always-update": true`', docs)
        self.assertIn('onto that master commit', docs)
        self.assertIn('exact placeholder line', docs)
        config = json.loads((Path(__file__).resolve().parents[1] /
                             '.github/release-please-config.json').read_text())
        self.assertIs(config['always-update'], True)
        start = 'if git merge-base --is-ancestor "$GITHUB_SHA" "$head"; then\n'
        guard = start + step.split(start, 1)[1].split('\n          fi\n', 1)[0] + '\nfi\n'
        git_dir = self.root / 'bin'
        git_dir.mkdir()
        git = git_dir / 'git'
        git.write_text('#!/bin/sh\nexit "$GIT_EXIT"\n')
        git.chmod(0o755)
        env = {**os.environ, 'PATH': str(git_dir) + os.pathsep + os.environ['PATH'],
               'GITHUB_SHA': 'a' * 40, 'head': 'b' * 40, 'number': '11', 'GIT_EXIT': '1'}
        stale = subprocess.run(['bash', '-e', '-c', guard + 'echo continued\n'],
                               capture_output=True, text=True, env=env)
        self.assertEqual(stale.returncode, 0, stale.stderr)
        self.assertIn('not based on this master commit', stale.stdout)
        self.assertNotIn('continued', stale.stdout)
        env['GIT_EXIT'] = '0'
        fresh = subprocess.run(['bash', '-e', '-c', guard + 'echo continued\n'],
                               capture_output=True, text=True, env=env)
        self.assertEqual(fresh.returncode, 0, fresh.stderr)
        self.assertIn('continued', fresh.stdout)
        self.assertNotIn('not based on this master commit', fresh.stdout)
        env['GIT_EXIT'] = '128'
        broken = subprocess.run(['bash', '-e', '-c', guard + 'echo continued\n'],
                                capture_output=True, text=True, env=env)
        self.assertNotEqual(broken.returncode, 0)
        self.assertIn('git merge-base exited 128', broken.stdout)
        self.assertNotIn('continued', broken.stdout)
        self.assertNotIn('not based on this master commit', broken.stdout)

    def test_finalize_folds_master_notes_and_skips_placeholders(self):
        self.git('config', 'user.name', 'Release fixture')
        self.git('config', 'user.email', 'release@example.invalid')
        self.git('commit', '-qm', 'published')
        self.git('branch', '-M', 'master')
        notes = self.root / 'changelog/unreleased'
        notes.mkdir(parents=True)
        (notes / 'keep-cargo.txt').write_text('  Bugfixes:\n    - Kept the cargo.\n')
        (notes / 'README.md').write_text('not a player note\n')
        (notes / '.gitkeep').write_text('')
        self.git('add', 'changelog/unreleased')
        self.git('commit', '-qm', 'docs: record the cargo note')
        remote = self.workspace / 'origin.git'
        self.git('init', '-q', '--bare', str(remote))
        self.git('remote', 'add', 'origin', str(remote))
        self.git('push', '-q', 'origin', 'master')
        master = self.git('rev-parse', 'HEAD').decode().strip()
        branch = 'release-please--branches--master'
        self.git('switch', '-q', '-c', branch)
        info_path = self.root / 'info.json'
        info = json.loads(info_path.read_text())
        info['version'] = '1.3.2'
        info_path.write_text(json.dumps(info))
        (self.root / '.github/version.txt').write_text('1.3.2\n')
        (self.root / '.github/.release-please-manifest.json').write_text('{".": "1.3.2"}\n')
        self.git('commit', '-qam', 'Release Please version bump')
        self.git('push', '-q', 'origin', branch)
        release_head = self.git('rev-parse', 'HEAD').decode().strip()
        self.git('switch', '-q', 'master')
        self.assertEqual(subprocess.run(
            ['git', 'merge-base', '--is-ancestor', master, release_head], cwd=self.root,
        ).returncode, 0)

        runner = self.workspace / 'runner'
        runner.mkdir()
        cli = self.workspace / 'gh'
        cli.write_text(textwrap.dedent('''\
            #!{python}
            import json, os, subprocess, sys
            repo = os.environ['REPO']
            branch = os.environ['RELEASE_BRANCH']
            args = sys.argv[1:]
            def remote_head():
                line = subprocess.check_output(
                    ['git', 'ls-remote', 'origin', 'refs/heads/' + branch], cwd=repo, text=True)
                return line.split()[0]
            if args[:2] == ['auth', 'git-credential']:
                sys.exit(0)
            if args == ['api', 'repos/' + os.environ['GH_REPO'] + '/pulls/8']:
                sha = remote_head()
                print(json.dumps({{
                    'state': 'open',
                    'base': {{'repo': {{'full_name': os.environ['GH_REPO']}}, 'ref': 'master'}},
                    'head': {{'repo': {{'full_name': os.environ['GH_REPO']}}, 'ref': branch, 'sha': sha}},
                    'labels': [{{'name': 'autorelease: pending'}}],
                }}))
            else:
                sys.exit('Unexpected GitHub request: ' + repr(args))
            ''').format(python=sys.executable))
        cli.chmod(0o755)
        env = {
            **os.environ, 'PATH': str(self.workspace) + os.pathsep + os.environ['PATH'],
            'RELEASE_BRANCH': branch, 'RUNNER_TEMP': str(runner),
            'GITHUB_OUTPUT': str(runner / 'outputs'), 'GH_REPO': 'fixture/fixture',
            'GITHUB_SHA': master, 'PROPOSAL_NUMBER': '8', 'REPO': str(self.root),
        }
        script = textwrap.dedent(self.workflow_step(
            'Finalize player notes on the verified release branch').split('        run: |\n', 1)[1])
        result = subprocess.run(
            ['bash', '-e', '-o', 'pipefail', '-c', script], cwd=self.root,
            env=env, capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr + result.stdout)
        release = runner / 'release-pr'
        final = (release / 'changelog.txt').read_text()
        self.assertIn('Version: 1.3.2\nDate: ', final)
        self.assertIn('    - Kept the cargo.\n', final)
        self.assertNotIn('not a player note', final)
        self.assertIn('Date: 30. 10. 2026\n', final)
        self.assertFalse((release / 'changelog/unreleased/keep-cargo.txt').exists())
        self.assertTrue((release / 'changelog/unreleased/README.md').is_file())
        self.assertTrue((release / 'changelog/unreleased/.gitkeep').is_file())
        copied = runner / 'player-notes' / 'changelog' / 'unreleased'
        self.assertTrue((copied / 'keep-cargo.txt').is_file())
        self.assertFalse((copied / 'README.md').exists())
        self.assertFalse((copied / '.gitkeep').exists())
        stamped = json.loads((release / 'info.json').read_text())
        self.assertEqual(stamped['version'], '1.3.2')
        self.assertRegex(stamped['date'], r'^\d{4}-\d{2}-\d{2}$')
        self.assertIn('Date: %s\n' % stamped['date'], final)
        self.assertEqual((runner / 'outputs').read_text(), 'head=%s\n' % release_head)
        self.assertEqual(
            self.git('ls-remote', 'origin', 'refs/heads/%s' % branch).decode().split()[0],
            release_head,
        )
        env['EXPECTED_HEAD'] = release_head
        push = textwrap.dedent(self.workflow_step(
            'Push finalized player notes').split('        run: |\n', 1)[1])
        pushed = subprocess.run(
            ['bash', '-e', '-o', 'pipefail', '-c', push], cwd=self.root,
            env=env, capture_output=True, text=True,
        )
        self.assertEqual(pushed.returncode, 0, pushed.stderr + pushed.stdout)
        updated = self.git('ls-remote', 'origin', 'refs/heads/%s' % branch).decode().split()[0]
        self.assertNotEqual(updated, release_head)
        self.git('worktree', 'remove', '--force', str(release))

        # A later master commit makes this recorded SHA stale before the copy.
        self.git('commit', '-qm', 'docs: empty follow-up', '--allow-empty')
        self.git('push', '-q', 'origin', 'master')
        env['GITHUB_SHA'] = master
        (runner / 'outputs').write_text('')
        stale = subprocess.run(
            ['bash', '-e', '-o', 'pipefail', '-c', script], cwd=self.root,
            env=env, capture_output=True, text=True,
        )
        self.assertEqual(stale.returncode, 0, stale.stderr + stale.stdout)
        self.assertIn('Master advanced', stale.stdout)
        self.assertEqual((runner / 'outputs').read_text(), '')
        self.assertEqual(
            self.git('ls-remote', 'origin', 'refs/heads/%s' % branch).decode().split()[0],
            updated,
        )

    def test_publication_rechecks_remote_state_before_each_write(self):
        script = textwrap.dedent(self.workflow_step(
            'Attach the installable mod and publish').split('        run: |\n', 1)[1])
        sha = 'a' * 40
        draft = {'isDraft': True, 'tagName': 'v1.3.1', 'targetCommitish': sha}
        dist = self.root / 'build/dist'
        dist.mkdir(parents=True)
        for name in ('yi_railway_1.3.1.zip', 'SHA256SUMS', 'release-notes.md'):
            (dist / name).touch()
        calls = self.workspace / 'calls.json'
        cli = self.workspace / 'gh'
        cli.write_text(f'#!{sys.executable}\n' + textwrap.dedent('''\
            import json, os, pathlib, sys
            log = pathlib.Path(os.environ['CALLS'])
            calls = json.loads(log.read_text())
            args = sys.argv[1:]
            if args == ['api', 'repos/fixture/fixture/git/matching-refs/tags/v1.3.1']:
                state = json.loads(os.environ['TAG_REFS'])[calls.count('refs')]
                if isinstance(state, int):
                    sys.exit(state)
                print(json.dumps(state))
                log.write_text(json.dumps(calls + ['refs']))
                sys.exit(0)
            if args == ['api', 'repos/fixture/fixture/commits/refs/tags/v1.3.1', '--jq', '.sha']:
                state = json.loads(os.environ['TAG_COMMITS'])[calls.count('commit')]
                if isinstance(state, int):
                    sys.exit(state)
                print(state)
                log.write_text(json.dumps(calls + ['commit']))
                sys.exit(0)
            expected = {
                'view': ['release', 'view', 'v1.3.1', '--json', 'isDraft,targetCommitish,tagName'],
                'upload': ['release', 'upload', 'v1.3.1', 'build/dist/yi_railway_1.3.1.zip',
                           'build/dist/SHA256SUMS', '--clobber'],
                'edit': ['release', 'edit', 'v1.3.1', '--notes-file',
                         'build/dist/release-notes.md', '--draft=false'],
            }
            if len(args) < 2 or args != expected.get(args[1]):
                sys.exit('Unexpected gh request: ' + repr(args))
            if args[1] == 'view':
                state = json.loads(os.environ['STATES'])[calls.count('view')]
                if isinstance(state, int):
                    sys.exit(state)
                print(json.dumps(state))
            calls.append(args[1])
            log.write_text(json.dumps(calls))
            '''))
        cli.chmod(0o755)
        cases = [([draft, draft], ['view', 'refs', 'upload', 'view', 'refs', 'edit'], 0)]
        for changed in ({**draft, 'isDraft': False}, {**draft, 'targetCommitish': 'b' * 40},
                        {**draft, 'tagName': 'v1.3.2'}, 42):
            cases.append(([changed], [] if changed == 42 else ['view'], 42 if changed == 42 else 1))
            cases.append(([draft, changed], ['view', 'refs', 'upload'] + ([] if changed == 42 else ['view']),
                          42 if changed == 42 else 1))
        # A missing tag is normal for drafts. Prefix matches must not count.
        prefix = [{'ref': 'refs/tags/v1.3.10'}]
        matching = [{'ref': 'refs/tags/v1.3.1', 'object': {'type': 'commit', 'sha': sha}}]
        annotated = [{'ref': 'refs/tags/v1.3.1', 'object': {'type': 'tag', 'sha': 'c' * 40}}]
        tag_cases = [([prefix, prefix], [], ['view', 'refs', 'upload', 'view', 'refs', 'edit'], 0)]
        for refs in (matching, annotated):
            tag_cases.extend([
                ([refs, refs], [sha, sha], ['view', 'refs', 'commit', 'upload', 'view', 'refs', 'commit', 'edit'], 0),
                ([refs], ['b' * 40], ['view', 'refs', 'commit'], 1),
                ([[], refs], ['b' * 40], ['view', 'refs', 'upload', 'view', 'refs', 'commit'], 1),
                ([refs], [42], ['view', 'refs'], 42),
            ])
        tag_cases.extend([([42], [], ['view'], 42), ([[], 42], [], ['view', 'refs', 'upload', 'view'], 42)])
        all_cases = [(states, [[], []], [], calls, code) for states, calls, code in cases]
        all_cases += [([draft, draft], refs, commits, calls, code)
                      for refs, commits, calls, code in tag_cases]
        for states, refs, commits, expected_calls, expected_exit in all_cases:
            with self.subTest(states=states, refs=refs, commits=commits):
                calls.write_text('[]')
                result = subprocess.run(
                    ['bash', '-e', '-o', 'pipefail', '-c', script], cwd=self.root,
                    capture_output=True, text=True,
                    env={**os.environ, 'PATH': str(self.workspace) + os.pathsep + os.environ['PATH'],
                         'TAG': 'v1.3.1', 'RELEASE_SHA': sha, 'RUNNER_TEMP': str(self.workspace),
                         'CALLS': str(calls), 'STATES': json.dumps(states), 'GH_REPO': 'fixture/fixture',
                         'TAG_REFS': json.dumps(refs), 'TAG_COMMITS': json.dumps(commits)},
                )
                self.assertEqual(result.returncode, expected_exit, result.stderr)
                self.assertEqual(json.loads(calls.read_text()), expected_calls)


class ReleaseDateStamp(unittest.TestCase):
    """Refresh dates for the pending release. These fail while the first UTC day is kept."""

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.history = SEPARATOR + 'Version: 0.1.0\nDate: 2020-01-15\n  Info:\n    - First release.\n'
        self.write_release('0.1.1')
        self.source = self.note_source('  Bugfixes:\n    - Keep delivered cargo.\n')

    def write_release(self, version, info_date=None):
        info = {'name': 'example-mod', 'version': version, 'title': 'Example', 'author': 'tester'}
        if info_date is not None:
            info['date'] = info_date
        (self.root / 'info.json').write_text(json.dumps(info, indent=2) + '\n')
        github = self.root / '.github'
        github.mkdir(exist_ok=True)
        (github / 'version.txt').write_text(version + '\n')
        manifest = self.root / LAYOUT['manifest']
        manifest.parent.mkdir(parents=True, exist_ok=True)
        manifest.write_text('{ ".": "' + version + '" }\n')
        (self.root / 'changelog.txt').write_text(self.history)

    def note_source(self, fragment):
        source = self.root / 'main-notes'
        notes = source / 'changelog' / 'unreleased'
        notes.mkdir(parents=True, exist_ok=True)
        (source / 'changelog.txt').write_text(self.history)
        (notes / 'fix.txt').write_text(fragment)
        (notes / 'README.md').write_text('not a player note\n')
        (notes / '.gitkeep').write_text('\n')
        return source

    def pending_and_history(self):
        text = (self.root / 'changelog.txt').read_text()
        pending, marker, older = text.partition(SEPARATOR + 'Version: 0.1.0\n')
        self.assertEqual(marker, SEPARATOR + 'Version: 0.1.0\n')
        return pending, older

    def test_later_refresh_overwrites_pending_date_in_changelog_and_info(self):
        finalize(self.root, '2026-11-04', self.source)
        finalize(self.root, '2026-11-20', self.source)
        pending, older = self.pending_and_history()
        self.assertIn('Date: 2026-11-20\n', pending)
        self.assertNotIn('Date: 2026-11-04', pending)
        self.assertEqual(older, 'Date: 2020-01-15\n  Info:\n    - First release.\n')
        info = json.loads((self.root / 'info.json').read_text())
        self.assertEqual(info['date'], '2026-11-20')
        self.assertEqual(info['name'], 'example-mod')
        self.assertEqual(info['version'], '0.1.1')

    def test_older_sections_keep_their_dates_when_the_pending_day_changes(self):
        legacy = SEPARATOR + 'Version: 0.1.0\nDate: 30. 10. 2026\n  Info:\n    - First release.\n'
        self.history = legacy
        self.write_release('0.1.1')
        self.source = self.note_source('  Bugfixes:\n    - Keep delivered cargo.\n')
        finalize(self.root, '2026-11-04', self.source)
        before = (self.root / 'changelog.txt').read_text().split(SEPARATOR + 'Version: 0.1.0\n', 1)[1]
        finalize(self.root, '2031-02-03', self.source)
        text = (self.root / 'changelog.txt').read_text()
        pending, older = text.partition(SEPARATOR + 'Version: 0.1.0\n')[0], text.split(
            SEPARATOR + 'Version: 0.1.0\n', 1)[1]
        self.assertEqual(older, before)
        self.assertIn('Date: 2031-02-03\n', pending)
        self.assertNotIn('2031-02-03', older)
        self.assertIn('Date: 30. 10. 2026\n', older)
        self.assertEqual(json.loads((self.root / 'info.json').read_text())['date'], '2031-02-03')

    def test_refresh_keeps_existing_info_json_indentation(self):
        four = json.dumps(
            {'name': 'example-mod', 'version': '0.1.1', 'title': 'Example', 'author': 'tester'},
            indent=4,
        ) + '\n'
        (self.root / 'info.json').write_text(four)
        finalize(self.root, '2026-11-04', self.source)
        written = (self.root / 'info.json').read_text()
        self.assertIn('\n    "date": "2026-11-04"', written)
        self.assertEqual(written, json.dumps(json.loads(written), indent=4, ensure_ascii=False) + '\n')
        # A retry with no explicit day drops a non-ISO date and keeps that indent.
        legacy = (SEPARATOR + 'Version: 0.1.1\nDate: 30. 10. 2026\n  Info:\n'
                  '    - No player-facing changes.\n' + self.history)
        (self.root / 'changelog.txt').write_text(legacy)
        finalize(self.root)
        cleared = (self.root / 'info.json').read_text()
        self.assertNotIn('"date"', cleared)
        self.assertEqual(cleared, json.dumps(json.loads(cleared), indent=4, ensure_ascii=False) + '\n')
        self.assertIn('Date: 30. 10. 2026\n', (self.root / 'changelog.txt').read_text())
        # An explicit day replaces that pending date and keeps the same indent.
        finalize(self.root, '2026-12-01')
        stamped = (self.root / 'info.json').read_text()
        self.assertIn('\n    "date": "2026-12-01"', stamped)
        self.assertEqual(stamped, json.dumps(json.loads(stamped), indent=4, ensure_ascii=False) + '\n')
        self.assertIn('Date: 2026-12-01\n', (self.root / 'changelog.txt').read_text())
        # A file with no indent gets the two-space default.
        (self.root / 'info.json').write_text(
            '{"name": "example-mod", "version": "0.1.1", "title": "Example", "author": "tester"}\n')
        (self.root / 'changelog.txt').write_text(self.history)
        finalize(self.root, '2026-11-04', self.source)
        defaulted = (self.root / 'info.json').read_text()
        self.assertTrue(defaulted.startswith('{\n  "name"'))
        self.assertIn('\n  "date": "2026-11-04"', defaulted)
        tabbed = json.dumps(
            {'name': 'example-mod', 'version': '0.1.1', 'title': 'Example', 'author': 'tester'},
            indent='\t',
        ) + '\n'
        (self.root / 'info.json').write_text(tabbed)
        (self.root / 'changelog.txt').write_text(self.history)
        finalize(self.root, '2026-11-04', self.source)
        tabbed_out = (self.root / 'info.json').read_text()
        self.assertIn('\n\t"date": "2026-11-04"', tabbed_out)
        self.assertEqual(tabbed_out, json.dumps(json.loads(tabbed_out), indent='\t', ensure_ascii=False) + '\n')

    def test_refresh_keeps_crlf_history_bytes(self):
        history = self.history.replace('\n', '\r\n')
        (self.root / 'changelog.txt').write_bytes(history.encode())
        (self.source / 'changelog.txt').write_bytes(history.encode())
        finalize(self.root, '2026-11-04', self.source)
        written = (self.root / 'changelog.txt').read_bytes()
        newer, older = written.split(b'Version: 0.1.0\r\n', 1)
        self.assertIn(b'Version: 0.1.1\nDate: 2026-11-04\n', newer)
        self.assertEqual(older, b'Date: 2020-01-15\r\n  Info:\r\n    - First release.\r\n')
        self.assertEqual(json.loads((self.root / 'info.json').read_text())['date'], '2026-11-04')
        # A later refresh of an already-prepared CRLF checkout leaves those bytes alone.
        prepared = written
        finalize(self.root)
        self.assertEqual((self.root / 'changelog.txt').read_bytes(), prepared)
        self.assertEqual(json.loads((self.root / 'info.json').read_text())['date'], '2026-11-04')
        whole = (
            SEPARATOR + 'Version: 0.1.1\nDate: 2026-11-04\n  Info:\n'
            '    - No player-facing changes.\n' + self.history
        ).replace('\n', '\r\n').encode()
        (self.root / 'changelog.txt').write_bytes(whole)
        finalize(self.root)
        self.assertEqual((self.root / 'changelog.txt').read_bytes(), whole)
        self.assertEqual(json.loads((self.root / 'info.json').read_text())['date'], '2026-11-04')

    def test_info_json_gains_date_when_the_key_is_missing(self):
        info = json.loads((self.root / 'info.json').read_text())
        self.assertNotIn('date', info)
        finalize(self.root, '2026-11-04', self.source)
        stamped = json.loads((self.root / 'info.json').read_text())
        self.assertEqual(list(stamped), ['name', 'version', 'date', 'title', 'author'])
        self.assertEqual(stamped['date'], '2026-11-04')
        self.assertEqual(stamped['title'], 'Example')
        pending, older = self.pending_and_history()
        self.assertIn('Date: 2026-11-04\n', pending)
        self.assertIn('Date: 2020-01-15\n', older)

    def test_local_retry_copies_the_prepared_date_into_info_json(self):
        finalize(self.root, '2026-11-04', self.source)
        changelog = (self.root / 'changelog.txt').read_text()
        info = json.loads((self.root / 'info.json').read_text())
        del info['date']
        (self.root / 'info.json').write_text(json.dumps(info, indent=2) + '\n')
        finalize(self.root)
        self.assertEqual((self.root / 'changelog.txt').read_text(), changelog)
        self.assertEqual(json.loads((self.root / 'info.json').read_text())['date'], '2026-11-04')
        pending, older = self.pending_and_history()
        self.assertIn('Date: 2026-11-04\n', pending)
        self.assertEqual(older, 'Date: 2020-01-15\n  Info:\n    - First release.\n')

    def test_local_retry_keeps_a_legacy_changelog_date(self):
        for legacy in ('03. 02. 2031', '20310203', '29.11.2026', '06. 12. 2026'):
            with self.subTest(legacy=legacy):
                self.write_release('0.1.1')
                text = (SEPARATOR + 'Version: 0.1.1\nDate: ' + legacy
                        + '\n  Info:\n    - No player-facing changes.\n' + self.history)
                (self.root / 'changelog.txt').write_text(text)
                finalize(self.root)
                self.assertEqual((self.root / 'changelog.txt').read_text(), text)
                self.assertNotIn('date', json.loads((self.root / 'info.json').read_text()))
                info, notes = package_metadata(self.root)
                self.assertNotIn('date', info)
                self.assertIn('Date: ' + legacy, notes)
        self.write_release('0.1.1')
        impossible = (SEPARATOR + 'Version: 0.1.1\nDate: 2031-02-31\n  Info:\n'
                      '    - No player-facing changes.\n' + self.history)
        (self.root / 'changelog.txt').write_text(impossible)
        finalize(self.root)
        self.assertEqual((self.root / 'changelog.txt').read_text(), impossible)
        self.assertNotIn('date', json.loads((self.root / 'info.json').read_text()))
        with self.assertRaisesRegex(ValueError, 'calendar day'):
            package_metadata(self.root)

    def test_injected_clock_stamps_the_pacific_day(self):
        from release_metadata import pacific_today
        # 07:30 UTC is still the previous evening in Pacific in winter (PST).
        # 06:30 UTC is still the previous evening in summer (PDT).
        winter = datetime(2026, 12, 8, 7, 30, tzinfo=timezone.utc)
        summer = datetime(2026, 7, 4, 6, 30, tzinfo=timezone.utc)
        self.assertEqual(pacific_today(winter), '2026-12-07')
        self.assertEqual(pacific_today(summer), '2026-07-03')
        finalize(self.root, source=self.source, now=winter)
        pending, older = self.pending_and_history()
        self.assertIn('Date: 2026-12-07\n', pending)
        self.assertNotIn('2026-12-08', pending)
        self.assertEqual(older, 'Date: 2020-01-15\n  Info:\n    - First release.\n')
        self.assertEqual(json.loads((self.root / 'info.json').read_text())['date'], '2026-12-07')

    def test_metadata_files_are_replaced_atomically(self):
        finalize(self.root, '2026-11-04', self.source)
        info_path = self.root / 'info.json'
        changelog_path = self.root / 'changelog.txt'
        replaced = []
        real_replace = os.replace

        def record(src, dst):
            replaced.append(Path(dst).name)
            real_replace(src, dst)

        with patch('release_metadata.os.replace', side_effect=record):
            finalize(self.root, '2026-11-20', self.source)
        self.assertEqual(replaced, ['changelog.txt', 'info.json'])
        self.assertFalse(any(name.startswith('.changelog.txt.') or name.startswith('.info.json.')
                             for name in os.listdir(self.root)))

        before_info = info_path.read_text()
        before_changelog = changelog_path.read_text()
        with patch('release_metadata.os.replace', side_effect=OSError('disk full')):
            with self.assertRaises(OSError):
                finalize(self.root, '2026-12-01', self.source)
        self.assertEqual(info_path.read_text(), before_info)
        self.assertEqual(changelog_path.read_text(), before_changelog)
        self.assertFalse(any(name.startswith('.changelog.txt.') or name.startswith('.info.json.')
                             for name in os.listdir(self.root)))

        # The changelog replace can succeed and the info.json replace still fail.
        calls = {'n': 0}

        def fail_info_replace(src, dst):
            calls['n'] += 1
            if Path(dst).name == 'info.json':
                raise OSError('disk full')
            real_replace(src, dst)

        with patch('release_metadata.os.replace', side_effect=fail_info_replace):
            with self.assertRaises(OSError):
                finalize(self.root, '2026-12-01', self.source)
        self.assertGreaterEqual(calls['n'], 2)
        self.assertEqual(info_path.read_text(), before_info)
        self.assertEqual(changelog_path.read_text(), before_changelog)
        self.assertFalse(any(name.startswith('.changelog.txt.') or name.startswith('.info.json.')
                             for name in os.listdir(self.root)))

        info = json.loads(before_info)
        del info['date']
        info_path.write_text(json.dumps(info, indent=2) + '\n')
        with patch('release_metadata.os.replace', side_effect=OSError('disk full')):
            with self.assertRaises(OSError):
                finalize(self.root, '2030-01-01')
        self.assertNotIn('date', json.loads(info_path.read_text()))
        self.assertEqual(changelog_path.read_text(), before_changelog)

        self.write_release('0.1.1', info_date='2020-01-15')
        legacy = (SEPARATOR + 'Version: 0.1.1\nDate: 03. 02. 2031\n  Info:\n'
                  '    - No player-facing changes.\n' + self.history)
        changelog_path.write_text(legacy)
        with patch('release_metadata.os.replace', side_effect=OSError('disk full')):
            with self.assertRaises(OSError):
                finalize(self.root, '2026-12-01')
        self.assertEqual(json.loads(info_path.read_text())['date'], '2020-01-15')
        self.assertEqual(changelog_path.read_text(), legacy)

    def test_atomic_replace_keeps_existing_permissions(self):
        info_path = self.root / 'info.json'
        changelog_path = self.root / 'changelog.txt'
        os.chmod(info_path, 0o600)
        os.chmod(changelog_path, 0o600)
        finalize(self.root, '2026-11-04', self.source)
        self.assertEqual(info_path.stat().st_mode & 0o777, 0o600)
        self.assertEqual(changelog_path.stat().st_mode & 0o777, 0o600)
        finalize(self.root, '2026-11-20', self.source)
        self.assertEqual(info_path.stat().st_mode & 0o777, 0o600)
        self.assertEqual(changelog_path.stat().st_mode & 0o777, 0o600)

    def test_local_retry_clears_a_stale_info_date_without_a_copyable_day(self):
        cases = (
            ('missing', ''),
            ('dotted', 'Date: 03. 02. 2031\n'),
            ('compact', 'Date: 20310203\n'),
            ('impossible', 'Date: 2031-02-31\n'),
        )
        for name, date_line in cases:
            with self.subTest(name=name):
                self.write_release('0.1.1', info_date='2020-01-15')
                text = (SEPARATOR + 'Version: 0.1.1\n' + date_line
                        + '  Info:\n    - No player-facing changes.\n' + self.history)
                (self.root / 'changelog.txt').write_text(text)
                with self.assertRaisesRegex(ValueError, 'date'):
                    package_metadata(self.root)
                finalize(self.root)
                self.assertEqual((self.root / 'changelog.txt').read_text(), text)
                self.assertNotIn('date', json.loads((self.root / 'info.json').read_text()))
                if name == 'missing':
                    with self.assertRaisesRegex(ValueError, 'no date'):
                        package_metadata(self.root)
                elif name == 'impossible':
                    with self.assertRaisesRegex(ValueError, 'calendar day'):
                        package_metadata(self.root)
                else:
                    packaged, notes = package_metadata(self.root)
                    self.assertNotIn('date', packaged)
                    self.assertIn(date_line.strip(), notes)

    def test_stable_package_requires_a_matching_info_date(self):
        text = (SEPARATOR + 'Version: 0.1.1\nDate: 2026-11-04\n  Info:\n'
                '    - No player-facing changes.\n' + self.history)
        (self.root / 'changelog.txt').write_text(text)
        with self.assertRaisesRegex(ValueError, 'date'):
            package_metadata(self.root)
        info = json.loads((self.root / 'info.json').read_text())
        info['date'] = '2026-11-04'
        (self.root / 'info.json').write_text(json.dumps(info, indent=2) + '\n')
        packaged, notes = package_metadata(self.root)
        self.assertEqual(packaged['date'], '2026-11-04')
        self.assertIn('Date: 2026-11-04\n', notes)
        info['date'] = '1999-01-01'
        (self.root / 'info.json').write_text(json.dumps(info, indent=2) + '\n')
        with self.assertRaisesRegex(ValueError, 'date'):
            package_metadata(self.root)

    def test_omitted_date_follows_the_configured_timezone(self):
        layout = {**LAYOUT, 'timezone': 'Europe/Berlin'}
        # 07:30 UTC is 08:30 in Berlin and still the previous evening in Los Angeles.
        instant = datetime(2026, 12, 8, 7, 30, tzinfo=timezone.utc)
        finalize(self.root, source=self.source, now=instant, layout=layout)
        pending, older = self.pending_and_history()
        self.assertIn('Date: 2026-12-08\n', pending)
        self.assertNotIn('Date: 2026-12-07', pending)
        self.assertEqual(older, 'Date: 2020-01-15\n  Info:\n    - First release.\n')
        self.assertEqual(json.loads((self.root / 'info.json').read_text())['date'], '2026-12-08')
        finalize(self.root, '2026-01-02', self.source, now=instant, layout=layout)
        pending, older = self.pending_and_history()
        self.assertIn('Date: 2026-01-02\n', pending)
        self.assertEqual(older, 'Date: 2020-01-15\n  Info:\n    - First release.\n')
        self.assertEqual(json.loads((self.root / 'info.json').read_text())['date'], '2026-01-02')

    def test_prepare_job_uses_the_pacific_day_and_commits_info_json(self):
        workflow = (Path(__file__).resolve().parents[1] /
                    '.github/workflows/release-please.yml').read_text()
        command = None
        for line in workflow.splitlines():
            code = line.split('#', 1)[0].strip()
            if 'release_metadata.py' not in code:
                continue
            self.assertIsNone(command)
            command = code
        self.assertEqual(command, 'python3 tools/release_metadata.py --notes-from "$source"')
        self.assertNotIn('--date', command)
        self.assertNotIn('date -u', workflow)
        self.assertNotIn('--previous-changelog', workflow)
        docs = (Path(__file__).resolve().parents[1] / 'docs/releases.md').read_text()
        self.assertIn('The release workflow does not pass a date', docs)
        clock = self.root / 'frozen-clock'
        clock.mkdir()
        (clock / 'sitecustomize.py').write_text(
            'import datetime as _datetime\n'
            '_fixed = _datetime.datetime(2026, 12, 8, 7, 30, tzinfo=_datetime.timezone.utc)\n'
            '_real_datetime = _datetime.datetime\n'
            'class _Frozen(_real_datetime):\n'
            '    @classmethod\n'
            '    def now(cls, tz=None):\n'
            '        if tz is None:\n'
            '            return _fixed.replace(tzinfo=None)\n'
            '        return _fixed.astimezone(tz)\n'
            '_datetime.datetime = _Frozen\n')
        env = os.environ.copy()
        env['source'] = str(self.source)
        env['root'] = str(self.root)
        env['PYTHONPATH'] = str(clock) + (os.pathsep + env['PYTHONPATH'] if env.get('PYTHONPATH') else '')
        repo = Path(__file__).resolve().parents[1]
        result = subprocess.run(['bash', '-c', command + ' --root "$root"'], cwd=repo, env=env,
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        pending, older = self.pending_and_history()
        self.assertIn('Date: 2026-12-07\n', pending)
        self.assertNotIn('2026-12-08', pending)
        self.assertEqual(older, 'Date: 2020-01-15\n  Info:\n    - First release.\n')
        self.assertEqual(json.loads((self.root / 'info.json').read_text())['date'], '2026-12-07')
        step = workflow.split('          python3 tools/release_metadata.py --notes-from "$source"\n', 1)[1]
        self.assertIn('git add -u', step.split('python3 tools/prepare_release.py', 1)[0])

    def test_cli_stamps_an_injected_pacific_instant(self):
        script = Path(__file__).resolve().with_name('release_metadata.py')
        result = subprocess.run(
            [sys.executable, str(script), '--root', str(self.root), '--notes-from', str(self.source),
             '--now', '2026-12-08T07:30:00+00:00'],
            capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        pending, older = self.pending_and_history()
        self.assertIn('Date: 2026-12-07\n', pending)
        self.assertEqual(older, 'Date: 2020-01-15\n  Info:\n    - First release.\n')
        self.assertEqual(json.loads((self.root / 'info.json').read_text())['date'], '2026-12-07')
        self.assertTrue((self.root / '.github/.release-please-manifest.json').is_file())
        self.assertFalse((self.root / '.github/release-please-manifest.json').exists())

    def test_path_config_lets_another_repo_keep_its_layout(self):
        from release_metadata import DEFAULT_CONFIG
        root = self.root / 'other'
        root.mkdir()
        info = root / 'mod' / 'info.json'
        info.parent.mkdir()
        info.write_text(json.dumps({'name': 'other-mod', 'version': '1.2.0', 'title': 'Other', 'author': 'tester'},
                                   indent=2) + '\n')
        (root / 'release').mkdir()
        (root / 'release' / 'version.txt').write_text('1.2.0\n')
        (root / 'release' / 'manifest.json').write_text('{ ".": "1.2.0" }\n')
        history = SEPARATOR + 'Version: 1.1.0\nDate: 2019-05-05\n  Info:\n    - Previous.\n'
        (root / 'player').mkdir()
        (root / 'player' / 'changelog.txt').write_text(history)
        source = root / 'from-main'
        (source / 'player' / 'unreleased').mkdir(parents=True)
        (source / 'player' / 'changelog.txt').write_text(history)
        (source / 'player' / 'unreleased' / 'fix.txt').write_text('  Bugfixes:\n    - Port the notes.\n')
        layout = {**DEFAULT_CONFIG, 'info': 'mod/info.json', 'changelog': 'player/changelog.txt',
                  'notes': 'player/unreleased', 'version_file': 'release/version.txt',
                  'manifest': 'release/manifest.json'}
        finalize(root, '2026-11-20', source, layout=layout)
        text = (root / 'player' / 'changelog.txt').read_text()
        self.assertIn('Date: 2026-11-20\n', text)
        self.assertIn('Date: 2019-05-05\n', text)
        self.assertEqual(json.loads(info.read_text())['date'], '2026-11-20')
        self.assertFalse((root / 'info.json').exists())



    def test_same_version_refresh_stamps_pending_date_and_folds_fragments(self):
        older = SEPARATOR + 'Version: 0.1.0\nDate: 30. 10. 2026\n  Info:\n    - First release.\n'
        current = (SEPARATOR + 'Version: 0.1.1\nDate: 2026-10-09\n  Changes:\n'
                   '    - Existing note.\n' + older)
        self.history = current
        self.write_release('0.1.1', info_date='2026-10-09')
        self.source = self.note_source('  Changes:\n    - Added from a fragment.\n')
        finalize(self.root, '2026-12-07', self.source)
        text = (self.root / 'changelog.txt').read_text()
        pending, marker, kept = text.partition(SEPARATOR + 'Version: 0.1.0\n')
        self.assertEqual(marker, SEPARATOR + 'Version: 0.1.0\n')
        self.assertIn('Version: 0.1.1\nDate: 2026-12-07\n', pending)
        self.assertNotIn('2026-10-09', pending)
        self.assertIn('    - Existing note.\n', pending)
        self.assertIn('    - Added from a fragment.\n', pending)
        self.assertNotIn('not a player note', pending)
        self.assertEqual(kept, 'Date: 30. 10. 2026\n  Info:\n    - First release.\n')
        self.assertEqual(json.loads((self.root / 'info.json').read_text())['date'], '2026-12-07')
        finalize(self.root, '2026-12-08', self.source)
        again = (self.root / 'changelog.txt').read_text()
        pending, _, kept = again.partition(SEPARATOR + 'Version: 0.1.0\n')
        self.assertIn('Date: 2026-12-08\n', pending)
        self.assertNotIn('Date: 2026-12-07', pending)
        self.assertEqual(again.count('Added from a fragment.'), 1)
        self.assertEqual(kept, 'Date: 30. 10. 2026\n  Info:\n    - First release.\n')
        self.assertEqual(json.loads((self.root / 'info.json').read_text())['date'], '2026-12-08')

    def test_local_finalize_leaves_a_published_section_and_its_fragments(self):
        older = self.history
        current = (SEPARATOR + 'Version: 0.1.1\nDate: 2026-10-09\n  Changes:\n'
                   '    - Existing note.\n' + older)
        self.history = current
        self.write_release('0.1.1', info_date='2026-10-09')
        notes = self.root / 'changelog' / 'unreleased'
        notes.mkdir(parents=True)
        fragment = notes / 'fix.txt'
        fragment.write_text('  Bugfixes:\n    - Next release note.\n')
        (notes / 'README.md').write_text('not a player note\n')
        before = (self.root / 'changelog.txt').read_text()
        before_info = (self.root / 'info.json').read_text()
        with self.assertRaisesRegex(ValueError, 'Release version must be newer than the published changelog'):
            finalize(self.root, '2026-12-07')
        self.assertEqual((self.root / 'changelog.txt').read_text(), before)
        self.assertEqual((self.root / 'info.json').read_text(), before_info)
        self.assertEqual(fragment.read_text(), '  Bugfixes:\n    - Next release note.\n')
        self.assertTrue((notes / 'README.md').is_file())
        # --notes-from is the pending-release context. The same files fold there.
        self.source = self.note_source('  Bugfixes:\n    - Added from a fragment.\n')
        finalize(self.root, '2026-12-07', self.source)
        text = (self.root / 'changelog.txt').read_text()
        self.assertIn('Version: 0.1.1\nDate: 2026-12-07\n', text)
        self.assertIn('    - Existing note.\n', text)
        self.assertIn('    - Added from a fragment.\n', text)
        self.assertNotIn('Next release note.', text)
        self.assertTrue(text.endswith(older))
        self.assertEqual(json.loads((self.root / 'info.json').read_text())['date'], '2026-12-07')

    def test_same_version_refresh_checks_source_info_against_its_section(self):
        older = SEPARATOR + 'Version: 0.1.0\nDate: 2020-01-15\n  Info:\n    - First release.\n'
        current = (SEPARATOR + 'Version: 0.1.1\nDate: 2026-10-09\n  Changes:\n'
                   '    - Existing note.\n' + older)
        self.history = current
        self.write_release('0.1.1', info_date='2026-10-09')
        self.source = self.note_source('  Bugfixes:\n    - Added from a fragment.\n')
        (self.source / 'info.json').write_text(json.dumps({
            'name': 'example-mod', 'version': '0.1.1', 'title': 'Example', 'author': 'tester',
            'date': '2026-10-09',
        }) + '\n')
        finalize(self.root, '2026-12-07', self.source)
        self.assertIn('    - Added from a fragment.\n', (self.root / 'changelog.txt').read_text())
        self.write_release('0.1.1', info_date='2026-10-09')
        (self.source / 'info.json').write_text(json.dumps({
            'name': 'example-mod', 'version': '0.1.2', 'title': 'Example', 'author': 'tester',
        }) + '\n')
        before = (self.root / 'changelog.txt').read_text()
        before_info = (self.root / 'info.json').read_text()
        with self.assertRaisesRegex(ValueError, 'Newest changelog section must match the release version'):
            finalize(self.root, '2026-12-07', self.source)
        self.assertEqual((self.root / 'changelog.txt').read_text(), before)
        self.assertEqual((self.root / 'info.json').read_text(), before_info)
        self.assertTrue((self.source / 'changelog' / 'unreleased' / 'fix.txt').is_file())

    def test_same_version_refresh_drops_the_no_changes_placeholder(self):
        older = (SEPARATOR + 'Version: 0.1.0\nDate: 2020-01-15\n  Info:\n'
                 '    - No player-facing changes.\n')
        current = (SEPARATOR + 'Version: 0.1.1\nDate: 2026-10-09\n  Info:\n'
                   '    - No player-facing changes.\n    - Keep this info.\n' + older)
        self.history = current
        self.write_release('0.1.1', info_date='2026-10-09')
        self.source = self.note_source('  Bugfixes:\n    - Added from a fragment.\n')
        finalize(self.root, '2026-12-07', self.source)
        text = (self.root / 'changelog.txt').read_text()
        pending = text[:-len(older)]
        self.assertNotIn('No player-facing changes.', pending)
        self.assertIn('    - Keep this info.\n', pending)
        self.assertIn('    - Added from a fragment.\n', pending)
        self.assertTrue(text.endswith(older))
        self.assertEqual(json.loads((self.root / 'info.json').read_text())['date'], '2026-12-07')
        # No new fragment: the placeholder stays, including in an older section.
        self.history = (SEPARATOR + 'Version: 0.1.1\nDate: 2026-10-09\n  Info:\n'
                        '    - No player-facing changes.\n' + older)
        self.write_release('0.1.1', info_date='2026-10-09')
        bare = self.root / 'no-fragments'
        (bare / 'changelog' / 'unreleased').mkdir(parents=True)
        (bare / 'changelog.txt').write_text(self.history)
        (bare / 'changelog' / 'unreleased' / 'README.md').write_text('not a player note\n')
        finalize(self.root, '2026-12-08', bare)
        kept = (self.root / 'changelog.txt').read_text()
        self.assertEqual(kept.count('No player-facing changes.'), 2)
        self.assertTrue(kept.endswith(older))
        self.assertNotIn('Bugfixes:', kept)
        self.assertIn('Date: 2026-12-08\n', kept)

    def test_same_version_refresh_keeps_crlf_older_bytes(self):
        older = (SEPARATOR + 'Version: 0.1.0\nDate: 2016-10-23\n  Info:\n'
                 '    - still the published sentence\n').replace('\n', '\r\n').encode()
        current = (SEPARATOR + 'Version: 0.1.1\nDate: 2026-10-09\n  Changes:\n'
                   '    - Existing note.\n').encode() + older
        self.write_release('0.1.1', info_date='2026-10-09')
        self.source = self.note_source('  Bugfixes:\n    - Added from a fragment.\n')
        (self.root / 'changelog.txt').write_bytes(current)
        (self.source / 'changelog.txt').write_bytes(current)
        finalize(self.root, '2026-12-07', self.source)
        written = (self.root / 'changelog.txt').read_bytes()
        self.assertTrue(written.endswith(older), written)
        pending = written[:-len(older)]
        self.assertIn(b'Version: 0.1.1\nDate: 2026-12-07\n', pending)
        self.assertIn(b'    - Existing note.\n', pending)
        self.assertIn(b'    - Added from a fragment.\n', pending)
        self.assertNotIn(b'2016-10-23', pending)

    def test_explicit_date_overrides_a_prepared_section_without_notes(self):
        finalize(self.root, '2026-11-04', self.source)
        kept = (self.root / 'changelog.txt').read_text()
        finalize(self.root)
        self.assertEqual((self.root / 'changelog.txt').read_text(), kept)
        self.assertEqual(json.loads((self.root / 'info.json').read_text())['date'], '2026-11-04')
        finalize(self.root, '2026-12-01')
        pending, older = self.pending_and_history()
        self.assertIn('Date: 2026-12-01\n', pending)
        self.assertNotIn('Date: 2026-11-04', pending)
        self.assertEqual(older, 'Date: 2020-01-15\n  Info:\n    - First release.\n')
        self.assertEqual(json.loads((self.root / 'info.json').read_text())['date'], '2026-12-01')

    def test_separator_like_entry_is_not_a_section_boundary(self):
        from release_metadata import stamp_current_section
        divider = '    - A divider: ' + ('-' * 99) + '\n'
        older = SEPARATOR + 'Version: 0.1.0\nDate: 2020-01-15\n  Info:\n    - First release.\n'
        current = (SEPARATOR + 'Version: 0.1.1\nDate: 2026-10-09\n  Changes:\n'
                   + divider + '    - Keep this entry too.\n' + older)
        stamped = stamp_current_section(current, '  Bugfixes:\n    - Added from a fragment.\n', '2026-12-07')
        self.assertIn(divider, stamped)
        self.assertIn('    - Keep this entry too.\n', stamped)
        self.assertIn('    - Added from a fragment.\n', stamped)
        self.assertTrue(stamped.endswith(older))
        info = {'name': 'example-mod', 'version': '0.1.1', 'date': '2026-12-07'}
        require_stable_dates(info, stamped)
        self.history = current
        self.write_release('0.1.1', info_date='2026-10-09')
        self.source = self.note_source('  Bugfixes:\n    - Added from a fragment.\n')
        (self.root / 'changelog.txt').write_text(current)
        (self.source / 'changelog.txt').write_text(current)
        finalize(self.root, '2026-12-07', self.source)
        written = (self.root / 'changelog.txt').read_text()
        self.assertIn(divider, written)
        self.assertIn('    - Keep this entry too.\n', written)
        self.assertTrue(written.endswith(older))

    def test_shared_continuation_is_not_a_duplicate_entry(self):
        from changelog import collect
        from release_metadata import stamp_current_section
        shared = '      in the same building.\n'
        first = self.root / 'one.txt'
        second = self.root / 'two.txt'
        first.write_text('  Changes:\n    - First recipe.\n' + shared)
        second.write_text('  Changes:\n    - Second recipe.\n' + shared)
        text = collect([first, second])
        self.assertIn('    - First recipe.\n', text)
        self.assertIn('    - Second recipe.\n', text)
        self.assertEqual(text.count(shared), 2)
        first.write_text('  Changes:\n    - Same recipe.\n' + shared)
        second.write_text('  Changes:\n    - Same recipe.\n' + shared)
        with self.assertRaises(ValueError):
            collect([first, second])
        current = (SEPARATOR + 'Version: 0.1.1\nDate: 2026-10-09\n  Changes:\n'
                   '    - First recipe.\n' + shared
                   + SEPARATOR + 'Version: 0.1.0\nDate: 2020-01-15\n  Info:\n    - Old.\n')
        stamped = stamp_current_section(
            current, '  Changes:\n    - Second recipe.\n' + shared, '2026-12-07')
        self.assertEqual(stamped.count(shared), 2)
        self.assertIn('    - Second recipe.\n', stamped)

    def test_crlf_pending_section_keeps_its_line_endings(self):
        from release_metadata import stamp_current_section
        older = (SEPARATOR + 'Version: 0.1.0\nDate: 2016-10-23\n  Info:\n    - Old.\n').replace('\n', '\r\n')
        head = (SEPARATOR + 'Version: 0.1.1\nDate: 2026-10-09\n  Changes:\n'
                '    - Existing note.\n\n').replace('\n', '\r\n')
        stamped = stamp_current_section(head + older, None, '2026-12-07')
        self.assertTrue(stamped.endswith(older))
        pending = stamped[:-len(older)]
        self.assertIn('Date: 2026-12-07\r\n', pending)
        self.assertIn('    - Existing note.\r\n', pending)
        self.assertTrue(pending.endswith('\r\n\r\n'))
        folded = stamp_current_section(head + older, '  Bugfixes:\n    - Added.\n', '2026-12-07')
        self.assertTrue(folded.endswith(older))
        self.assertIn('    - Existing note.\n', folded)
        self.assertIn('    - Added.\n', folded)
        self.assertIn('\n\n' + older, folded)
        bare = head.replace('Date: 2026-10-09', 'Date:2026-10-09')
        replaced = stamp_current_section(bare + older, None, '2026-12-07')
        self.assertEqual(replaced[:-len(older)].count('Date:'), 1)
        self.assertIn('Date: 2026-12-07\r\n', replaced)

    def test_dangling_unreleased_symlink_is_rejected(self):
        from release_metadata import fragment_files
        link = self.root / 'changelog' / 'unreleased'
        link.parent.mkdir()
        link.symlink_to(self.root / 'missing-notes')
        with self.assertRaisesRegex(ValueError, 'changelog/unreleased must be a directory'):
            fragment_files(link)


    def test_stamping_the_committed_changelog_changes_only_the_pending_date(self):
        import re
        from release_metadata import _section_slice, stamp_current_section
        # The newest section's version and date are whatever is committed.
        # Published history stays in the untouched suffix. Do not pin either.
        original = (Path(__file__).resolve().parents[1] / 'changelog.txt').read_text()
        head, older = _section_slice(original)
        day = '2031-02-03'
        stamped = stamp_current_section(original, None, day)
        self.assertTrue(stamped.endswith(older))
        pending = stamped[:-len(older)] if older else stamped
        match = re.search(r'(?m)^Date:[^\r\n]*', head)
        self.assertIsNotNone(match)
        self.assertNotEqual(match.group(0), f'Date: {day}')
        self.assertEqual(pending, head[:match.start()] + f'Date: {day}' + head[match.end():])
        version = re.search(r'(?m)^Version:[^\r\n]*', head)
        self.assertIsNotNone(version)
        self.assertIn(version.group(0), pending)
        self.assertEqual(original, (Path(__file__).resolve().parents[1] / 'changelog.txt').read_text())

    def test_shared_continuation_is_rejected_before_notes_are_removed(self):
        shared = '      in the same building.\n'
        published = (self.root / 'changelog.txt').read_text()
        before_info = (self.root / 'info.json').read_text()
        folded = self.root / 'fold-notes'
        notes = folded / 'changelog' / 'unreleased'
        notes.mkdir(parents=True)
        (folded / 'changelog.txt').write_text(published)
        (notes / 'one.txt').write_text('  Changes:\n    - First recipe.\n' + shared)
        (notes / 'two.txt').write_text('  Changes:\n    - Second recipe.\n' + shared)
        with self.assertRaisesRegex(ValueError, 'Duplicate changelog entry'):
            finalize(self.root, '2026-12-07', folded)
        self.assertEqual((self.root / 'changelog.txt').read_text(), published)
        self.assertEqual((self.root / 'info.json').read_text(), before_info)
        self.assertTrue((notes / 'one.txt').is_file())
        self.assertTrue((notes / 'two.txt').is_file())

    def test_noncanonical_release_day_is_rejected_before_writing(self):
        from release_metadata import write_info_date
        original_info = (self.root / 'info.json').read_text()
        original_changelog = (self.root / 'changelog.txt').read_text()
        for value in ('2026-W01-1', '20261207', '2026-02-30'):
            with self.subTest(value=value):
                with self.assertRaisesRegex(ValueError, 'YYYY-MM-DD'):
                    finalize(self.root, value, self.source)
                self.assertEqual((self.root / 'info.json').read_text(), original_info)
                self.assertEqual((self.root / 'changelog.txt').read_text(), original_changelog)
                with self.assertRaisesRegex(ValueError, 'YYYY-MM-DD'):
                    write_info_date(self.root, value)
                self.assertEqual((self.root / 'info.json').read_text(), original_info)

    def test_real_changelog_history_still_passes_note_validation(self):
        from release_metadata import validate_notes
        root = Path(__file__).resolve().parents[1]
        text = (root / 'changelog.txt').read_text()
        version = json.loads((root / 'info.json').read_text())['version']
        validate_notes(text, version)
        self.assertIn('Date: 29.11.2026\n', text)
        self.assertIn('Date: 4.11.2026\n', text)


if __name__ == '__main__':
    unittest.main(defaultTest=['ReleaseTests', 'ReleaseDateStamp'])
