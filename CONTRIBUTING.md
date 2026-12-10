How to contribute
-----------------

This guide is under heavy development. If you would like to contribute, please
see:

https://docs.python-guide.org/notes/contribute/

How to test your changes
------------------------

The html version of this guide is built with [Sphinx](https://www.sphinx-doc.org/). You need Python 3.13 or newer (see `runtime.txt`). Install the pinned dependencies into a virtual environment:

``` bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Then, from the repository root, run ```make html``` (or ```make dirhtml```, which matches the URL layout of the live site). Sphinx will generate the HTML in `docs/_build/html/` (or `docs/_build/dirhtml/`).

To check the guide's external links for 404s and redirects, run ```make linkcheck``` (results in `docs/_build/linkcheck/output.txt`), or start the "Link check" workflow from the repository's Actions tab. Sites that block automated checks are listed in `linkcheck_ignore` in `docs/conf.py`.

To update the pinned dependencies, edit `requirements-to-freeze.txt`, install it into a fresh virtual environment, and run `pip freeze > requirements.txt`.

After navigating to this folder, you can then use Python's built in web server to view your changes locally:

``` bash
python3 -m http.server
```

By default, `http.server` listens on every IP address bound on your host on port 8000. To bind to a specific one, say, localhost on port 8005:

``` bash
python3 -m http.server 8005 --bind 127.0.0.1
```

Style Guide
-----------

For all contributions, please follow the `Guide Style Guide`:

https://docs.python-guide.org/notes/styleguide/
