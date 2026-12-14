.. meta::
   :description: Pick a code editor or IDE for Python: VS Code, PyCharm, Vim and Neovim, Emacs, Zed and more, plus language servers, interpreter version tools, and better REPLs.

Your Development Environment
============================

.. image:: /_static/photos/33175624924_7febc46cc4_k_d.jpg

Just about anything that can edit plain text will work for writing Python
code. A good editor makes your life easier by catching mistakes as you type,
jumping to definitions, and running your tests and debugger.

This page makes a recommendation first, then covers the alternatives:

- **If you're not sure, use** `Visual Studio Code`_ **with the Python
  extension.** It's free, runs everywhere, and is the most used Python editor.
- **If you want a full IDE with everything built in, use** `PyCharm`_.
- **Whatever you use, connect it to** :ref:`Ruff <ruff-ref>` **and a type
  checker,** so you see the same warnings in the editor as in CI.

.. _Visual Studio Code: https://code.visualstudio.com/
.. _PyCharm: https://www.jetbrains.com/pycharm/

Real Python's `guide to Python IDEs and code editors
<https://realpython.com/python-ides-code-editors-guide/>`_ compares the
popular options in more depth.


Language Servers
::::::::::::::::

Most editors no longer understand Python on their own. They talk to a
*language server*, a separate program that analyzes your code and provides
completion, go-to-definition, rename, and error checking. Because the
protocol is shared, the same server works in VS Code, Vim, Emacs, Zed and
others, so you can switch editors without losing features.

The ones worth knowing:

`Pyright <https://microsoft.github.io/pyright/>`_ and `basedpyright <https://docs.basedpyright.com/>`_
  Microsoft's type checker and language server, and a community fork with
  extra features that works in any editor. VS Code's Pylance extension is
  built on Pyright.

`ty <https://docs.astral.sh/ty/>`_
  Astral's type checker and language server, written in Rust and very fast
  on large codebases.

`Ruff <https://docs.astral.sh/ruff/editors/>`_
  Ruff's built-in ``ruff server`` provides linting, quick fixes, and
  formatting in the editor. Run it alongside one of the servers above.

Point the language server at your project's virtual environment (with uv,
the :file:`.venv` folder in your project) so it can find your installed
packages. Most editors detect it automatically.


Code Editors
::::::::::::

Visual Studio Code
------------------

`Visual Studio Code`_ is a free, open source code editor from Microsoft for
Windows, macOS, and Linux. Install Microsoft's `Python extension
<https://marketplace.visualstudio.com/items?itemName=ms-python.python>`_ to
get completion, type checking through Pylance, debugging, test discovery,
virtual environment selection, and Jupyter notebooks. Add the `Ruff extension
<https://marketplace.visualstudio.com/items?itemName=charliermarsh.ruff>`_
for linting and formatting.

Several editors are built on VS Code, such as Cursor and Posit's `Positron
<https://positron.posit.co/>`_ for data science. They work much the same way,
though some Microsoft extensions, including Pylance, are licensed for VS Code
only, so those editors use alternatives like basedpyright.

VS Code is the recommended editor for Python developers who don't already
have a favorite.

Vim and Neovim
--------------

Vim is a text editor which uses keyboard shortcuts for editing instead of
menus or icons. `Neovim <https://neovim.io/>`_ is a modernized fork with a
built-in language server client, and is where most of the Python plugin
work happens today.

If you only develop in Python, a good start is to set the default settings
for indentation and line-wrapping to values compliant with :pep:`8`. In your
home directory, open a file called :file:`.vimrc` and add the following
lines::

    set textwidth=79  " lines longer than 79 columns will be broken
    set shiftwidth=4  " operation >> indents 4 columns
    set tabstop=4     " a hard TAB displays as 4 columns
    set expandtab     " insert spaces when hitting TABs
    set softtabstop=4 " insert/delete 4 spaces for TAB/BACKSPACE
    set shiftround    " round indent to multiple of 'shiftwidth'
    set autoindent    " align the new line indent with the previous line

For completion and error checking, connect a language server. In Neovim,
`nvim-lspconfig <https://github.com/neovim/nvim-lspconfig>`_ has ready-made
configurations for basedpyright, ty, and Ruff. In Vim, use a plugin such as
`ALE <https://github.com/dense-analysis/ale>`_ or `vim-lsp
<https://github.com/prabirshrestha/vim-lsp>`_.

Emacs
-----

Emacs is another powerful text editor. It is fully programmable (Lisp), but
it can be some work to wire up correctly. Emacs comes with a Python mode, and
since Emacs 29 it also includes `Eglot
<https://www.gnu.org/software/emacs/manual/html_mono/eglot.html>`_, a language
server client: install a language server, then run ``M-x eglot`` in a Python
file. `Python Programming in Emacs
<https://www.emacswiki.org/emacs/PythonProgrammingInEmacs>`_ at EmacsWiki
covers more options.

Zed
---

`Zed <https://zed.dev/>`_ is a fast, open source editor written in Rust for
macOS, Linux, and Windows. It supports Python out of the box, using basedpyright
and Ruff as its `default language servers
<https://zed.dev/docs/languages/python>`_.

Sublime Text
------------

`Sublime Text <https://www.sublimetext.com/>`_ is a fast commercial editor for
code, markup, and prose, with a free evaluation. It uses Python for its plugin
API. Install the `LSP <https://lsp.sublimetext.io/>`_ package to connect it to
a Python language server.


IDEs
::::

PyCharm
-------

`PyCharm`_ is developed by JetBrains, also known for IntelliJ IDEA. It has its
own code analysis, so it needs no language server, and bundles a debugger,
test runner, database tools, and support for Django, Flask, and FastAPI.

Since 2025, PyCharm is a single product: the core features, including
Jupyter notebooks, are free, and a Pro subscription adds web framework,
database, and remote development tools. Most of PyCharm's features can also
be added to IntelliJ IDEA with the `Python plugin
<https://plugins.jetbrains.com/plugin/631-python>`_.

PyCharm is the recommended IDE for Python developers who want everything in
one tool.

Spyder
------

`Spyder <https://www.spyder-ide.org/>`_ is an open source IDE geared toward
scientific Python and data analysis, with a variable explorer, an IPython
console, and inline plots, in the spirit of MATLAB or RStudio.

Thonny
------

`Thonny <https://thonny.org/>`_ is a simple IDE for beginners. It comes with
Python built in, and its debugger steps through code one expression at a
time, showing how Python evaluates it. It runs well on the Raspberry Pi.

Wing
----

`Wing <https://wingware.com/>`_ is a commercial Python IDE with a strong
debugger, available on Windows, macOS, and Linux. Wing Personal is free.

Eric
----

`Eric <https://eric-ide.python-projects.org/>`_ is a full featured open
source Python IDE, written in Python and based on the Qt GUI toolkit.

Older guides also recommend Atom, Komodo IDE, Enthought Canopy, NINJA-IDE,
and Mu. Atom was shut down in 2022, Mu is no longer maintained, and the
others haven't been developed in years. Use one of the editors above instead.


Interpreter Tools
:::::::::::::::::


Virtual Environments
--------------------

Virtual Environments provide a powerful way to isolate project package
dependencies. This means that you can use packages particular to a Python
project without installing them system wide and thus avoiding potential
version conflicts.

To start using and see more information:
:doc:`Virtual Environments </dev/virtualenvs>` docs.


Managing Python Versions
------------------------

To work on projects that need different Python versions, use `uv
<https://docs.astral.sh/uv/guides/install-python/>`_. It downloads and
installs any version on request, and picks the right one per project from a
:file:`.python-version` file:

.. code-block:: console

    $ uv python install 3.13
    $ uv python pin 3.13

On Windows, the :ref:`Python install manager <install3-windows>` manages
multiple versions too.

`pyenv <https://github.com/pyenv/pyenv>`_ is the older tool for the same job.
It builds each version from source and switches between them with
``shims``, small programs that stand in for ``python`` on your ``PATH``. It's
still maintained, and a good choice if you prefer to keep Python versions
separate from your project tools.


Other Tools
:::::::::::

The Python REPL
---------------

The interactive interpreter you get by running ``python`` has improved a lot.
Since Python 3.13 it has color, multi-line editing, history browsing, and
paste mode out of the box, so for quick experiments you may not need anything
else.

IDLE
----

:ref:`IDLE <python:idle>` is an integrated development environment that is
part of the Python standard distribution. It is completely written in Python
and uses the Tkinter GUI toolkit. Though IDLE is not suited for full-blown
development using Python, it is quite helpful to try out small Python
snippets and experiment with different features in Python.

IPython
-------

`IPython <https://ipython.org/>`__ is an enhanced interactive shell, and the
kernel behind Python in Jupyter notebooks. It adds rich tab completion,
object introspection with ``?``, "magic" commands such as ``%timeit`` and
``%debug``, and shell access with ``!``:

.. code-block:: console

    $ uv tool install ipython

bpython and ptpython
--------------------

`bpython <https://bpython-interpreter.org/>`__ and `ptpython
<https://github.com/prompt-toolkit/ptpython>`_ are alternative REPLs with
syntax highlighting, completion as you type, and function signatures shown
inline. ptpython adds Vim and Emacs key bindings and can embed IPython.

.. code-block:: console

    $ uv tool install ptpython
