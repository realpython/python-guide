# Minimal makefile for Sphinx documentation.
# Run "make help" to list the available targets (html, dirhtml, linkcheck, ...).

SPHINXOPTS    ?=
SPHINXBUILD   ?= sphinx-build
SOURCEDIR     = .
BUILDDIR      = _build

help:
	@$(SPHINXBUILD) -M help "$(SOURCEDIR)" "$(BUILDDIR)" $(SPHINXOPTS) $(O)

.PHONY: help netlify serve Makefile

# Production build used by Netlify: dirhtml, plus a root-relative 404.html
# and the files in _extra/ (_redirects, robots.txt).
netlify: dirhtml
	@cp $(BUILDDIR)/dirhtml/404/index.html $(BUILDDIR)/dirhtml/404.html
	@sed -i -e 's/src="..\//src="\//g' $(BUILDDIR)/dirhtml/404.html
	@sed -i -e 's/href="..\//href="\//g' $(BUILDDIR)/dirhtml/404.html
	@cp _extra/* $(BUILDDIR)/dirhtml/

# Preview the dirhtml build at http://localhost:8005/
serve:
	cd $(BUILDDIR)/dirhtml && python3 -m http.server 8005

# Route all targets to Sphinx's "make mode".
%: Makefile
	@$(SPHINXBUILD) -M $@ "$(SOURCEDIR)" "$(BUILDDIR)" $(SPHINXOPTS) $(O)
