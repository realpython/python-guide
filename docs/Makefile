# Minimal makefile for Sphinx documentation.
# Run "make help" to list the available targets (html, dirhtml, linkcheck, ...).

SPHINXOPTS    ?=
SPHINXBUILD   ?= sphinx-build
SOURCEDIR     = .
BUILDDIR      = _build

help:
	@$(SPHINXBUILD) -M help "$(SOURCEDIR)" "$(BUILDDIR)" $(SPHINXOPTS) $(O)

.PHONY: help netlify git-history serve Makefile

# Production build used by Netlify: dirhtml, plus a root-relative 404.html
# and the files in _extra/ (_redirects, robots.txt).
netlify: git-history dirhtml
	@cp $(BUILDDIR)/dirhtml/404/index.html $(BUILDDIR)/dirhtml/404.html
	@sed -i -e 's/src="..\//src="\//g' $(BUILDDIR)/dirhtml/404.html
	@sed -i -e 's/href="..\//href="\//g' $(BUILDDIR)/dirhtml/404.html
	@cp _extra/* $(BUILDDIR)/dirhtml/

# sitemap.xml takes each page's <lastmod> from git, which needs the full
# history. Fetch it if the build machine made a shallow clone.
git-history:
	@if [ "$$(git rev-parse --is-shallow-repository 2>/dev/null)" = "true" ]; then \
		git fetch --unshallow --quiet || true; \
	fi

# Preview the dirhtml build at http://localhost:8005/
serve:
	cd $(BUILDDIR)/dirhtml && python3 -m http.server 8005

# Route all targets to Sphinx's "make mode".
%: Makefile
	@$(SPHINXBUILD) -M $@ "$(SOURCEDIR)" "$(BUILDDIR)" $(SPHINXOPTS) $(O)
