"""Assemble Factorio changelog fragments for the shared release metadata tool.

The release command imports collect, validate_latest_section and version_parts.
Player notes live in changelog/unreleased/*.txt. Published history is not rewritten.
"""
import re

SEPARATOR = '-' * 99 + '\n'
MAX_VERSION_COMPONENT = 65535
CATEGORY_ORDER = (
    'Major Features', 'Features', 'Minor Features', 'Graphics', 'Sounds', 'Optimizations',
    'Balancing', 'Combat', 'Circuit Network', 'Changes', 'Bugfixes', 'Modding', 'Scripting',
    'Gui', 'Info',
)


def version_parts(version):
    if not isinstance(version, str) or not re.fullmatch(r'(0|[1-9][0-9]{0,4})(\.(0|[1-9][0-9]{0,4})){2}', version):
        raise ValueError('Expected a three-component numeric version within Factorio limits')
    parts = tuple(int(part) for part in version.split('.'))
    if max(parts) > MAX_VERSION_COMPONENT or parts == (0, 0, 0):
        raise ValueError('Version is outside Factorio limits')
    return parts


def entries(text, label):
    """Yield the category and original lines of each entry in a fragment."""
    category = None
    lines = []
    for number, line in enumerate(text.splitlines(), 1):
        if not line:
            continue
        if line != line.rstrip() or '\t' in line:
            raise ValueError(f'{label}:{number}: tabs or trailing whitespace')
        if re.fullmatch(r'  \S.*:', line):
            if category and not lines:
                raise ValueError(f'{label}:{number}: empty category {category}')
            if lines:
                yield category, lines
            category, lines = line[2:-1], []
        elif category and re.match(r'    - \S', line):
            if lines:
                yield category, lines
            lines = [line]
        elif lines and re.match(r'      \S', line):
            lines.append(line)
        else:
            raise ValueError(f'{label}:{number}: expected a Factorio category or entry')
    if category and not lines:
        raise ValueError(f'{label}: empty category {category}')
    if not lines:
        raise ValueError(f'{label}: expected a nonempty changelog entry')
    yield category, lines


def collect(files, snapshot=False):
    grouped = {}
    origins = {}
    for path in files:
        text = path.read_text(encoding='utf-8')
        if not text.endswith('\n'):
            raise ValueError(f'{path.name}: expected a final newline')
        for category, lines in entries(text, path.name):
            # One logical entry is the bullet plus its continuation lines. Two
            # entries may share a wrapped continuation without being duplicates.
            key = (category, tuple(lines))
            if key in origins:
                label = lines[0][6:] if lines and lines[0].startswith('    - ') else lines[0]
                raise ValueError(
                    f'Duplicate changelog line in {category}: {label} '
                    f'({origins[key]} and {path.name})'
                )
            origins[key] = path.name
            grouped.setdefault(category, []).extend(lines)
    if grouped and snapshot and ('Info', ('    - Development snapshot.',)) not in origins:
        grouped.setdefault('Info', []).insert(0, '    - Development snapshot.')
    categories = [name for name in CATEGORY_ORDER if name in grouped]
    categories.extend(sorted(grouped.keys() - CATEGORY_ORDER))
    return ''.join(f'  {name}:\n' + '\n'.join(grouped[name]) + '\n' for name in categories)


def validate_latest_section(text, expected):
    text = text.replace('\r\n', '\n')
    if not text.startswith(SEPARATOR):
        raise ValueError('Changelog must begin with the Factorio 99-dash separator')
    lines = re.split(r'^-{99}\n', text[len(SEPARATOR):], maxsplit=1, flags=re.MULTILINE)[0].splitlines()
    if not lines or lines[0] != f'Version: {expected}':
        raise ValueError('Newest changelog section must match the release version')
    if any(line.startswith('Version:') for line in lines[1:]):
        raise ValueError('Newest changelog section contains another Version header; check separators')
    if not any(line.startswith('    - ') and line[6:].strip() for line in lines[1:]):
        raise ValueError('Newest changelog section must contain entries')

