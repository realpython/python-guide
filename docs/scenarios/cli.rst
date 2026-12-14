.. meta::
   :description: Build command-line applications in Python with argparse, Typer, and Click, add rich output with Rich, and install them with uv tool or pipx.


#########################
Command-line Applications
#########################

.. image:: /_static/photos/34435690330_11930b5987_k_d.jpg

Command-line applications, also referred to as `Console Applications
<https://en.wikipedia.org/wiki/Console_application>`_, are computer programs
designed to be used from a text interface, such as a `shell
<https://en.wikipedia.org/wiki/Shell_(computing)>`_. Command-line applications
usually accept various inputs as arguments, often referred to as parameters or
sub-commands, as well as options, often referred to as flags or switches.

Some popular command-line applications include:

* `grep <https://en.wikipedia.org/wiki/Grep>`_ - A plain-text data search utility
* `curl <https://curl.se/>`_ - A tool for data transfer with URL syntax
* `httpie <https://github.com/httpie/cli>`_ - A command-line HTTP
  client, a user-friendly cURL replacement
* `Git <https://git-scm.com/>`_ - A distributed version control system
* `Mercurial <https://www.mercurial-scm.org/>`_ - A distributed version control
  system primarily written in Python


This page makes a recommendation first, then covers the alternatives:

- **For a script with a few options, use** :ref:`argparse <cli-argparse-ref>`
  from the standard library.
- **For a larger tool with subcommands, use** :ref:`Typer <cli-typer-ref>` or
  :ref:`Click <cli-click-ref>`.
- **For colors, tables and progress bars in the output, add**
  :ref:`Rich <cli-rich-ref>`.


.. _cli-argparse-ref:

********
argparse
********

`argparse <https://docs.python.org/3/library/argparse.html>`_ ships with
Python, so a script that uses it has no dependencies. It handles positional
arguments, options, help messages, and subcommands:

.. code-block:: python

    import argparse

    parser = argparse.ArgumentParser(description="Greet someone.")
    parser.add_argument("name")
    parser.add_argument("--count", type=int, default=1)
    args = parser.parse_args()

    for _ in range(args.count):
        print(f"Hello, {args.name}!")

Real Python's `guide to argparse
<https://realpython.com/command-line-interfaces-python-argparse/>`_ covers it
in depth. The older ``optparse`` and ``getopt`` modules are superseded by it.

argparse is the recommended choice for scripts and small tools.


.. _cli-typer-ref:

*****
Typer
*****

`Typer <https://typer.tiangolo.com/>`_ builds a command-line interface from
the type hints of your functions, the same way FastAPI does for web APIs.
It's built on Click, and adds shell completion and nicely formatted help
through Rich:

.. code-block:: python

    import typer

    app = typer.Typer()


    @app.command()
    def hello(name: str, count: int = 1):
        for _ in range(count):
            print(f"Hello, {name}!")


    if __name__ == "__main__":
        app()

Typer is the recommended choice for new tools with subcommands, if you like
type hints.


.. _cli-click-ref:

*****
Click
*****

`Click <https://click.palletsprojects.com>`_ is a Python package for creating
command-line interfaces in a composable way with as little code as possible.
This "Command-Line Interface Creation Kit" is highly configurable but comes
with good defaults out of the box. It's the most widely used CLI library on
PyPI, and the foundation under Typer and many well-known tools. Real Python
has a `tutorial on building command-line interfaces with Click
<https://realpython.com/python-click/>`_.

Choose Click over Typer when you prefer explicit decorators to type hints, or
need its lower-level control.


.. _cli-rich-ref:

***********
Rich Output
***********

`Rich <https://rich.readthedocs.io/>`_ adds color, tables, progress bars,
syntax highlighting, and pretty tracebacks to terminal output, and works with
any of the libraries above. To go further and build a full-screen
interactive app in the terminal, see :ref:`Textual <gui-textual-ref>`.


***************
Other Libraries
***************

`Cyclopts <https://cyclopts.readthedocs.io/>`_
  Another type-hint-based library in the style of Typer, with fewer
  dependencies and support for more typing features.

`Python Fire <https://github.com/google/python-fire/>`_
  Generates a command-line interface from any Python object automatically,
  which is handy for exposing existing code or for debugging, though you
  have less control over the result.

`Cliff <https://docs.openstack.org/cliff/latest/>`_
  A framework from OpenStack for multi-level commands such as ``git``, where
  subcommands are discovered through entry points.

`Cement <https://builtoncement.com/>`_
  A full application framework for larger command-line applications, with
  configuration, logging, plugins, and templating.

Older guides also recommend docopt, which builds a parser from a usage
message. It hasn't been released since 2014. Use argparse or Typer instead.


***************************
Installing Your Application
***************************

To give your tool a command name, declare an entry point in
:file:`pyproject.toml`:

.. code-block:: toml

    [project.scripts]
    greet = "greet.cli:app"

Once the package is :doc:`published </shipping/packaging>`, users can
install it into its own isolated environment and put the command on their
``PATH`` with one step:

.. code-block:: console

    $ uv tool install greet

`pipx <https://pipx.pypa.io/>`_ does the same for people who don't use uv.
