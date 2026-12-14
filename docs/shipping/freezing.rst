.. meta::
   :description: Freeze Python code into standalone executables and installers for Windows, macOS, and Linux with PyInstaller, Nuitka, Briefcase, or cx_Freeze.

.. _freezing-your-code-ref:


##################
Freezing Your Code
##################

.. image:: /_static/photos/33907151034_e0a9e53402_k_d.jpg

"Freezing" your code is creating a single-file executable file to distribute
to end-users, that contains all of your application code as well as the
Python interpreter.

The advantage of distributing this way is that your application will "just
work", even if the user doesn't already have the required version of Python
(or any) installed. On Windows, and even on many Linux distributions and
macOS, the right version of Python will not already be installed.

Besides, end-user software should always be in an executable format. Files
ending in ``.py`` are for software engineers and system administrators.

One disadvantage of freezing is that it will increase the size of your
distribution by about 10 MB or more, the size of the interpreter and the
parts of the standard library you use. Also, you will be responsible for shipping
updated versions of your application when security vulnerabilities to
Python are patched.

This page makes a recommendation first, then covers the alternatives:

- **To turn a script into an executable, use** `PyInstaller`_.
- **To ship a desktop app with a proper installer, use** `Briefcase`_.

.. _PyInstaller: https://pyinstaller.org/
.. _Briefcase: https://briefcase.readthedocs.io/


************************
Alternatives to Freezing
************************

:ref:`Packaging your code <packaging-your-code-ref>` is for distributing
libraries or tools to other developers. For a command line tool aimed at
developers, publishing it to PyPI is often enough: users can install it into
its own isolated environment with ``uv tool install`` or `pipx
<https://pipx.pypa.io/>`_, without freezing anything.

On Linux, an alternative to freezing is to
:ref:`create a Linux distro package <packaging-for-linux-distributions-ref>`
(e.g. .deb files for Debian or Ubuntu, or .rpm files for Red Hat and SuSE.)


****************
Before You Start
****************

A few rules apply to every tool on this page:

- **Build on each platform you ship to.** None of these tools cross-compile:
  a Windows executable is built on Windows, a macOS app on macOS. A CI matrix
  with one job per operating system is the usual way to do it (see
  :doc:`/scenarios/ci`).
- **Build on the oldest system you support.** A Linux executable built on a
  new distribution often won't run on an older one, because it links against
  the build machine's C library.
- **Sign your executables.** Unsigned apps trigger warnings from Windows
  SmartScreen, and macOS Gatekeeper refuses to open them unless they are
  signed and notarized with an Apple Developer ID.
- **Expect antivirus false positives,** especially for single-file Windows
  executables. Signing helps.


***********
PyInstaller
***********

`PyInstaller`_ is the most widely used freezing tool. It runs on Windows,
macOS, and Linux, supports current Python versions, and knows how to bundle
most popular libraries through its collection of hooks. Its license is the
GPL with an exception that lets you ship applications under any license. For
a full walkthrough, including common pitfalls, see Real Python's
`PyInstaller tutorial <https://realpython.com/pyinstaller-python/>`_.

Install it into your project's environment, then point it at your entry
script:

.. code-block:: console

    $ pip install pyinstaller
    $ pyinstaller script.py

This creates:

- a :file:`script.spec` file, analogous to a ``make`` file
- a :file:`build` folder, that holds some log files
- a :file:`dist/script` folder, that holds the executable and the libraries
  it needs

Distribute the whole :file:`dist/script` folder. To get a single file
instead, pass ``--onefile``. A one-file executable unpacks itself into a
temporary folder every time it starts, so it starts more slowly than the
folder version.

For a GUI application, pass ``--windowed`` so no console window opens on
Windows. On macOS, the same option creates a :file:`script.app` bundle. Add
an icon with ``--icon``:

.. code-block:: console

    $ pyinstaller --windowed --icon=app.ico script.py

The :file:`script.spec` file can be edited to `customize the build
<https://pyinstaller.org/en/stable/spec-files.html>`_, for example to bundle
data files or include libraries PyInstaller can't detect on its own. Once
you've edited it, build from the spec file instead of the script:

.. code-block:: console

    $ pyinstaller script.spec

PyInstaller is the recommended tool for turning a Python program into an
executable.


*********
Briefcase
*********

`Briefcase`_, from the `BeeWare <https://beeware.org/>`_ project, goes a
step further than PyInstaller: it builds a native installer for each
platform, such as an MSI on Windows, a signed DMG on macOS, and a Flatpak,
AppImage or distribution package on Linux. It can also build iOS and Android
apps from the same project.

.. code-block:: console

    $ pip install briefcase
    $ briefcase new
    $ briefcase create
    $ briefcase build
    $ briefcase package

Briefcase expects your project to follow its layout and to be configured in
:file:`pyproject.toml`, so it's easiest to adopt at the start of a project.
It works with any GUI toolkit, and pairs naturally with BeeWare's own
:ref:`Toga <gui-toga-ref>`.


******
Nuitka
******

`Nuitka <https://nuitka.net/>`_ takes a different approach from the
other tools on this page: it compiles your Python code to C and then to a
native executable, instead of bundling the interpreter with your bytecode.
It runs on Windows, macOS, and Linux, supports current Python 3 versions,
and can build either a standalone folder or a single file:

.. code-block:: console

    $ pip install nuitka
    $ python -m nuitka --standalone --onefile myapp.py

Compiled programs often start faster, and the result is harder to reverse
engineer than bytecode. The trade-offs are longer build times and the need
for a C compiler on the build machine.


***********
Other Tools
***********

`cx_Freeze <https://cx-freeze.readthedocs.io/>`_
  A cross-platform freezing tool configured from :file:`pyproject.toml` or a
  :file:`setup.py` script. It can produce MSI installers on Windows and DMG
  images on macOS.

`py2app <https://py2app.readthedocs.io/>`_
  Builds macOS application bundles only. Use it when you need fine control
  over the bundle that PyInstaller doesn't offer.

`py2exe <https://github.com/py2exe/py2exe>`_
  Builds Windows executables only. It's maintained again after a long
  pause, but has no advantage over PyInstaller for new projects.

Older guides also recommend bbFreeze. It only ever supported Python 2 and
hasn't been released since 2014. Use PyInstaller instead.
