#!/usr/bin/env python3
"""Print release metadata when the proposed version has an authored date."""
import argparse
import json
from pathlib import Path
import sys

from prepare_release import changelog_date, changelog_section


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('metadata', type=Path)
    parser.add_argument('changelog', type=Path)
    args = parser.parse_args()
    source = args.metadata.read_bytes().decode()
    info = json.loads(source)
    try:
        date = changelog_date(changelog_section(args.changelog.read_text(), info['version']))
    except ValueError as error:
        # The maintainer can finish the changelog while the release PR is open.
        print(error, file=sys.stderr)
    else:
        if info.get('date') == date:
            sys.stdout.write(source)
        else:
            info['date'] = date
            leading_space = source[:len(source) - len(source.lstrip())]
            print(leading_space + json.dumps(info, indent=4, ensure_ascii=False))
