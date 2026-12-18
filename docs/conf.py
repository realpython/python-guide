# Sphinx configuration for The Hitchhiker's Guide to Python.
#
# Reference: https://www.sphinx-doc.org/en/master/usage/configuration.html

import datetime
import os
import re
import subprocess
import sys
from xml.sax.saxutils import escape as xml_escape

from docutils import nodes
from markupsafe import Markup
from sphinx.transforms.post_transforms import SphinxPostTransform
from sphinx.util import logging

logger = logging.getLogger(__name__)

# Makes flask_theme_support (the Pygments style below) importable.
sys.path.append(os.path.abspath('_themes'))
sys.path.append(os.path.abspath('_ext'))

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
    'contributors',
]

templates_path = ['_templates']
root_doc = 'index'
exclude_patterns = ['_build', '_data', '_ext']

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
    'page_width': '1100px',
    'sidebar_width': '240px',
}
html_title = "The Hitchhiker's Guide to Python"
html_static_path = ['_static']
html_css_files = ['guide.css']
html_js_files = [('quicksearch.js', {'defer': 'defer'})]
html_show_sourcelink = False

# Don't publish the reST sources as /_sources/*.txt. Nothing links to them,
# but search engines still find and index them as plain-text duplicates of
# every page. The search page builds its snippets from the HTML pages.
html_copy_source = False
html_show_sphinx = False

html_sidebars = {
    'index': ['sidebarintro.html'],
    '**': ['sidebarlogo.html', 'relations.html'],
}

# Extra variables passed to the HTML templates.
html_context = {
    # Google Analytics 4 measurement ID, used in _templates/layout.html.
    'ga4_measurement_id': 'G-63YP4B48JR',
    # Pages that get <meta name="robots" content="noindex"> and are left out
    # of sitemap.xml. Used by _templates/layout.html and _write_sitemap().
    'noindex_pages': ('404', 'search', 'genindex'),
}

# Production URL of the site, used for sitemap.xml.
SITE_URL = 'https://docs.python-guide.org/'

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


def _add_page_title(app, pagename, templatename, context, doctree):
    """Expose a plain-text ``page_title`` for <title> and og:title.

    The home page uses just the site name instead of repeating it as
    "<h1> — <site name>".
    """
    docstitle = Markup(context.get('docstitle') or '').striptags()
    if pagename == root_doc or not context.get('title'):
        context['page_title'] = docstitle
    else:
        title = Markup(context['title']).striptags()
        context['page_title'] = '{} \u2014 {}'.format(title, docstitle)


class _DecorativePhotos(SphinxPostTransform):
    """Give the decorative header photos an empty alt text.

    Without an explicit ``:alt:``, docutils uses the image path as the alt
    text, so screen readers and image search see "../../_images/3390...jpg".
    """

    default_priority = 200

    def run(self):
        for node in self.document.findall(nodes.image):
            if 'alt' not in node and '_static/photos/' in node['uri']:
                node['alt'] = ''


# Longest code line that fits a code block without a horizontal scrollbar
# on a desktop screen: the text column is 680px and code is set at 13.5px.
# Same limit as PEP 8. Longer lines are a build warning, and CI builds with
# -W, so they fail the build. Lines that are long only because of a URL
# (one-line install commands) are allowed.
CODE_MAX_LINE_LENGTH = 79


_URL_RE = re.compile(r'https?://\S+')


def _code_line_too_long(line):
    """Return True if a code line is over the limit for a fixable reason.

    A line that is only long because of a URL is allowed: one-line install
    commands like ``curl -fsSL https://... | sh`` read worse when wrapped,
    and readers copy them as they are.
    """
    if len(line) <= CODE_MAX_LINE_LENGTH:
        return False
    without_urls = _URL_RE.sub('', line)
    return len(without_urls) > CODE_MAX_LINE_LENGTH


def _check_code_line_length(app, doctree):
    """Warn about code block lines longer than CODE_MAX_LINE_LENGTH."""
    for node in doctree.findall(nodes.literal_block):
        for offset, line in enumerate(node.astext().splitlines()):
            if _code_line_too_long(line):
                line_no = (node.line or 0) + offset or None
                logger.warning(
                    'code line is %d characters long (limit %d): %s',
                    len(line), CODE_MAX_LINE_LENGTH, line.strip()[:60],
                    location=(app.env.docname, line_no),
                    type='guide', subtype='code_line_length',
                )


def _page_url(pagename):
    """Return the dirhtml URL path of a page, e.g. ``writing/style/``."""
    if pagename == root_doc:
        return ''
    if pagename.endswith('/index'):
        return pagename[:-len('index')]
    return pagename + '/'


def _git(*args):
    """Run a git command in the docs folder and return its output, or None."""
    try:
        result = subprocess.run(
            ('git',) + args, cwd=os.path.dirname(os.path.abspath(__file__)),
            capture_output=True, text=True, check=True,
        )
    except (OSError, subprocess.CalledProcessError):
        return None
    return result.stdout.strip()


def _git_lastmods(app):
    """Map each page to the date its source file last changed in git.

    Google uses <lastmod> to decide which pages to recrawl, but only trusts
    it when it is accurate. A shallow clone would give every page the date
    of the latest commit, so in that case (or without git) leave it out.
    """
    if _git('rev-parse', '--is-shallow-repository') != 'false':
        logger.info('sitemap: no full git history, leaving out <lastmod>')
        return {}
    lastmods = {}
    for name in app.env.found_docs:
        date = _git('log', '-1', '--format=%cs', '--',
                    os.path.relpath(app.env.doc2path(name), app.srcdir))
        if date:
            lastmods[name] = date
    return lastmods


def _write_sitemap(app, exception):
    """Write sitemap.xml with every indexable page of the HTML build."""
    if exception or app.builder.format != 'html':
        return
    skip = set(app.config.html_context.get('noindex_pages', ()))
    pages = sorted(
        name for name in app.env.found_docs
        if name not in skip
    )
    lastmods = _git_lastmods(app)
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ]
    for name in pages:
        url = xml_escape(SITE_URL + _page_url(name))
        lastmod = lastmods.get(name)
        if lastmod:
            lines.append(
                '  <url><loc>{}</loc><lastmod>{}</lastmod></url>'.format(
                    url, lastmod))
        else:
            lines.append('  <url><loc>{}</loc></url>'.format(url))
    lines.append('</urlset>')
    path = os.path.join(app.outdir, 'sitemap.xml')
    with open(path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines) + '\n')


def setup(app):
    app.connect('html-page-context', _add_page_description)
    app.connect('html-page-context', _add_page_title)
    app.connect('build-finished', _write_sitemap)
    app.add_post_transform(_DecorativePhotos)
    app.connect('doctree-read', _check_code_line_length)


# -- Link checking (make linkcheck) --------------------------------------------

linkcheck_timeout = 20
linkcheck_retries = 2
linkcheck_workers = 10
linkcheck_ignore = [
    # These sites block or rate-limit automated clients, so they report
    # 403/429 even though the pages work in a browser.
    r'https?://(www\.)?amazon\.com/.*',
    r'https://(www\.)?(stackoverflow|softwareengineering\.stackexchange)\.com/.*',
    r'https://stackoverflow\.com/.*',
    r'https://(www\.)?reddit\.com/.*',
    r'https://(www\.)?oreilly\.com/.*',
    r'https://(www\.)?packtpub\.com/.*',
    r'https://(www\.)?cambridge\.org/.*',
    r'https://(www\.)?npmjs\.com/.*',
    r'https://(www\.)?mathworks\.com/.*',
    r'https://[a-z0-9.-]*sourceforge\.(net|io)/.*',
    r'https://(www\.)?pythonjobshq\.com.*',
    r'https://web\.archive\.org/.*',
    # Unreachable from GitHub Actions runners, but fine in a browser.
    r'https://dev\.gnupg\.org/.*',
    r'https://(www\.)?emacswiki\.org/.*',
    r'https://macromates\.com/.*',
]
linkcheck_anchors_ignore_for_url = [
    # GitHub renders README anchors client-side.
    r'https://github\.com/.*',
]
