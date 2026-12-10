:orphan: This article should not be added to a toctree for now

.. meta::
   :description: How to install Python 3 on macOS with the python.org installer, Homebrew, or uv, and avoid the system Python.

.. _install3-osx:


###############################
Installing Python 3 on macOS
###############################

.. image:: /_static/photos/34435689480_2e6f358510_k_d.jpg

macOS doesn't include a usable Python out of the box anymore. The
``python3`` command in a fresh install is a stub that offers to install
Apple's Command Line Tools, which come with a Python 3 that Apple controls
and updates on its own schedule. It's fine for a quick script, but not for
development: it's usually behind the `current Python release
<https://www.python.org/downloads/macos/>`_, and you can't upgrade it.

Install your own Python 3 with one of the options below. If you just want
the quickest route, :ref:`uv <installation>` works on macOS too.


*************************************
Option 1: The python.org Installer
*************************************

Download the latest macOS installer from
`python.org <https://www.python.org/downloads/macos/>`_ and run it. It
installs a universal build that runs natively on both Apple silicon and Intel
Macs, and adds ``python3`` and ``pip3`` to your ``PATH``.

When it finishes, double-click **Install Certificates.command** in the
``/Applications/Python 3.x`` folder it opens. That sets up the SSL root
certificates Python needs to make HTTPS requests.

This is the simplest choice if you don't otherwise use a package manager.


*******************
Option 2: Homebrew
*******************

If you already use `Homebrew <https://brew.sh>`_, install Python with it:

.. code-block:: console

    $ brew install python

Homebrew's Python is upgraded along with everything else when you run
``brew upgrade``. That's convenient, but it also means a minor-version bump
(say, from 3.14 to 3.15) can arrive unannounced and break existing virtual
environments. Recreate them when that happens; they're disposable.

Homebrew marks its Python as externally managed, so ``pip install`` outside a
virtual environment is refused. That's on purpose: install project packages
into a :ref:`virtual environment <virtualenvironments-ref>`, and command line
tools with ``uv tool install`` or ``pipx``.

To install Homebrew itself, see the instructions at `brew.sh
<https://brew.sh>`_.


*********************
Working with Python 3
*********************

On macOS, the command is ``python3``, not ``python``:

.. code-block:: console

    $ python3 --version
    Python 3.x.y

Inside an activated virtual environment, ``python`` and ``pip`` work too and
point to the environment's interpreter. If ``python3`` still reports Apple's
version, check that the new install comes first on your ``PATH``
(``which -a python3`` lists every match in order).


********************
Virtual Environments
********************

Whichever way you installed Python, the next step is to set up a virtual
environment for each project, so you can install dependencies without them
clashing.

So, onward! To the :ref:`Virtual Environments <virtualenvironments-ref>` docs!

--------------------------------

This page is a remixed version of `another guide <https://web.archive.org/web/2019/https://www.stuartellis.name/articles/python-development-windows/>`_,
which is available under the same license.
