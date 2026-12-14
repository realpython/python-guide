.. meta::
   :description: Isolate each Python project's dependencies in a virtual environment. How to use uv, the built-in venv module and pip, and when to reach for other tools.

.. _virtualenvironments-ref:

Virtual Environments
====================

.. image:: /_static/photos/35294660055_42c02b2316_k_d.jpg

A virtual environment is a self-contained directory with its own Python
interpreter and its own set of installed packages. Give every project one.

Without virtual environments, every project on your machine shares one set of
packages. Sooner or later two projects need different versions of the same
library, or an upgrade for one project quietly breaks another. On many Linux
distributions and on Homebrew's Python, ``pip install`` into the system Python
is refused outright (`PEP 668`_) for exactly this reason.

This page makes a strong recommendation, then shows the standard-library
tools underneath it:

- **For projects, use** `uv`_. It installs Python, creates the environment,
  tracks your dependencies in ``pyproject.toml`` and pins them in a lockfile,
  with one fast tool.
- **Know how** ``venv`` **and** ``pip`` **work.** They ship with Python, every
  other tool builds on the same ideas, and you'll meet them in tutorials,
  CI scripts and servers.

.. _PEP 668: https://peps.python.org/pep-0668/
.. _uv: https://docs.astral.sh/uv/


Make sure you have a terminal
-----------------------------

Every command on this page runs in a *shell* (also called a *terminal* or
*console*), not inside the Python interpreter. If you type ``uv`` or ``python``
at a ``>>>`` prompt and get a ``NameError``, you're in the interpreter: exit
it with ``exit()`` and try again.

If you don't have Python yet, see :ref:`install3-linux`, :ref:`install3-osx`
or :ref:`install3-windows`. With uv you can skip that step, because uv can
install Python for you.


Recommended: uv
---------------

`uv`_ is a project and package manager for Python. If you've used Node.js'
`npm`_ or Rust's `cargo`_, it plays the same role: one command line tool that
manages the interpreter, the environment and the dependencies for a project.
It's also very fast, which makes creating and rebuilding environments cheap.
For a longer walkthrough of uv's project workflow, see Real Python's
`guide to managing Python projects with uv <https://realpython.com/python-uv/>`_.

.. _npm: https://www.npmjs.com/
.. _cargo: https://doc.rust-lang.org/cargo/

Installing uv
~~~~~~~~~~~~~

On macOS and Linux:

.. code-block:: console

    $ curl -LsSf https://astral.sh/uv/install.sh | sh

On Windows, in PowerShell:

.. code-block:: ps1con

    PS> powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"

You can also install it with Homebrew (``brew install uv``), WinGet
(``winget install --id=astral-sh.uv -e``) or ``pipx install uv``. See the
`uv installation docs`_ for all options, and run ``uv self update`` later to
upgrade it.

.. _uv installation docs: https://docs.astral.sh/uv/getting-started/installation/

Starting a project
~~~~~~~~~~~~~~~~~~

Create a project and move into it:

.. code-block:: console

    $ uv init my-project
    $ cd my-project

``uv init`` writes a ``pyproject.toml``, which describes your project and its
dependencies, a ``.python-version`` file and a small starter module. It also
sets up a Git repository if you don't already have one.

To add a dependency, use ``uv add``:

.. code-block:: console

    $ uv add requests

This does three things at once:

- adds ``requests`` to the ``dependencies`` list in ``pyproject.toml``,
- resolves exact versions for it and everything it depends on, and records
  them in ``uv.lock``,
- installs them into a virtual environment in ``.venv/`` inside the project,
  creating it (and downloading a Python interpreter) if needed.

Commit ``pyproject.toml``, ``uv.lock`` and ``.python-version``. Don't commit
``.venv/``; ``uv init`` adds it to ``.gitignore`` for you.

Running code
~~~~~~~~~~~~

Create a ``main.py`` that uses Requests:

.. code-block:: python

    import requests

    response = requests.get("https://httpbin.org/ip")
    print(f"Your IP is {response.json()['origin']}")

Then run it with ``uv run``:

.. code-block:: console

    $ uv run main.py
    Your IP is 8.8.8.8

``uv run`` checks that the environment matches the lockfile, fixes it if it
doesn't, and runs the command inside it. You never have to activate anything,
and you can't accidentally run against stale packages. It works for any
command, not just scripts, for example ``uv run pytest`` or
``uv run python``.

If you prefer an activated shell, that works too. The environment is an
ordinary virtual environment. On macOS and Linux:

.. code-block:: console

    $ source .venv/bin/activate

On Windows, in PowerShell:

.. code-block:: ps1con

    PS> .venv\Scripts\activate

Day-to-day commands
~~~~~~~~~~~~~~~~~~~

``uv add --dev pytest``
  Add a development-only dependency, such as a test runner or linter.

``uv remove requests``
  Remove a dependency.

``uv sync``
  Make ``.venv`` match ``uv.lock`` exactly. Run this after cloning a project
  or pulling someone else's changes.

``uv lock --upgrade``
  Upgrade every locked dependency to the newest versions your constraints
  allow. Use ``--upgrade-package requests`` to upgrade just one.

``uv python install 3.14``
  Install a specific Python version. Change ``.python-version`` (or run
  ``uv python pin``) to switch the project to it.

``uvx ruff check .``
  Run a command line tool in a throwaway environment, without adding it to
  the project. ``uv tool install ruff`` installs it permanently instead.

Projects that use requirements.txt
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Plenty of existing projects don't have a ``pyproject.toml``. uv works with
them too, through a pip-compatible interface:

.. code-block:: console

    $ uv venv
    $ uv pip install -r requirements.txt

``uv venv`` creates ``.venv`` in the current directory, and ``uv pip`` accepts
the same commands and options as ``pip``, only faster.


The standard library: venv and pip
----------------------------------

Python has shipped the `venv`_ module since 3.3, and every Python
installation includes `pip`_. Together they're all you need to work with
virtual environments, and it's worth knowing how they work even if you use uv
day to day. Real Python's
`primer on virtual environments <https://realpython.com/python-virtual-environments-a-primer/>`_
explains what happens under the hood when you create and activate one.

.. _venv: https://docs.python.org/3/library/venv.html
.. _pip: https://pip.pypa.io/

1. Create a virtual environment in your project folder:

   .. code-block:: console

       $ cd my-project
       $ python3 -m venv .venv

   On Windows, use the ``py`` launcher: ``py -m venv .venv``.

   This creates a ``.venv`` folder with its own copy of the Python
   interpreter and an empty ``site-packages`` directory. The name is up to
   you, but ``.venv`` is the common convention and most editors and tools
   look for it.

2. Activate it. On macOS and Linux:

   .. code-block:: console

       $ source .venv/bin/activate

   On Windows, in PowerShell:

   .. code-block:: ps1con

       PS> .venv\Scripts\activate

   Your prompt now starts with ``(.venv)``. While the environment is active,
   ``python`` and ``pip`` refer to the environment's copies, and anything
   you install goes into ``.venv``.

3. Install packages:

   .. code-block:: console

       (.venv) $ python -m pip install requests

4. Record your dependencies so someone else (or a future you) can recreate
   the environment:

   .. code-block:: console

       (.venv) $ python -m pip freeze > requirements.txt

   and later, in a fresh environment:

   .. code-block:: console

       (.venv) $ python -m pip install -r requirements.txt

5. When you're done, deactivate it:

   .. code-block:: console

       (.venv) $ deactivate

A virtual environment is disposable. To start over, delete the folder and
create it again. Never commit it to version control; add it to your ignore
file instead (see :ref:`Version Control Ignores <version_control_ignores>`).

``pip freeze`` lists every installed package with its exact version, which
makes it a simple lockfile. It doesn't separate the packages you asked for
from the ones they pulled in, though, and it has no way to upgrade them
safely. That bookkeeping is what ``pyproject.toml`` plus a lockfile, as uv
manages them, gives you.

.. _pip-virtualenv:

Keeping pip inside virtual environments
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

It's easy to forget to activate an environment and install a package into
your global Python by accident. On many systems that's already refused
(`PEP 668`_). Everywhere else, you can make pip refuse too:

.. code-block:: console

    $ python -m pip config set global.require-virtualenv true

pip now stops with an error when no virtual environment is active. To
override it for a single command, set ``PIP_REQUIRE_VIRTUALENV=false`` in
front of it. uv never installs into the global Python unless you ask it to.

Both pip and uv cache downloaded packages automatically, so creating another
environment with the same dependencies doesn't download them again. There's
nothing to configure.


Other tools
-----------

You'll run into these in existing projects and older tutorials. They all work,
but for a new project uv covers what they do.

`Poetry`_
  A project and dependency manager that predates uv and fills the same role,
  with its own lockfile (``poetry.lock``). If a project already uses it,
  keep using it.

`Pipenv`_
  An earlier dependency manager built around a ``Pipfile`` and
  ``Pipfile.lock``. This guide used to recommend it. It's still maintained,
  but uv and Poetry have largely replaced it for new projects.

`pipx`_
  Installs command line tools written in Python, each in its own isolated
  environment. ``uv tool install`` and ``uvx`` do the same job.

`virtualenv`_
  The third-party tool that ``venv`` was based on. It's a little faster and
  has a few more options, and it's still used under the hood by tools like
  tox and Hatch.

.. _virtualenvwrapper-ref:

`virtualenvwrapper`_
  Shell commands (``mkvirtualenv``, ``workon``) that keep all your
  environments in one central folder instead of inside each project. Handy if
  you switch between many projects from the shell. On Windows, use
  `virtualenvwrapper-win`_.

`direnv`_
  Loads and unloads environment settings when you ``cd`` into or out of a
  directory. With a ``.envrc`` containing ``source .venv/bin/activate``, it
  activates your project's environment automatically.

.. _Poetry: https://python-poetry.org/
.. _Pipenv: https://pipenv.pypa.io/
.. _pipx: https://pipx.pypa.io/
.. _virtualenv: https://virtualenv.pypa.io/
.. _virtualenvwrapper: https://virtualenvwrapper.readthedocs.io/en/latest/
.. _virtualenvwrapper-win: https://github.com/davidmarble/virtualenvwrapper-win/
.. _direnv: https://direnv.net/
