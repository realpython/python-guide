.. meta::
   :description: How to install Python 3 on Linux from your distribution's packages or with uv, including Ubuntu, Debian and Fedora.

.. _install3-linux:


############################
Installing Python 3 on Linux
############################

.. image:: /_static/photos/34435689480_2e6f358510_k_d.jpg

Almost every Linux distribution ships with Python 3, because parts of the
system are written in it. Check what you have:

.. code-block:: console

    $ python3 --version

That system Python belongs to your distribution. Don't upgrade it, replace it
or ``pip install`` into it, because system tools depend on the exact packages
it has. Most distributions now enforce this: ``pip install`` outside a
virtual environment fails with an *externally-managed-environment* error
(`PEP 668`_). Install your project's packages into a :ref:`virtual
environment <virtualenvironments-ref>` instead.

If the system version is recent enough for you, you're almost done. If you
need a newer one, or several versions side by side, :ref:`uv
<installation>` is the easiest route on any distribution. It installs Python
in your home directory, needs no ``sudo``, and leaves the system Python alone.

.. _PEP 668: https://peps.python.org/pep-0668/


*****************
Ubuntu and Debian
*****************

Debian-based distributions split Python into several packages. Install
``venv`` and ``pip`` support along with the interpreter:

.. code-block:: console

    $ sudo apt update
    $ sudo apt install python3 python3-venv python3-pip

Without ``python3-venv``, ``python3 -m venv`` fails with a message about
``ensurepip``.

Each Ubuntu release ships one Python 3 version and keeps it for the life of
that release. If you need a newer one, use uv as described above. On Ubuntu,
the `deadsnakes PPA <https://launchpad.net/~deadsnakes/+archive/ubuntu/ppa>`_
offers newer versions as ``apt`` packages too, for example
``sudo apt install python3.15 python3.15-venv`` after adding it with
``sudo add-apt-repository ppa:deadsnakes/ppa``.

.. note::
    The deadsnakes PPA is maintained by volunteers, not by Canonical or the
    Python core team, and its description says there's no guarantee of timely
    security updates. It's fine for development machines. For production
    servers, prefer the Python that ships with your distribution, or build and
    patch your own.


******
Fedora
******

Fedora usually ships the newest Python soon after release, and packages
other versions alongside it:

.. code-block:: console

    $ sudo dnf install python3

To add another version, install it by name, for example
``sudo dnf install python3.13``. See `multiple Python versions available in
Fedora`_ for the full list.

.. _multiple Python versions available in Fedora: https://developer.fedoraproject.org/tech/languages/python/multiple-pythons.html


***********************
Other Distributions
***********************

Use your distribution's package manager. The package is almost always called
``python3``, or just ``python`` on Arch Linux. If your distribution splits out
``venv`` or ``pip``, install those too.


*********************
Working with Python 3
*********************

On most distributions the command is ``python3``. Plain ``python`` may not
exist at all, and on some older systems it still means Python 2. Debian and
Ubuntu offer a ``python-is-python3`` package if you want ``python`` to work.

.. code-block:: console

    $ python3 --version
    $ python3 -m pip --version

Inside an activated virtual environment, ``python`` and ``pip`` always point
to the environment's interpreter, so you don't need to worry about the
difference there.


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
