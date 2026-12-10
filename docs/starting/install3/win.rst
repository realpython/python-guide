.. meta::
   :description: How to install Python 3 on Windows with the Python install manager or uv, and run it with the py command.

.. _install3-windows:


##############################
Installing Python 3 on Windows
##############################

.. image:: /_static/photos/34435689480_2e6f358510_k_d.jpg

Windows doesn't ship with Python. Typing ``python`` in a fresh install
opens the Microsoft Store instead, through a shortcut Windows calls an *app
execution alias*.

The official way to install Python on Windows is the **Python install
manager**. It installs and updates Python versions for you, and gives you the
``py`` command to run them. If you just want the quickest route,
:ref:`uv <installation>` works on Windows too.


*****************************
The Python Install Manager
*****************************

Install it from the `Microsoft Store
<https://apps.microsoft.com/detail/9NQ7512CXL7T>`_, from `python.org
<https://www.python.org/downloads/windows/>`_, or with WinGet:

.. code-block:: ps1con

    PS> winget install 9NQ7512CXL7T

The first time you run it, it checks your configuration and offers to fix
common problems. Then install the latest Python:

.. code-block:: ps1con

    PS> py install default

``py`` on its own starts the newest installed Python, and ``py -V:3.14``
picks a specific one. Some useful commands:

``py list``
  Show the Python versions you have installed.

``py list --online``
  Show the versions you can install, including free-threaded builds.

``py install 3.14``
  Install another version alongside.

``py uninstall 3.14``
  Remove one.

The install manager replaces the traditional ``.exe`` installer, which
python.org stops releasing after Python 3.15. If you have an older Python
that you installed with it, you can leave it in place; ``py list`` shows it
alongside the new ones.


*******************
Running Python
*******************

Use ``py`` to start Python and to run modules, including pip:

.. code-block:: ps1con

    PS> py --version
    PS> py -m pip --version

The ``python`` and ``python3`` commands work too, once the install manager
has set up its aliases. If they still open the Microsoft Store, turn off the
store aliases under *Settings → Apps → Advanced app settings → App execution
aliases*.

Inside an activated virtual environment, ``python`` and ``pip`` always point
to the environment's interpreter, whichever way you installed Python.

For a complete Windows setup beyond Python itself, including Windows
Terminal, Git and an editor, see Real Python's guide to
`setting up Windows for Python coding <https://realpython.com/python-coding-setup-windows/>`_.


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
