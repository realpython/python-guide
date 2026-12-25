.. meta::
   :description: Become a better Python programmer by reading great code: how to approach an unfamiliar codebase, and well-written open source Python projects to study.



##################
Reading Great Code
##################

.. image:: /_static/photos/34689452831_93d7fd0571_k_d.jpg

One of the secrets of becoming a great Python programmer is to read,
and understand excellent code.

Excellent code typically follows the guidelines outlined in
:ref:`code_style`, and does its best to express a clear and concise
intent to the reader.


*****************
How to Read Code
*****************

Reading a project from the first file to the last rarely works. Try this
instead:

1. **Use it first.** Install the project and write a small program with it, so
   you know what the code is supposed to do.
2. **Find the way in.** Look at :file:`pyproject.toml` for the commands it
   installs, and at the package's :file:`__init__.py` for its public names.
3. **Follow one call.** Pick a function you've used and trace what happens. Put
   a ``breakpoint()`` in your own program and step into the library with a
   debugger.
4. **Read the tests.** They show how each part is meant to be used, including
   the odd cases.
5. **Ask why.** When a line looks strange, ``git blame`` leads to the commit and
   often to the discussion behind it.

From the Python prompt, :func:`inspect.getsource` shows the source of most
functions and classes. In IPython, type ``??`` after the name.


****************
Projects to Read
****************

Start small, and with something you already use:

- **The standard library** is written in Python for the most part, and it's
  already on your machine. Try :mod:`textwrap`, :mod:`dataclasses`, or
  :mod:`contextlib`. The top of each documentation page links to the source.

- `Requests <https://github.com/psf/requests>`_ is an HTTP library, written in
  Python, for human beings. Read it to see how a small public API can sit in
  front of a lot of detail.

- `Tablib <https://github.com/jazzband/tablib>`_ is a format-agnostic tabular
  dataset library. Each file format lives in its own small module, which makes
  it a good example of a plugin-like design.

- `Flask <https://github.com/pallets/flask>`_ is a microframework for web
  applications, based on Werkzeug and Jinja. The code is compact, and the
  documentation explains the reasons behind the design.

- `Werkzeug <https://github.com/pallets/werkzeug>`_ is the toolkit underneath
  Flask. It has request and response objects, URL routing, and a debugger. Read
  it after Flask to see what a framework is built on.

- `HTTPX <https://github.com/encode/httpx>`_ is a newer HTTP client with full
  type hints. Read it to see how one library supports both sync and ``async``
  code.

- `Rich <https://github.com/Textualize/rich>`_ prints colorful tables, progress
  bars, and tracebacks in the terminal. It shows how a protocol of a few special
  methods lets many different objects work together.
