.. meta::
   :description: The quickest way to install Python on macOS, Windows, or Linux with uv, plus links to native installation guides for each operating system.

.. _installation:


##########################
Properly Installing Python
##########################

.. image:: /_static/photos/36137232412_fdcb0f84eb_k_d.jpg

There's a good chance you already have some Python on your computer. Most
Linux distributions ship one, and macOS offers to install one with Apple's
developer tools. That Python belongs to the operating system, though. It's
often a few versions behind, and other parts of the system depend on it, so
don't build your projects on it.

You want a current Python 3 that you control. There are two good ways to get
one.


*****************************
The Quick Way: uv, on Any OS
*****************************

`uv <https://docs.astral.sh/uv/>`_ installs Python for you, in your user
account, without touching the system Python. It's the same tool this guide
recommends for :ref:`managing projects <virtualenvironments-ref>`, so one
install covers both.

On macOS and Linux:

.. code-block:: console

    $ curl -LsSf https://astral.sh/uv/install.sh | sh

On Windows, in PowerShell:

.. code-block:: ps1con

    PS> powershell -ExecutionPolicy ByPass `
    >>     -c "irm https://astral.sh/uv/install.ps1 | iex"

Then install the latest Python:

.. code-block:: console

    $ uv python install

Check that it worked:

.. code-block:: console

    $ uv run python --version

That's it. Inside a uv project, ``uv run`` and ``uv sync`` pick the right
Python for you automatically, and download it if it's missing. To install
another version alongside, name it: ``uv python install 3.13``.


****************************
The Native Way, for Your OS
****************************

If you'd rather use your operating system's own installer or package manager,
for example on a locked-down work machine or a server, or because you like
your Python where your other tools are, follow the guide for your system:

- :ref:`Installing Python 3 on macOS <install3-osx>`: the python.org installer
  or Homebrew.
- :ref:`Installing Python 3 on Windows <install3-windows>`: the Python install
  manager.
- :ref:`Installing Python 3 on Linux <install3-linux>`: your distribution's
  packages.

For a longer walkthrough with screenshots for each operating system, see
Real Python's guide to
`installing Python <https://realpython.com/installing-python/>`_.

Not sure which version to pick? Use the newest Python 3 release. See
:ref:`which-python` for more.


********************
Virtual Environments
********************

Whichever way you installed Python, the next step is to set up a virtual
environment for each project, so you can install dependencies without them
clashing.

So, onward! To the :ref:`Virtual Environments <virtualenvironments-ref>` docs!

