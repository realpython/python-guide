.. meta::
   :description: Make Python code faster: profile first, then use NumPy, Numba, Cython, mypyc or Rust, PyPy or the JIT, and concurrency with asyncio, threads and processes.


#####
Speed
#####

.. image:: /_static/photos/33175625804_e225b90f3e_k_d.jpg

CPython, the most commonly used implementation of Python, is slower than
compiled languages for CPU bound tasks. It's also much faster than it used to
be: Python 3.11 was about 25% faster than 3.10, and every release since has
added more. Upgrading your Python version is the cheapest speedup there is.

This page makes a recommendation first, then covers the tools:

- **Measure before you optimize.** Use a :ref:`profiler <speed-profiling-ref>`
  to find the few lines that actually take the time.
- **Fix the algorithm and push loops into libraries** such as NumPy, which run
  them in compiled code.
- **For a hot loop that's left, compile it** with :ref:`Numba
  <speed-numba-ref>` for numerical code, or :ref:`Cython <speed-cython-ref>`
  for everything else.
- **To do several things at once, use** :ref:`asyncio or threads
  <speed-concurrency-ref>` for waiting on the network or disk, and processes
  for using more CPU cores.


.. _speed-profiling-ref:

*********
Profiling
*********

Guessing where a program spends its time is usually wrong. A profiler tells
you:

`py-spy <https://github.com/benfred/py-spy>`_
  A sampling profiler that attaches to a running program without changing
  it, and draws flame graphs. Safe to use in production.

`pyinstrument <https://pyinstrument.readthedocs.io/>`_
  A low-overhead sampling profiler with a readable call-tree report, handy
  in scripts, tests, and web requests.

`Scalene <https://github.com/plasma-umass/scalene>`_
  Profiles CPU, GPU, and memory line by line, and separates time spent in
  Python from time spent in native code.

`memray <https://bloomberg.github.io/memray/>`_
  Tracks every memory allocation, for finding leaks and memory hogs.

Python 3.15 brings a sampling profiler of its own. This runs a script and
writes a flame graph, and ``attach`` with a process ID does the same for a
program that's already running:

.. code-block:: console

    $ python -m profiling.sampling run --flamegraph script.py

On older versions, the standard library's ``cProfile`` works without installing
anything, and IPython's ``%timeit`` is the quickest way to compare two small
snippets. Real Python's `guide to profiling
<https://realpython.com/python-profiling/>`_ walks through these tools.


**************
Faster Pythons
**************

CPython's JIT
-------------

Since Python 3.13, CPython has an experimental just-in-time compiler that
turns hot code into machine code while it runs. It's off by default, and its
gains are still modest: with Python 3.15, a benchmark suite runs `7 to 8% faster
on average on Linux and 11 to 12% on Apple silicon
<https://docs.python.org/3/whatsnew/3.15.html>`_, and individual programs vary
widely. Watch the "What's New" document of each Python release for its
status.

PyPy
----

`PyPy <https://pypy.org/>`_ is an alternative implementation of Python with
a mature JIT compiler. Pure-Python code that spends its time in loops often
runs several times faster on PyPy than on CPython, without changing a line.
The trade-offs are that PyPy lags a few versions behind CPython, and that
libraries with C extensions run slower or not at all, so it suits pure-Python
workloads best.


*******************
Compiling Your Code
*******************

.. _speed-numba-ref:

Numba
-----

`Numba <https://numba.pydata.org/>`_ compiles numerical Python functions to
machine code when they're first called. Add a decorator to a function full of
loops over numbers and NumPy arrays, and it often runs as fast as C:

.. code-block:: python

    from numba import njit


    @njit
    def total(values):
        result = 0.0
        for value in values:
            result += value
        return result

Numba only understands a subset of Python, mostly numbers, NumPy arrays and
simple data structures, but within it, it's the easiest speedup available.

.. _speed-cython-ref:

Cython
------

`Cython <https://cython.org/>`_ is a superset of the Python language that
compiles to C extension modules. Plain Python code compiles as-is and gets a
little faster; adding C type declarations to the hot parts makes them much
faster. Cython can also call C and C++ libraries directly.

Here is a function that finds the first ``nb_primes`` prime numbers, in pure
Python, saved as :file:`primes_py.py`:

.. code-block:: python

    def primes(nb_primes):
        p = []
        n = 2
        while len(p) < nb_primes:
            # Is n prime?
            for i in p:
                if n % i == 0:
                    break
            else:
                p.append(n)
            n += 1
        return p

And the same algorithm in Cython, saved as :file:`primes_cy.pyx`, with
``cdef`` declarations that make ``n``, ``i`` and the array ``p`` plain C
integers:

.. code-block:: cython

    def primes(int nb_primes):
        cdef int n, i, len_p
        cdef int[1000] p

        if nb_primes > 1000:
            nb_primes = 1000

        len_p = 0  # The current number of elements in p.
        n = 2
        while len_p < nb_primes:
            # Is n prime?
            for i in p[:len_p]:
                if n % i == 0:
                    break
            else:
                p[len_p] = n
                len_p += 1
            n += 1

        return [prime for prime in p[:len_p]]

Compile it into an extension module next to your code, then import it like
any other module:

.. code-block:: console

    $ pip install cython
    $ cythonize -i primes_cy.pyx

Finding 1,000 primes with ``timeit`` on Python 3.13, the Cython version runs
about 17 times faster than the pure Python one. For a package, let your
:doc:`build backend </shipping/packaging>` compile the :file:`.pyx` files,
for example with `meson-python <https://mesonbuild.com/meson-python/>`_ or
setuptools.

Cython also has a "pure Python" mode, where the type declarations are
ordinary type hints in a :file:`.py` file, so the same code runs uncompiled
too.

mypyc
-----

`mypyc <https://mypyc.readthedocs.io/>`_ compiles ordinary type-annotated
Python modules to C extensions, using the same type hints that :doc:`mypy
</writing/typing>` checks. It's how mypy itself and Black are built. It
works best on code that's already fully typed, and gives speedups of a few
times rather than Cython's or Numba's best cases.

Rust and C++
------------

For the biggest wins, or to reuse existing native code, write the hot part
in another language and call it from Python. `PyO3 <https://pyo3.rs/>`_ with
`maturin <https://www.maturin.rs/>`_ has become the standard way to write
extensions in Rust: Ruff, Polars, and pydantic-core are built this way.
For C++, use `pybind11 <https://pybind11.readthedocs.io/>`_ or `nanobind
<https://nanobind.readthedocs.io/>`_. See :doc:`/scenarios/clibs` for more.

Older guides also mention Pyrex, Cython's predecessor, and Shed Skin. Pyrex
was replaced by Cython over a decade ago. Use Cython instead.


.. _speed-concurrency-ref:

***********
Concurrency
***********


The GIL
-------

`The GIL`_ (Global Interpreter Lock) is a lock in CPython that lets only one
thread run Python code at a time. It keeps the interpreter's internals safe,
but it means that threads don't speed up CPU-bound Python code. They still
help with I/O-bound work, because the GIL is released while a thread waits
for the network or disk, and many C extensions such as NumPy release it
during long computations. Real Python's `explanation of the GIL
<https://realpython.com/python-gil/>`_ covers the details.

Python 3.13 introduced a *free-threaded* build of CPython without the GIL,
and since Python 3.14 it's officially supported, though it's still a
separate, optional build. On it, threads run Python code in parallel on
multiple cores. Single-threaded code runs a little slower, and C extensions
must be updated to support it, so check that your dependencies do before you
switch. The `free-threading guide <https://py-free-threading.github.io/>`_
tracks which packages are ready.

As a rule of thumb, use:

- ``asyncio`` or threads when your program spends its time waiting on the
  network or disk.
- Processes, or threads on the free-threaded build, when it spends its time
  computing.


asyncio
-------

:mod:`asyncio` runs many tasks concurrently in a single thread. While one task
waits for a network response, the others run. It's the most efficient way to
handle thousands of connections at once, and the basis of ASGI web frameworks
and async HTTP clients such as :doc:`HTTPX </scenarios/client>`:

.. code-block:: python

    import asyncio

    import httpx


    async def fetch(client, url):
        response = await client.get(url)
        return response.status_code


    async def main():
        urls = ["https://www.python.org/"] * 10
        async with httpx.AsyncClient(timeout=10) as client:
            results = await asyncio.gather(
                *(fetch(client, url) for url in urls)
            )
        print(results)


    asyncio.run(main())

The catch is that everything in the chain has to be async: a single blocking
call stalls every other task. Real Python's `asyncio walkthrough
<https://realpython.com/async-io-python/>`_ explains the model.


concurrent.futures
------------------

The `concurrent.futures`_ module is a module in the standard library that
provides a "high-level interface for asynchronously executing callables". It
abstracts away a lot of the more complicated details about using multiple
threads or processes for concurrency, and allows the user to focus on
accomplishing the task at hand.

The `concurrent.futures`_ module exposes two main classes, the
``ThreadPoolExecutor`` and the ``ProcessPoolExecutor``. The
ThreadPoolExecutor will create a pool of worker threads that a user can
submit jobs to. These jobs will then be executed in another thread when the
next worker thread becomes available.

The ProcessPoolExecutor works in the same way, except instead of using
multiple threads for its workers, it will use multiple processes. This makes
it possible to side-step the GIL; however, because of the way things are
passed to worker processes, only picklable objects can be executed and
returned. Since Python 3.14, an ``InterpreterPoolExecutor`` runs each worker
in its own subinterpreter, with its own GIL, inside one process.

There are two main ways of executing things in parallel using the
executors. One way is with the ``map(func, iterables)`` method. This works
almost exactly like the builtin ``map()`` function, except it will execute
everything in parallel.

.. code-block:: python

    from concurrent.futures import ThreadPoolExecutor

    import requests


    def get_webpage(url):
        return requests.get(url, timeout=10)


    urls = ["https://www.python.org/"] * 10

    with ThreadPoolExecutor(max_workers=5) as pool:
        for page in pool.map(get_webpage, urls):
            print(page.status_code)

For even more control, the ``submit(func, *args, **kwargs)`` method will
schedule a callable to be executed (as ``func(*args, **kwargs)``) and returns
a `Future`_ object that represents the execution of the callable.

The Future object provides various methods that can be used to check on the
progress of the scheduled callable. These include:

cancel()
    Attempt to cancel the call.
cancelled()
    Return True if the call was successfully cancelled.
running()
    Return True if the call is currently being executed and cannot be
    cancelled.
done()
    Return True if the call was successfully cancelled or finished running.
result()
    Return the value returned by the call. Note that this call will block
    until the scheduled callable returns by default.
exception()
    Return the exception raised by the call. If no exception was raised then
    this returns None. Note that this will block just like ``result()``.
add_done_callback(fn)
    Attach a callback function that will be executed (as ``fn(future)``)
    when the scheduled callable returns.


.. code-block:: python

    from concurrent.futures import ProcessPoolExecutor, as_completed


    def is_prime(n):
        if n % 2 == 0:
            return n, False

        sqrt_n = int(n**0.5)
        for i in range(3, sqrt_n + 1, 2):
            if n % i == 0:
                return n, False
        return n, True


    PRIMES = [
        112272535095293,
        112582705942171,
        115280095190773,
        115797848077099,
        1099726899285419,
    ]

    if __name__ == "__main__":
        with ProcessPoolExecutor(max_workers=4) as pool:
            # Schedule each check and keep the returned Futures
            futures = [pool.submit(is_prime, p) for p in PRIMES]

            # As the jobs are completed, print out the results
            for future in as_completed(futures):
                number, prime = future.result()
                print(f"{number} is {'' if prime else 'not '}prime")

The ``if __name__ == "__main__":`` guard matters here: worker processes
import your module, and without the guard each of them would start its own
pool.

The `concurrent.futures`_ module contains two helper functions for working
with Futures. The ``as_completed(futures)`` function returns an iterator over
the list of futures, yielding the futures as they complete.

The ``wait(futures)`` function will simply block until all futures in the
list of futures provided have completed.

For more information, on using the `concurrent.futures`_ module, consult the
official documentation.

threading
---------

The standard library comes with a `threading`_ module that allows a user to
work with multiple threads manually.

Running a function in another thread is as simple as passing a callable and
its arguments to ``Thread``'s constructor and then calling ``start()``:

.. code-block:: python

    from threading import Thread

    import requests


    def get_webpage(url):
        return requests.get(url, timeout=10)


    some_thread = Thread(
        target=get_webpage, args=("https://www.python.org/",)
    )
    some_thread.start()

To wait until the thread has terminated, call ``join()``. It takes an
optional ``timeout``, after which it is a good idea to check whether the
thread is still alive:

.. code-block:: python

    some_thread.join(timeout=30)

    if some_thread.is_alive():
        print("join() must have timed out.")
    else:
        print("Our thread has terminated.")

Because multiple threads have access to the same section of memory, sometimes
there might be situations where two or more threads are trying to write to the
same resource at the same time or where the output is dependent on the sequence
or timing of certain events. This is called a `data race`_ or race condition.
When this happens, the output will be garbled or you may encounter problems
which are difficult to debug. A good example is this `Stack Overflow post`_.

The way this can be avoided is by using a `Lock`_ that each thread needs to
acquire before writing to a shared resource. Locks can be acquired and
released through either the context manager protocol (``with`` statement),
or by using ``acquire()`` and ``release()`` directly. Here is a (rather
contrived) example:

.. code-block:: python

    from threading import Lock, Thread

    file_lock = Lock()


    def log(changes):
        with file_lock:
            with open("website_changes.log", "a") as f:
                f.write(changes)


    def monitor_website(some_website):
        """
        Monitor a website and then if there are any changes,
        log them to disk.
        """
        while True:
            changes = check_for_changes(some_website)
            if changes:
                log(changes)


    websites = ["https://www.python.org/", ...]
    for website in websites:
        t = Thread(target=monitor_website, args=(website,))
        t.start()

Here, we have a bunch of threads checking for changes on a list of sites and
whenever there are any changes, they attempt to write those changes to a file
by calling ``log(changes)``. When ``log()`` is called, it will wait to
acquire the lock with ``with file_lock:``. This ensures that at any one time,
only one thread is writing to the file.

multiprocessing
---------------

The :mod:`multiprocessing` module is the lower-level tool underneath
``ProcessPoolExecutor``. It offers process pools, queues and pipes for
passing data between processes, and shared memory. Reach for it when you
need that control; otherwise the executor's simpler interface is enough.

Processes are slower to start than threads and don't share memory, so the
data you send to and from them is pickled and copied. Give each process a
large chunk of work rather than many tiny tasks.


.. _`The GIL`: https://docs.python.org/3/glossary.html#term-global-interpreter-lock
.. _`concurrent.futures`: https://docs.python.org/3/library/concurrent.futures.html
.. _`Future`: https://docs.python.org/3/library/concurrent.futures.html#concurrent.futures.Future
.. _`threading`: https://docs.python.org/3/library/threading.html
.. _`Stack Overflow post`: https://stackoverflow.com/questions/26688424/python-threads-are-printing-at-the-same-time-messing-up-the-text-output
.. _`data race`: https://en.wikipedia.org/wiki/Race_condition
.. _`Lock`: https://docs.python.org/3/library/threading.html#lock-objects
