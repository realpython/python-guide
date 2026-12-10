.. meta::
   :description: Which Python should you use? Pick the newest Python 3 release, and know when an alternative implementation like PyPy or GraalPy makes sense.



############################
Picking a Python Interpreter
############################

.. image:: /_static/photos/34484834733_5b80f65ab1_k_d.jpg

.. _which-python:


***********************
Which Version of Python
***********************

Use the newest Python 3 release for new projects.

Python gets a new feature release every October, and each one is supported
with bug fixes and then security fixes for about five years. Newer versions
are faster, have better error messages, and bring standard library
improvements. The `Python release status page
<https://devguide.python.org/versions/>`_ shows which versions are current
and when each one reaches end of life.

When you depend on a library that hasn't caught up with the latest release
yet, use the newest version it supports. That usually only happens for a few
weeks after a new release.

Python 2 reached end of life on January 1, 2020 [#pep373_eol]_ and gets no
security fixes. If you maintain code that still runs on it, plan the move to
Python 3; the `porting guide <https://docs.python.org/3/howto/pyporting.html>`_
is the place to start.


***************
Implementations
***************

When people speak of *Python* they often mean not just the language but also
the CPython implementation. *Python* is actually a specification for a language
that can be implemented in many different ways.

CPython
-------

`CPython <https://www.python.org/>`_ is the reference implementation of Python,
written in C. It compiles Python code to intermediate bytecode which is then
interpreted by a virtual machine. CPython provides the highest
level of compatibility with Python packages and C extension modules.

If you are writing open source Python code and want to reach the widest possible
audience, targeting CPython is best. To use packages which rely on C extensions
to function, CPython is your only implementation option.

All versions of the Python language are implemented in C because CPython is the
reference implementation.

PyPy
----

`PyPy <https://pypy.org/>`_ is a Python interpreter implemented in a restricted
statically-typed subset of the Python language called RPython. The interpreter
features a just-in-time compiler.

PyPy aims for maximum compatibility with the reference CPython implementation
while improving performance.

If you are looking to increase performance of long-running, pure-Python code,
it's worth giving PyPy a try. On its benchmark suite it's
`several times faster than CPython <https://speed.pypy.org/>`_.

PyPy's Python 3 support usually trails CPython by a few versions, and
packages with C extensions may run slower or not at all. Check the
`compatibility page <https://pypy.org/compat.html>`_ before you switch.

Jython
------

`Jython <https://www.jython.org/>`_ is a Python implementation that compiles
Python code to Java bytecode which is then executed by the JVM (Java Virtual Machine).
Additionally, it is able to import and use any Java class like a Python
module.

If you need to interface with an existing Java codebase or have other reasons to
need to write Python code for the JVM, Jython is the best choice.

Jython still targets Python 2.7 [#jython_ver]_, so for new JVM projects look at
GraalPy below first.

IronPython
----------

`IronPython <https://ironpython.net/>`_  is an implementation of Python for the .NET
framework. It can use both Python and .NET framework libraries, and can also
expose Python code to other languages in the .NET framework.

IronPython 3 targets Python 3.4 [#iron_ver3]_, well behind CPython, so most
modern packages won't run on it. For calling .NET from current Python, look
at Python.NET below instead.

PythonNet
---------

`Python for .NET <https://pythonnet.github.io/>`_ is a package which
provides near seamless integration of a natively installed Python
installation with the .NET Common Language Runtime (CLR).  This is the
inverse approach to that taken by IronPython (see above), to which it
is more complementary than competing with.

Because it runs on a regular CPython, it works with the rest of the Python
ecosystem, and with .NET on Windows, macOS and Linux. Check the project page
for the Python versions it currently supports. [#pythonnet_ver1]_

GraalPy
-------

`GraalPy <https://www.graalvm.org/python/>`_ is a Python 3 implementation on
Oracle's GraalVM. Like Jython, it can call Java classes directly, but it
tracks modern Python 3 and can run many packages with C extensions. If you
need Python inside a Java application, start here.

MicroPython
-----------

`MicroPython <https://micropython.org/>`_ is a lean Python 3 implementation
for microcontrollers and other small devices. It implements most of the
language and a small subset of the standard library, so it's its own world
rather than a drop-in replacement, but it's the standard choice for running
Python on hardware like the Raspberry Pi Pico.

.. [#jython_ver] https://github.com/jython/jython/blob/master/NEWS

.. [#iron_ver3] https://github.com/IronLanguages/ironpython3

.. [#pythonnet_ver1] https://pythonnet.github.io/

.. [#pep373_eol] https://peps.python.org/pep-0373/
