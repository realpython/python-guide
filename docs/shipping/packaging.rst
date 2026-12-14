.. meta::
   :description: Package Python code with pyproject.toml, build and publish it to PyPI with uv and trusted publishing, host a private index, or package for Linux distributions.

.. _packaging-your-code-ref:


###################
Packaging Your Code
###################

.. image:: /_static/photos/36137234682_be6898bf57_k_d.jpg

Package your code to share it with other developers. For example,
to share a library for other developers to use in their application,
or a development tool like pytest.

An advantage of this method of distribution is its well established ecosystem
of tools such as PyPI and pip, which make it easy for other developers to
download and install your package either for casual experiments, or as part of
large, professional systems.

It is a well-established convention for Python code to be shared this way.
If your code isn't packaged on PyPI, then it will be harder
for other developers to find it and to use it as part of their existing
process. They will regard such projects with substantial suspicion of being
either badly managed or abandoned.

The downside of distributing code like this is that it relies on the
recipient understanding how to install the required version of Python,
and being able and willing to use tools such as pip to install your code's
other dependencies. This is fine when distributing to other developers, but
makes this method unsuitable for distributing applications to end-users.

The `Python Packaging User Guide <https://packaging.python.org/>`_
provides an extensive guide on creating and maintaining Python packages.


*************************
Alternatives to Packaging
*************************

To distribute applications to end-users, you should
:ref:`freeze your application <freezing-your-code-ref>`.

On Linux, you may also want to consider
:ref:`creating a Linux distro package <packaging-for-linux-distributions-ref>`
(e.g. a .deb file for Debian or Ubuntu.)


*********************
For Python Developers
*********************

If you're writing an open source Python library or tool, `PyPI
<https://pypi.org/>`_, the Python Package Index, is the place to host it.
Real Python has a step-by-step `tutorial on publishing a package to PyPI
<https://realpython.com/pypi-publish-python-package/>`_.

A package is described by a single :file:`pyproject.toml` file, which holds
its name, version, dependencies, and the *build backend* that turns your
source code into files PyPI can serve. Older guides use :file:`setup.py` and
``python setup.py sdist upload``. Don't: running :file:`setup.py` directly is
deprecated, and ``distutils`` was removed from the standard library in
Python 3.12.


Building and Publishing with uv
-------------------------------

If you use :ref:`uv <virtualenvironments-ref>` for your project, it covers the
whole cycle. Start a library with a :file:`src/` layout and a ready-made
:file:`pyproject.toml`:

.. code-block:: console

    $ uv init --lib mypackage
    $ cd mypackage

Build a source distribution and a wheel into :file:`dist/`, then upload them:

.. code-block:: console

    $ uv build
    $ uv publish

``uv init`` picks uv's own build backend, ``uv_build``, which is fast and
needs no configuration for pure-Python packages. If you need build hooks,
data files outside your package, or a project that isn't managed with uv,
`Hatchling <https://hatch.pypa.io/latest/>`_ is the most common alternative,
and ``setuptools`` remains the backend for projects with C extensions built
the traditional way. Whichever backend you choose, the ``[project]`` table
in :file:`pyproject.toml` stays the same.

Without uv, the standard tools are `build <https://build.pypa.io/>`_ and
`twine <https://twine.readthedocs.io/>`_:

.. code-block:: console

    $ python -m pip install build twine
    $ python -m build
    $ python -m twine upload dist/*

Test the whole flow against `TestPyPI <https://test.pypi.org/>`_ before your
first real release.


Trusted Publishing
------------------

Don't keep a long-lived PyPI API token in your CI secrets. `Trusted
publishing <https://docs.pypi.org/trusted-publishers/>`_ lets PyPI accept
uploads from a specific GitHub Actions workflow (or GitLab CI, Google Cloud,
or ActiveState) using a short-lived token, so there is no password to leak.
Set up the publisher in your project's settings on PyPI, then publish from a
workflow that has the ``id-token: write`` permission. Both ``uv publish``
and the official `pypa/gh-action-pypi-publish
<https://github.com/pypa/gh-action-pypi-publish>`_ action pick it up with no
credentials configured. See :doc:`/scenarios/ci` for setting up GitHub
Actions.


Private Package Indexes
-----------------------

If your packages are proprietary, host them on a private index and point
pip or uv at it with ``--index-url`` or ``--extra-index-url``.

For a team, a hosted registry is the least work: `AWS CodeArtifact
<https://aws.amazon.com/codeartifact/>`_, `Google Artifact Registry
<https://cloud.google.com/artifact-registry>`_, `Azure Artifacts
<https://learn.microsoft.com/azure/devops/artifacts/>`_, `GitLab's package
registry <https://docs.gitlab.com/user/packages/pypi_repository/>`_, and
`JFrog Artifactory <https://jfrog.com/artifactory/>`_ all speak the same
protocol as PyPI. To run your own, `pypiserver
<https://pypi.org/project/pypiserver/>`_ is a minimal server, and `devpi
<https://devpi.net/>`_ adds a caching mirror of PyPI and staged releases.

For a handful of packages on one machine, you don't need a server at all.
Put the wheels in a directory and tell the installer to look there:

.. code-block:: console

    $ pip install --find-links=./wheels MyPackage
    $ uv pip install --find-links=./wheels MyPackage

Watch out for *dependency confusion*: if you use ``--extra-index-url`` and a
package with the same name as one of your private packages appears on PyPI,
pip may install the public one. Give private packages a name nobody else
will use, or with uv, pin each package to its index with ``[tool.uv.sources]``.

.. _packaging-for-linux-distributions-ref:


***********************
For Linux Distributions
***********************

Creating a Linux distro package is arguably the "right way" to distribute code
on Linux.

Because a distribution package doesn't include the Python interpreter, it
makes the download and install about 2-12 MB smaller than
:ref:`freezing your application <freezing-your-code-ref>`.

Also, if a distribution releases a new security update for Python, then your
application will automatically start using that new version of Python.

Creating and maintaining the different configurations required for
each distribution's format (e.g. .deb for Debian/Ubuntu, .rpm for Red
Hat/Fedora, etc.) is a fair amount of work. If your code is an application that
you plan to distribute on other platforms, then you'll also have to create and
maintain the separate config required to freeze your application for Windows
and macOS. It would be much less work to simply create and maintain a single
config for one of the cross platform :ref:`freezing tools
<freezing-your-code-ref>`, which will produce stand-alone executables for all
distributions of Linux, as well as Windows and macOS.

Creating a distribution package is also problematic if your code is for a
version of Python that isn't currently supported by a distribution.
Having to tell *some versions* of Ubuntu end-users that they need to add `the
'dead-snakes' PPA <https://launchpad.net/~deadsnakes/+archive/ubuntu/ppa>`_
using `sudo apt-repository` commands before they can install your .deb file
makes for an extremely hostile user experience. Not only that, but you'd have
to maintain a custom equivalent of these instructions for every distribution,
and worse, have your users read, understand, and act on them.

Having said all that, here's how to do it:

* `Fedora <https://docs.fedoraproject.org/en-US/packaging-guidelines/Python/>`_
* `Debian and Ubuntu <https://www.debian.org/doc/packaging-manuals/python-policy/>`_
* `Arch <https://wiki.archlinux.org/index.php/Python_Package_Guidelines>`_

Useful Tools
------------

- `fpm <https://github.com/jordansissel/fpm>`_
- `alien <https://joeyh.name/code/alien/>`_
- `dh-virtualenv <https://dh-virtualenv.readthedocs.io/>`_ (for APT/DEB omnibus packaging)
