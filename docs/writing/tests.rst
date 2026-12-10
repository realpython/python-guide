.. meta::
   :description: Test your Python code with pytest, unittest, doctest, Hypothesis and unittest.mock, plus the basics of writing good tests.



#################
Testing Your Code
#################

.. image:: /_static/photos/34435687940_8f73fc1fa6_k_d.jpg

Testing your code is very important.

Getting used to writing testing code and running this code in parallel is now
considered a good habit. Used wisely, this method helps to define your
code's intent more precisely and have a more decoupled architecture.

Some general rules of testing:

- A testing unit should focus on one tiny bit of functionality and prove it
  correct.

- Each test unit must be fully independent. Each test must be able to run
  alone, and also within the test suite, regardless of the order that they are
  called. The implication of this rule is that each test must be loaded with
  a fresh dataset and may have to do some cleanup afterwards. This is
  usually handled by :meth:`setUp()` and :meth:`tearDown()` methods.

- Try hard to make tests that run fast. If one single test needs more than a
  few milliseconds to run, development will be slowed down or the tests will
  not be run as often as is desirable. In some cases, tests can't be fast
  because they need a complex data structure to work on, and this data structure
  must be loaded every time the test runs. Keep these heavier tests in a
  separate test suite that is run by some scheduled task, and run all other
  tests as often as needed.

- Learn your tools and learn how to run a single test or a test case. Then,
  when developing a function inside a module, run this function's tests
  frequently, ideally automatically when you save the code.

- Always run the full test suite before a coding session, and run it again
  after. This will give you more confidence that you did not break anything
  in the rest of the code.

- It is a good idea to implement a hook that runs all tests before pushing
  code to a shared repository.

- If you are in the middle of a development session and have to interrupt
  your work, it is a good idea to write a broken unit test about what you
  want to develop next. When coming back to work, you will have a pointer
  to where you were and get back on track faster.

- The first step when you are debugging your code is to write a new test
  pinpointing the bug. While it is not always possible to do, those bug
  catching tests are among the most valuable pieces of code in your project.

- Use long and descriptive names for testing functions. The style guide here
  is slightly different than that of running code, where short names are
  often preferred. The reason is testing functions are never called explicitly.
  ``square()`` or even ``sqr()`` is ok in running code, but in testing code you
  would have names such as ``test_square_of_number_2()``,
  ``test_square_negative_number()``. These function names are displayed when
  a test fails, and should be as descriptive as possible.

- When something goes wrong or has to be changed, and if your code has a
  good set of tests, you or other maintainers will rely largely on the
  testing suite to fix the problem or modify a given behavior. Therefore
  the testing code will be read as much as or even more than the running
  code. A unit test whose purpose is unclear is not very helpful in this
  case.

- Another use of the testing code is as an introduction to new developers. When
  someone will have to work on the code base, running and reading the related
  testing code is often the best thing that they can do to start. They will
  or should discover the hot spots, where most difficulties arise, and the
  corner cases. If they have to add some functionality, the first step should
  be to add a test to ensure that the new functionality is not already a
  working path that has not been plugged into the interface.



**********
The Basics
**********


pytest
------

`pytest`_ is the de facto standard for testing Python code, and the place to
start. Tests are plain functions that use plain ``assert`` statements, with no
boilerplate classes to inherit from.

Add it as a development dependency of your project:

.. code-block:: console

    $ uv add --dev pytest

(or ``python -m pip install pytest`` in an activated virtual environment).

Creating a test suite is as easy as writing a module with a couple of
functions:

.. code-block:: python

    # content of test_sample.py
    def func(x):
        return x + 1

    def test_answer():
        assert func(3) == 5

and then running ``pytest``:

.. code-block:: console

    $ uv run pytest
    ============================= test session starts ==============================
    collected 1 item

    test_sample.py F                                                         [100%]

    =================================== FAILURES ===================================
    _________________________________ test_answer __________________________________

        def test_answer():
    >       assert func(3) == 5
    E       assert 4 == 5
    E        +  where 4 = func(3)

    test_sample.py:6: AssertionError
    =========================== short test summary info ============================
    FAILED test_sample.py::test_answer - assert 4 == 5
    ============================== 1 failed in 0.01s ===============================

pytest finds every ``test_*.py`` file and every ``test_*`` function on its
own, and when an assertion fails it shows you the values involved. Beyond
that, its `fixtures`_ give tests the setup they need (a temporary directory, a
database connection, a fake client) without copy-paste, and
``@pytest.mark.parametrize`` runs one test against many inputs. A large
plugin ecosystem covers coverage reports, Django, async code and more.

pytest also runs existing ``unittest`` test cases unchanged, so you can
switch an older test suite over without rewriting it.

For a longer walkthrough of fixtures, parametrization and plugins, see Real
Python's guide to `effective testing with pytest
<https://realpython.com/pytest-python-testing/>`_.

.. _pytest: https://docs.pytest.org/
.. _fixtures: https://docs.pytest.org/en/stable/how-to/fixtures.html


unittest
--------

:mod:`unittest` is the batteries-included test module in the Python standard
library. Its API will be familiar to anyone who has used any of the
JUnit/nUnit/CppUnit series of tools.

Creating test cases is accomplished by subclassing :class:`unittest.TestCase`.

.. code-block:: python

    import unittest

    def fun(x):
        return x + 1

    class MyTest(unittest.TestCase):
        def test(self):
            self.assertEqual(fun(3), 4)

Run every test in the current directory and below with
``python -m unittest``.

It's a good choice when you can't add dependencies, for example in a small
script or in code that ships with Python itself. Otherwise, prefer pytest.

    `unittest in the standard library documentation <https://docs.python.org/3/library/unittest.html>`_


Doctest
-------

The :mod:`doctest` module searches for pieces of text that look like interactive
Python sessions in docstrings, and then executes those sessions to verify that
they work exactly as shown.

Doctests have a different use case than proper unit tests: they are usually
less detailed and don't catch special cases or obscure regression bugs. They
are useful as an expressive documentation of the main use cases of a module and
its components. However, doctests should run automatically each time the full
test suite runs.

A simple doctest in a function:

.. code-block:: python

    def square(x):
        """Return the square of x.

        >>> square(2)
        4
        >>> square(-2)
        4
        """

        return x * x

    if __name__ == '__main__':
        import doctest
        doctest.testmod()

When running this module from the command line as in ``python module.py``, the
doctests will run and complain if anything is not behaving as described in the
docstrings. pytest can run them along with the rest of your tests with
``pytest --doctest-modules``.


*****
Tools
*****


Hypothesis
----------

Hypothesis is a library which lets you write tests that are parameterized by
a source of examples.  It then generates simple and comprehensible examples
that make your tests fail, letting you find more bugs with less work.

.. code-block:: console

    $ uv add --dev hypothesis

For example, testing lists of floats will try many examples, but report the
minimal example of each bug (distinguished exception type and location):

.. code-block:: python

    from hypothesis import given
    from hypothesis.strategies import floats, lists

    @given(lists(floats(allow_nan=False, allow_infinity=False), min_size=1))
    def test_mean(xs):
        mean = sum(xs) / len(xs)
        assert min(xs) <= mean <= max(xs)

.. code-block:: none

    Falsifying example: test_mean(
        xs=[1.7976321109618856e+308, 6.102390043022755e+303]
    )

Hypothesis is practical as well as very powerful and will often find bugs
that escaped all other forms of testing.  It integrates well with pytest,
and has a strong focus on usability in both simple and advanced scenarios.

    `hypothesis <https://hypothesis.readthedocs.io/en/latest/>`_


tox and nox
-----------

`tox <https://tox.wiki/>`_ and `nox <https://nox.thea.codes/>`_ automate
running your test suite against several Python versions and dependency sets.
tox is configured in ``tox.toml`` (or a section of ``pyproject.toml``); nox
uses a plain Python file, ``noxfile.py``. Reach for one when you maintain a
library that has to support more than one Python version.

For a single application on a single Python, ``uv run pytest`` is all you
need, and ``uv run --python 3.13 pytest`` quickly checks one other version.


unittest.mock
-------------

:mod:`unittest.mock` is part of the standard library. It lets you replace
parts of your system under test with mock objects and make assertions about
how they have been used.

For example, you can monkey-patch a method:

.. code-block:: python

    from unittest.mock import MagicMock

    thing = ProductionClass()
    thing.method = MagicMock(return_value=3)
    thing.method(3, 4, 5, key='value')

    thing.method.assert_called_with(3, 4, 5, key='value')

To mock classes or objects in a module under test, use the ``patch`` decorator.
In the example below, an external search system is replaced with a mock that
always returns the same result (but only for the duration of the test).

.. code-block:: python

    from unittest import mock

    def mock_search(self):
        class MockSearchQuerySet(SearchQuerySet):
            def __iter__(self):
                return iter(["foo", "bar", "baz"])
        return MockSearchQuerySet()

    # SearchForm here refers to the imported class reference in myapp,
    # not where the SearchForm class itself is imported from
    @mock.patch('myapp.SearchForm.search', mock_search)
    def test_new_watchlist_activities():
        # get_search_results runs a search and iterates over the result
        assert len(myapp.get_search_results(q="fish")) == 3

With pytest, the built-in ``monkeypatch`` fixture is often simpler for
replacing attributes and environment variables, and the
`pytest-mock <https://pytest-mock.readthedocs.io/>`_ plugin wraps
``unittest.mock`` in a fixture.

    `unittest.mock <https://docs.python.org/3/library/unittest.mock.html>`_
