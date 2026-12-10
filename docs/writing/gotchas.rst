.. meta::
   :description: Common Python gotchas that surprise newcomers, like mutable default arguments, late binding closures, and stray .pyc files.



##############
Common Gotchas
##############

.. image:: /_static/photos/34435688380_b5a740762b_k_d.jpg

For the most part, Python aims to be a clean and consistent language that
avoids surprises. However, there are a few cases that can be confusing for
newcomers.

Some of these cases are intentional but can be potentially surprising. Some
could arguably be considered language warts. In general, what follows
is a collection of potentially tricky behavior that might seem strange at first
glance, but are generally sensible, once you're aware of the underlying cause for
the surprise.


.. _default_args:


*************************
Mutable Default Arguments
*************************

Seemingly the *most* common surprise new Python programmers encounter is
Python's treatment of mutable default arguments in function definitions.

What You Wrote
~~~~~~~~~~~~~~

.. code-block:: python

    def append_to(element, to=[]):
        to.append(element)
        return to

What You Might Have Expected to Happen
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

    my_list = append_to(12)
    print(my_list)

    my_other_list = append_to(42)
    print(my_other_list)

A new list is created each time the function is called if a second argument
isn't provided, so that the output is::

    [12]
    [42]

What Actually Happens
~~~~~~~~~~~~~~~~~~~~~

.. testoutput::

    [12]
    [12, 42]

A new list is created *once* when the function is defined, and the same list is
used in each successive call.

Python's default arguments are evaluated *once* when the function is defined,
not each time the function is called (like it is in say, Ruby). This means that
if you use a mutable default argument and mutate it, you *will* and have
mutated that object for all future calls to the function as well.

What You Should Do Instead
~~~~~~~~~~~~~~~~~~~~~~~~~~

Create a new object each time the function is called, by using a default arg to
signal that no argument was provided (:py:data:`None` is often a good choice).

.. code-block:: python

    def append_to(element, to=None):
        if to is None:
            to = []
        to.append(element)
        return to

Do not forget, you are passing a *list* object as the second argument.

When the Gotcha Isn't a Gotcha
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Sometimes you can specifically "exploit" (read: use as intended) this behavior
to maintain state between calls of a function. This is often done when writing
a caching function.


****************************
Late Binding Closures
****************************

Another common source of confusion is the way Python binds its variables in
closures (or in the surrounding global scope).


What You Wrote
~~~~~~~~~~~~~~

.. testcode::

    def create_multipliers():
        return [lambda x : i * x for i in range(5)]

What You Might Have Expected to Happen
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. testcode::

    for multiplier in create_multipliers():
        print(multiplier(2))

A list containing five functions that each have their own closed-over ``i``
variable that multiplies their argument, producing::

    0
    2
    4
    6
    8

What Actually Happens
~~~~~~~~~~~~~~~~~~~~~

.. testoutput::

    8
    8
    8
    8
    8

Five functions are created; instead all of them just multiply ``x`` by 4.

Python's closures are *late binding*.
This means that the values of variables used in closures are looked
up at the time the inner function is called. Real Python's
`guide to closures <https://realpython.com/python-closure/>`_ covers how
closures capture variables in more depth.

Here, whenever *any* of the returned functions are called, the value of ``i``
is looked up in the surrounding scope at call time. By then, the loop has
completed and ``i`` is left with its final value of 4.

What's particularly nasty about this gotcha is the seemingly prevalent
misinformation that this has something to do with :ref:`lambdas <python:lambda>`
in Python. Functions created with a ``lambda`` expression are in no way special,
and in fact the same exact behavior is exhibited by just using an ordinary
``def``:

.. code-block:: python

    def create_multipliers():
        multipliers = []

        for i in range(5):
            def multiplier(x):
                return i * x
            multipliers.append(multiplier)

        return multipliers

What You Should Do Instead
~~~~~~~~~~~~~~~~~~~~~~~~~~

The most general solution is arguably a bit of a hack. Due to Python's
aforementioned behavior concerning evaluating default arguments to functions
(see :ref:`default_args`), you can create a closure that binds immediately to
its arguments by using a default arg like so:

.. code-block:: python

    def create_multipliers():
        return [lambda x, i=i : i * x for i in range(5)]

Alternatively, you can use the functools.partial function:

.. code-block:: python

    from functools import partial
    from operator import mul

    def create_multipliers():
        return [partial(mul, i) for i in range(5)]

When the Gotcha Isn't a Gotcha
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Sometimes you want your closures to behave this way. Late binding is good in
lots of situations. Looping to create unique functions is unfortunately a case
where they can cause hiccups.


*********************************
Bytecode (.pyc) Files Everywhere!
*********************************

When Python imports a module, it caches a compiled bytecode version of it in
a ``__pycache__`` directory next to the source file, for example
``__pycache__/module.cpython-315.pyc``. The next import can skip compiling
and load the cached file instead.

These files are harmless and Python keeps them up to date by itself, but they
should never be checked into your source code repository.

.. _version_control_ignores:

Version Control Ignores
~~~~~~~~~~~~~~~~~~~~~~~

Tell your version control system to ignore them. With Git_, add these lines
to a ``.gitignore`` file at the root of your repository:

::

    __pycache__/
    *.py[cod]
    .venv/

The last line keeps your :ref:`virtual environment <virtualenvironments-ref>`
out of the repository too. ``uv init`` writes a ``.gitignore`` like this for
you, and GitHub's `Python .gitignore template
<https://github.com/github/gitignore/blob/main/Python.gitignore>`_ is a good
starting point for anything more.

.. _Git: https://git-scm.com/

Removing Bytecode (.pyc) Files
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

If you want to clean them up, for example before packaging a release by
hand, run this from the root of your project::

    $ find . -type d -name "__pycache__" -prune -exec rm -rf {} +

If you'd rather Python never write them at all, set the
``PYTHONDONTWRITEBYTECODE`` environment variable to ``1``. There's rarely a
reason to: they make imports faster and stay out of your way once they're
ignored.
