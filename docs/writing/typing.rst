.. meta::
   :description: Add type hints to your Python code and check them with mypy or Pyright: syntax, gradual adoption, configuration, and when typing pays off.


###########
Type Hints
###########

.. image:: /_static/photos/34435688560_4cc2a7bcbb_k_d.jpg

Python is dynamically typed, and it's staying that way. But since Python 3.5,
you can *annotate* your code with the types you expect, and let a separate
tool, a **type checker**, read those annotations and point out mistakes
before your code runs.

.. code-block:: python

    def greet(name: str, excited: bool = False) -> str:
        greeting = f"Hello, {name}"
        return greeting + "!" if excited else greeting

    greet(42)  # error: Argument 1 to "greet" has incompatible type "int"

Python itself ignores the annotations at runtime: ``greet(42)`` still runs.
The value comes from the checker, your editor, and the people reading the
code.


********************
Why Bother?
********************

- **Bugs found before they ship.** A checker catches ``None`` where a value
  was expected, misspelled attributes, wrong argument types, and forgotten
  ``return`` statements, across your whole codebase, in seconds.
- **Better editors.** Completion, go-to-definition and safe renames all get
  far more precise when the editor knows the types.
- **Documentation that can't go stale.** A signature like
  ``def load(path: Path) -> list[User]`` tells the reader more than a
  docstring, and the checker makes sure it stays true.
- **Confident refactoring.** Change a function's signature and the checker
  lists every caller you need to update.

The cost is some extra syntax, and occasionally a fight with the checker over
code that's correct but hard to express. For scripts and quick experiments,
skip it. For libraries, and for applications that more than one person
maintains, type hints pay for themselves.


**********
The Basics
**********

Annotate function parameters and return values. Local variables rarely need
annotations; the checker infers them.

.. code-block:: python

    from collections.abc import Iterable
    from pathlib import Path

    def read_lines(path: Path) -> list[str]:
        return path.read_text().splitlines()

    def total(prices: Iterable[float]) -> float:
        return sum(prices)

    def find_user(user_id: int) -> User | None:
        ...

Use the modern syntax:

- Built-in collections are generic: ``list[str]``, ``dict[str, int]``,
  ``tuple[int, ...]``. You don't need ``typing.List`` or ``typing.Dict``.
- Write ``X | None`` instead of ``Optional[X]``, and ``int | str`` instead
  of ``Union[int, str]``.
- Accept the most general type you can (``Iterable``, ``Mapping`` from
  :mod:`collections.abc`) and return the most specific one (``list``,
  ``dict``).

For structured data, let the types do double duty:

.. code-block:: python

    from dataclasses import dataclass

    @dataclass
    class User:
        id: int
        name: str
        email: str | None = None

:mod:`dataclasses` turns those annotations into an ``__init__``,
``__repr__`` and comparison methods. :class:`typing.TypedDict` describes the
shape of a plain dictionary, such as decoded JSON, and :class:`typing.Protocol`
describes "anything with these methods" without inheritance, which is how
duck typing looks to a type checker.


*******************
Running a Checker
*******************

The two established checkers are:

`mypy <https://mypy-lang.org/>`_
  The original Python type checker, developed alongside the typing PEPs.
  The default choice for a command line and CI check.

`Pyright <https://microsoft.github.io/pyright/>`_
  Microsoft's fast checker, which also powers type checking in VS Code's
  Pylance extension. It tends to be stricter and quicker than mypy.

Newer, much faster checkers written in Rust, Astral's `ty
<https://docs.astral.sh/ty/>`_ and Meta's `Pyrefly <https://pyrefly.org/>`_,
have both reached 1.0 and are worth a look, especially for large codebases.

Pick one for the project and run it the same way everywhere: in your editor,
before you commit, and in :doc:`CI </scenarios/ci>`. With uv:

.. code-block:: console

    $ uv add --dev mypy
    $ uv run mypy src

Configure it in ``pyproject.toml``:

.. code-block:: toml

    [tool.mypy]
    strict = true

Third-party libraries either ship their own type information or have stub
packages on PyPI, usually named ``types-<package>`` (for example,
``types-requests``). Most popular libraries now ship types themselves.


*********************
Adopting It Gradually
*********************

Typing is *gradual*: unannotated code is treated as "anything goes", so you
can add hints one module at a time.

1. Start the checker with its default settings on the whole project and fix
   or silence what it finds.
2. Annotate new code as you write it, starting with public functions and
   the code that breaks most often.
3. Turn on stricter options module by module, and eventually ``strict`` for
   the whole project.

When the checker can't follow something that's correct, prefer fixing the
types over silencing them. If you must, use ``typing.cast`` or a
``# type: ignore[error-code]`` comment with the specific error code, so the
exception stays visible and narrow.


*********************
Types at Runtime
*********************

Annotations aren't checked when your code runs. When you need validation at
runtime, for example on data coming from users or an API, use a library that
reads the same annotations and enforces them, such as `Pydantic
<https://docs.pydantic.dev/>`_ or `msgspec <https://jcristharif.com/msgspec/>`_.
Web frameworks like FastAPI build on this to validate requests from your type
hints.

For a thorough tour of type hints, from the basics to generics and
protocols, see Real Python's guide to
`Python type checking <https://realpython.com/python-type-checking/>`_.

Further Reading
---------------

- :mod:`typing`, the standard library reference
- `Typing documentation and specification <https://typing.python.org/>`_
- `mypy cheat sheet <https://mypy.readthedocs.io/en/stable/cheat_sheet_py3.html>`_
