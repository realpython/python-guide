# Sphinx configuration for The Hitchhiker's Guide to Python.
#
# Reference: https://www.sphinx-doc.org/en/master/usage/configuration.html

import datetime
import os
import re
import sys

# Makes flask_theme_support (the Pygments style below) importable.
sys.path.append(os.path.abspath('_themes'))

# -- Project information -------------------------------------------------------

current_year = datetime.datetime.now().year

project = 'pythonguide'
copyright = (
    '2011-{} <a href="https://kennethreitz.org/software/">Kenneth Reitz</a>'
    ' &amp; <a href="https://realpython.com">Real Python</a>.'
    ' <a href="https://creativecommons.org/licenses/by-nc-sa/3.0/">CC BY-NC-SA 3.0</a>'
).format(current_year)
version = release = '0.0.1'

# -- General configuration -----------------------------------------------------

extensions = [
    'sphinx.ext.doctest',
    'sphinx.ext.intersphinx',
    'sphinx.ext.todo',
]

templates_path = ['_templates']
root_doc = 'index'
exclude_patterns = ['_build']

pygments_style = 'flask_theme_support.FlaskyStyle'

todo_include_todos = True

intersphinx_mapping = {
    'python': ('https://docs.python.org/3', None),
}

# -- HTML output ---------------------------------------------------------------

html_theme = 'alabaster'
html_theme_options = {
    'show_powered_by': False,
    'github_user': 'realpython',
    'github_repo': 'python-guide',
    'github_banner': True,
    'show_related': False,
    'note_bg': '#FFF59C',
}
html_title = "The Hitchhiker's Guide to Python"
html_static_path = ['_static']
html_show_sourcelink = False
html_show_sphinx = False

html_sidebars = {
    'index': ['sidebarintro.html', 'searchbox.html'],
    '**': ['sidebarlogo.html', 'localtoc.html', 'relations.html', 'searchbox.html'],
}

# Extra variables passed to the HTML templates.
html_context = {
    # Google Analytics 4 measurement ID, used in _templates/layout.html.
    'ga4_measurement_id': 'G-63YP4B48JR',
}

# -- PDF (LaTeX) and ePub output, used by the Read the Docs downloads ----------

latex_documents = [
    ('index', 'pythonguide.tex', "The Hitchhiker's Guide to Python",
     'Kenneth Reitz & Real Python', 'manual'),
]

epub_title = "The Hitchhiker's Guide to Python"
epub_author = 'Kenneth Reitz & Real Python'
epub_publisher = 'Real Python'
epub_copyright = '2011-{}, Kenneth Reitz & Real Python'.format(current_year)
epub_exclude_files = ['search.html']

# -- Page context hooks --------------------------------------------------------

_META_DESCRIPTION_RE = re.compile(
    r'<meta\s+(?:content="(?P<c1>[^"]*)"\s+name="description"'
    r'|name="description"\s+content="(?P<c2>[^"]*)")'
)


def _add_page_description(app, pagename, templatename, context, doctree):
    """Expose a page's ``.. meta:: :description:`` as ``page_description``.

    Used by ``_templates/layout.html`` for the og:description tag.
    """
    match = _META_DESCRIPTION_RE.search(context.get('metatags', ''))
    if match:
        context['page_description'] = match.group('c1') or match.group('c2')


def setup(app):
    app.connect('html-page-context', _add_page_description)


# -- Link checking (make linkcheck) --------------------------------------------

linkcheck_timeout = 20
linkcheck_retries = 2
linkcheck_workers = 10
linkcheck_ignore = [
    # Rate-limits or blocks automated clients.
    r'https://(www\.)?amazon\.com/.*',
]
linkcheck_anchors_ignore_for_url = [
    # GitHub renders README anchors client-side.
    r'https://github\.com/.*',
]
