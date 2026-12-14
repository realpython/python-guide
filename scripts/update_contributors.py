"""Refresh docs/_data/contributors.json from the GitHub contributors API.

The contributor wall (docs/_ext/contributors.py) is rendered from that file
at build time, so building the docs never needs the network. A scheduled
GitHub Actions job runs this script and opens a pull request when the list
changes.

Usage:
    GITHUB_TOKEN=... python scripts/update_contributors.py

A token is optional but raises the API rate limit from 60 to 5,000 requests
an hour. Only the Python standard library is used.
"""

import json
import os
import pathlib
import sys
import urllib.request

REPO = 'realpython/python-guide'
OUTPUT = pathlib.Path(__file__).resolve().parent.parent / 'docs' / '_data' / 'contributors.json'

# Accounts that are not people: bots that GitHub reports as type "User",
# and AI co-author accounts.
EXCLUDE_LOGINS = {
    'claude',
    'dependabot',
    'github-actions',
    'pre-commit-ci',
}


def fetch_pages(url):
    """Yield every item of a paginated GitHub API list."""
    headers = {
        'Accept': 'application/vnd.github+json',
        'User-Agent': 'python-guide-contributors-script',
    }
    token = os.environ.get('GITHUB_TOKEN')
    if token:
        headers['Authorization'] = 'Bearer ' + token
    page = 1
    while True:
        sep = '&' if '?' in url else '?'
        request = urllib.request.Request(
            '{}{}per_page=100&page={}'.format(url, sep, page), headers=headers,
        )
        with urllib.request.urlopen(request, timeout=30) as response:
            items = json.load(response)
        if not items:
            return
        yield from items
        page += 1


def is_person(item):
    login = item.get('login', '')
    return (
        item.get('type') == 'User'
        and not login.endswith('[bot]')
        and login.lower() not in EXCLUDE_LOGINS
    )


def main():
    api = 'https://api.github.com/repos/{}/contributors?anon=1'.format(REPO)
    people = []
    anonymous_names = set()
    for item in fetch_pages(api):
        if item.get('type') == 'Anonymous':
            # Commits whose email isn't linked to a GitHub account. Only the
            # name is counted; emails are never written out.
            name = (item.get('name') or '').strip().lower()
            if name:
                anonymous_names.add(name)
        elif is_person(item):
            people.append({
                'login': item['login'],
                'id': item['id'],
                'contributions': item['contributions'],
            })

    # Most commits first; ties in alphabetical order so the file is stable.
    people.sort(key=lambda p: (-p['contributions'], p['login'].lower()))
    # One contributor per line keeps the weekly diffs readable.
    lines = ',\n'.join('  ' + json.dumps(p) for p in people)
    text = (
        '{{\n "repo": {},\n "anonymous_count": {},\n'
        ' "contributors": [\n{}\n ]\n}}\n'
    ).format(json.dumps(REPO), len(anonymous_names), lines)
    if OUTPUT.exists() and OUTPUT.read_text(encoding='utf-8') == text:
        print('contributors.json is up to date ({} people)'.format(len(people)))
        return 0
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(text, encoding='utf-8')
    print('Wrote {} contributors to {}'.format(len(people), OUTPUT))
    return 0


if __name__ == '__main__':
    sys.exit(main())
