"""The contributor wall: GitHub avatars of everyone who worked on the guide.

Adds a ``contributor-wall`` directive that renders the people listed in
``docs/_data/contributors.json`` (refreshed by
``scripts/update_contributors.py``) as a grid of avatars with a headcount::

    .. contributor-wall::

    .. contributor-wall::
       :limit: 36
       :more: notes/contributors

With ``:limit:``, only the first N people are shown, followed by a "+N"
tile that links to the ``:more:`` page.

Also sets ``contributor_count`` in the HTML template context, for the
sidebar.
"""

import json
import os
from html import escape

from docutils import nodes
from docutils.parsers.rst import directives
from sphinx.util.docutils import SphinxDirective

DATA_FILE = os.path.join('_data', 'contributors.json')
AVATAR_URL = 'https://avatars.githubusercontent.com/u/{id}?s={size}&v=4'
# Shown at 44px; ask GitHub for 2x so avatars are sharp on retina screens.
AVATAR_SIZE = 88
# How many avatars the home page teaser keeps on phones; must match the
# nth-child() rule in _static/guide.css.
NARROW_LIMIT = 17


def load_contributors(srcdir):
    path = os.path.join(srcdir, DATA_FILE)
    with open(path, encoding='utf-8') as f:
        return json.load(f)


def _plural(n, word):
    return '{:,} {}{}'.format(n, word, '' if n == 1 else 's')


def _avatar(person):
    login = escape(person['login'])
    label = '{} · {}'.format(login, _plural(person['contributions'], 'commit'))
    return (
        '<li><a href="https://github.com/{login}" title="{label}">'
        '<img src="{src}" alt="{login}" width="44" height="44"'
        ' loading="lazy" decoding="async"></a></li>'
    ).format(
        login=login,
        label=label,
        src=AVATAR_URL.format(id=int(person['id']), size=AVATAR_SIZE),
    )


class ContributorWall(SphinxDirective):
    has_content = False
    option_spec = {
        'limit': directives.positive_int,
        'more': directives.unchanged,
    }

    def run(self):
        self.env.note_dependency(os.path.join(self.env.srcdir, DATA_FILE))
        data = load_contributors(self.env.srcdir)
        people = data['contributors']
        limit = self.options.get('limit')
        shown = people[:limit] if limit else people
        commits = sum(p['contributions'] for p in people)
        repo_url = 'https://github.com/' + data['repo']

        parts = ['<div class="contributor-wall{}">'.format(
            ' contributor-wall--teaser' if limit else '')]
        parts.append(
            '<p class="cw-stats"><span class="cw-num">{:,}</span>'
            ' <span class="cw-label">people have written this guide together,'
            ' in {} on <a href="{}">GitHub</a>.</span></p>'.format(
                len(people), _plural(commits, 'commit'), repo_url)
        )
        parts.append('<ul class="cw-grid">')
        parts.extend(_avatar(p) for p in shown)
        rest = len(people) - len(shown)
        if rest > 0:
            more = self.options.get('more')
            href = (
                self.env.app.builder.get_relative_uri(self.env.docname, more)
                if more else repo_url + '/graphs/contributors'
            )
            # guide.css hides some avatars on narrow screens (NARROW_LIMIT),
            # so the tile carries both counts and CSS picks one.
            narrow_rest = len(people) - min(len(shown), NARROW_LIMIT)
            parts.append(
                '<li class="cw-more"><a href="{}" title="See all {:,} contributors">'
                '<span class="cw-wide">+{:,}</span>'
                '<span class="cw-narrow">+{:,}</span></a></li>'.format(
                    escape(href), len(people), rest, narrow_rest)
            )
        parts.append('</ul>')
        if not limit and data.get('anonymous_count'):
            parts.append(
                '<p class="cw-footnote">Plus everyone whose commits aren’t'
                ' linked to a GitHub account, and the many more who reported'
                ' issues, reviewed changes, and translated the guide.</p>'
            )
        parts.append('</div>')
        return [nodes.raw('', '\n'.join(parts), format='html')]


def _add_contributor_count(app, pagename, templatename, context, doctree):
    if not hasattr(app, '_contributor_count'):
        try:
            data = load_contributors(app.srcdir)
            app._contributor_count = len(data['contributors'])
        except (OSError, ValueError, KeyError):
            app._contributor_count = None
    context['contributor_count'] = app._contributor_count


def setup(app):
    app.add_directive('contributor-wall', ContributorWall)
    app.connect('html-page-context', _add_contributor_count)
    return {'parallel_read_safe': True, 'parallel_write_safe': True}
