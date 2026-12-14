.. meta::
   :description: Call C, C++ and Rust code from Python: ctypes and CFFI for existing libraries, pybind11, nanobind and Cython for C++ extensions, and PyO3 for Rust.


################################
Interfacing with C/C++ Libraries
################################

.. image:: /_static/photos/34725951345_c8f5959a2e_k_d.jpg

Real Python's `overview of Python bindings <https://realpython.com/python-bindings-overview/>`_
compares ctypes, CFFI, PyBind11 and Cython with worked examples.

This page makes a recommendation first, then covers the alternatives:

- **To call a function in an existing C library, use** :ref:`ctypes
  <clibs-ctypes-ref>` from the standard library, or :ref:`CFFI
  <clibs-cffi-ref>` for anything larger.
- **To write a C++ extension or wrap a C++ library, use**
  :ref:`pybind11 or nanobind <clibs-pybind11-ref>`.
- **To write a new native extension from scratch, consider Rust with**
  :ref:`PyO3 <clibs-pyo3-ref>`, or :ref:`Cython <speed-cython-ref>` if you'd
  rather stay close to Python.

.. _clibs-cffi-ref:


****************************
C Foreign Function Interface
****************************

`CFFI <https://cffi.readthedocs.io/en/latest/>`_ provides a simple to use
mechanism for interfacing with C from both CPython and PyPy. It supports two
modes: an inline `ABI <https://stackoverflow.com/questions/2171177/what-is-an-application-binary-interface-abi>`_ compatibility mode (example provided below), which allows
you to dynamically load and run functions from executable modules (essentially
exposing the same functionality as `LoadLibrary <https://learn.microsoft.com/en-us/windows/win32/api/libloaderapi/nf-libloaderapi-loadlibrarya>`_ or `dlopen <https://www.tldp.org/HOWTO/C++-dlopen/index.html>`_), and an API mode,
which allows you to build C extension modules.

ABI Interaction
~~~~~~~~~~~~~~~

.. code-block:: python
    :linenos:

    from cffi import FFI

    ffi = FFI()
    ffi.cdef("size_t strlen(const char*);")
    clib = ffi.dlopen(None)
    length = clib.strlen(b"String to be evaluated.")
    print(length)  # prints: 23


.. _clibs-ctypes-ref:

******
ctypes
******

`ctypes <https://docs.python.org/3/library/ctypes.html>`_ is the de facto standard
library for interfacing with C/C++ from CPython, and it provides not only
full access to the native C interface of most major operating systems (e.g.,
kernel32 on Windows, or libc on \*nix), but also provides support for loading
and interfacing with dynamic libraries, such as DLLs or shared objects, at
runtime. It brings along with it a whole host of types for interacting
with system APIs, and allows you to rather easily define your own complex
types, such as structs and unions, and allows you to modify things such as
padding and alignment, if needed. It can be a bit crufty to use, but in
conjunction with the `struct <https://docs.python.org/3/library/struct.html>`_
module, you are essentially provided full control over how your data types get
translated into something usable by a pure C/C++ method.

Struct Equivalents
~~~~~~~~~~~~~~~~~~

:file:`MyStruct.h`

.. code-block:: c
    :linenos:

    struct my_struct {
        int a;
        int b;
    };

:file:`MyStruct.py`

.. code-block:: python
    :linenos:

    import ctypes


    class MyStruct(ctypes.Structure):
        _fields_ = [("a", ctypes.c_int),
                    ("b", ctypes.c_int)]


****
SWIG
****

`SWIG <https://www.swig.org>`_, though not strictly Python focused (it supports a
large number of scripting languages), is a tool for generating bindings for
interpreted languages from C/C++ header files. It is extremely simple to use:
the consumer simply needs to define an interface file (detailed in the
tutorial and documentations), include the requisite C/C++ headers, and run
the build tool against them. While it does have some limits (it currently
seems to have issues with a small subset of newer C++ features, and getting
template-heavy code to work can be a bit verbose), it provides a great deal
of power and exposes lots of features to Python with little effort.
Additionally, you can easily extend the bindings SWIG creates (in the
interface file) to overload operators and built-in methods, effectively re-
cast C++ exceptions to be catchable by Python, etc.

Example: Overloading __repr__
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

:file:`MyClass.h`

.. code-block:: c++
    :linenos:

    #include <string>
    class MyClass {
    private:
        std::string name;
    public:
        std::string getName();
    };


:file:`myclass.i`

.. code-block:: idl
    :linenos:

    %include "string.i"

    %module myclass
    %{
    #include <string>
    #include "MyClass.h"
    %}

    %extend MyClass {
        std::string __repr__()
        {
            return $self->getName();
        }
    }

    %include "MyClass.h"


SWIG is most useful when you want bindings for several languages from one
set of headers. For Python alone, pybind11 or nanobind are easier to work
with today.


.. _clibs-pybind11-ref:

*********************
pybind11 and nanobind
*********************

`pybind11 <https://pybind11.readthedocs.io/>`_ exposes C++ functions and
classes to Python with a few lines of C++ and no separate interface file. It
understands STL containers, smart pointers, exceptions, and NumPy arrays, and
is the most widely used way to write C++ extensions today. SciPy and many
machine learning libraries use it.

.. code-block:: c++

    #include <pybind11/pybind11.h>

    int add(int i, int j) {
        return i + j;
    }

    PYBIND11_MODULE(example, m) {
        m.def("add", &add, "Add two numbers");
    }

`nanobind <https://nanobind.readthedocs.io/>`_, by the same author, has a
nearly identical API and produces smaller, faster-loading extensions. Use it
for new projects that need C++17 or later. Build either one with
`scikit-build-core <https://scikit-build-core.readthedocs.io/>`_, a build
backend that drives CMake from :file:`pyproject.toml`.

Older guides recommend Boost.Python, which pybind11 was designed to replace
without the dependency on Boost.


.. _clibs-pyo3-ref:

**************
Rust with PyO3
**************

`PyO3 <https://pyo3.rs/>`_ writes Python extensions in Rust, and `maturin
<https://www.maturin.rs/>`_ builds and publishes them as ordinary wheels.
Rust gives you the speed of C with memory safety, and a modern package
ecosystem to draw on. Much of the fastest Python tooling is built this way,
including Ruff, uv, Polars, and pydantic-core.

.. code-block:: rust

    use pyo3::prelude::*;

    #[pyfunction]
    fn add(a: i64, b: i64) -> i64 {
        a + b
    }

    #[pymodule]
    fn example(m: &Bound<'_, PyModule>) -> PyResult<()> {
        m.add_function(wrap_pyfunction!(add, m)?)?;
        Ok(())
    }

``maturin new`` sets up a project, and ``maturin develop`` builds the
extension into your virtual environment so you can import it right away.
