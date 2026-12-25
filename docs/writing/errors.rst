.. meta::
   :description: Handle errors well in Python: catch specific exceptions, raise useful ones, chain them, clean up resources, and decide where to handle failures.


#####################
Errors and Exceptions
#####################

.. image:: /_static/photos/33573769116_49c1ef51e7_k_d.jpg

..

    Errors should never pass silently.
    Unless explicitly silenced.

    -- :pep:`20`, The Zen of Python

Things go wrong: files are missing, networks drop, and people type letters
into number fields. Python reports these problems with exceptions. DON'T
PANIC. In short:

- **Catch the most specific exception you can**, around as little code as
  possible.
- **Only catch an exception if you can do something about it.** Otherwise, let
  it travel up.
- **Raise exceptions to signal failure** instead of returning ``None`` or an
  error code.
- **Clean up with** ``with``, not by hand.

If you're new to the syntax, start with Real Python's `introduction to
exceptions <https://realpython.com/python-exceptions/>`_.


*******************
Catching Exceptions
*******************

Be Specific
-----------

**Bad**

.. code-block:: python

    try:
        config = load_config(path)
        start_server(config)
    except:
        print("Could not load the configuration")

A bare ``except:`` catches everything, including a typo in your own code and
the ``KeyboardInterrupt`` from pressing :kbd:`Ctrl+C`. It also hides which of
the two calls failed.

**Good**

.. code-block:: python

    try:
        config = load_config(path)
    except FileNotFoundError:
        config = DEFAULT_CONFIG

    start_server(config)

Now only the expected problem is handled, and any other error shows up with
its traceback. Keep the ``try`` block short so that it's clear which line you
expect to fail.

To handle several exceptions the same way, list them in a tuple:

.. code-block:: python

    try:
        port = int(settings["port"])
    except (KeyError, ValueError):
        port = 8000

Don't Swallow Errors
--------------------

``except Exception: pass`` is one of the most expensive lines you can write.
The program carries on with bad data, and the real cause is gone by the time
someone notices. If ignoring an error really is right, say so with
:func:`contextlib.suppress`:

.. code-block:: python

    from contextlib import suppress
    from pathlib import Path

    with suppress(FileNotFoundError):
        Path("cache.tmp").unlink()

else and finally
----------------

``else`` runs only if nothing was raised, and ``finally`` runs no matter what:

.. code-block:: python

    try:
        value = int(text)
    except ValueError:
        print("Please enter a whole number")
    else:
        print(f"Twice that is {value * 2}")
    finally:
        print("Done")

Don't ``return`` from a ``finally`` block. It silently discards any exception
on its way out, and Python 3.14 and later warn about it.


******************
Raising Exceptions
******************

When a function can't do its job, raise an exception. A caller can forget to
check for ``None``, but can't miss an exception.

.. code-block:: python

    def withdraw(balance, amount):
        if amount <= 0:
            raise ValueError(f"Amount must be positive, got {amount}")
        if amount > balance:
            raise ValueError(f"Can't withdraw {amount} from {balance}")
        return balance - amount

Include the offending value in the message. The person reading the log at
night will thank you, and it's probably you.

Use a built-in exception when one fits:

``ValueError``
  The type is right, but the value isn't.

``TypeError``
  The argument has the wrong type.

``KeyError`` and ``IndexError``
  A lookup found nothing.

``RuntimeError``
  Something went wrong that fits none of the others.

Don't use ``assert`` to check input. Python removes assertions when it runs
with the ``-O`` option. They're for tests, and for conditions that can only be
false if your own code has a bug.

Your Own Exceptions
-------------------

If callers need to tell your errors apart, define your own. A library should
have one base class, so that users can catch everything it raises:

.. code-block:: python

    class PaymentError(Exception):
        """Base class for errors in this package."""

    class CardDeclined(PaymentError):
        """The bank refused the card."""

    class GatewayUnavailable(PaymentError):
        """The payment provider could not be reached."""

That's usually all they need: a name and a docstring.

Keep the Original Cause
-----------------------

When you turn a low-level error into one of your own, chain them with
``from``:

.. code-block:: python

    try:
        response = gateway.charge(card, amount)
    except ConnectionError as error:
        raise GatewayUnavailable("No answer from the bank") from error

The traceback then shows both, joined by "The above exception was the direct
cause of the following exception". To add a detail to an exception and let it
continue, use ``add_note()``:

.. code-block:: python

    for number, line in enumerate(lines, start=1):
        try:
            process(line)
        except ValueError as error:
            error.add_note(f"While processing line {number}")
            raise

A bare ``raise`` re-raises the current exception with its traceback intact.


*****************************
Ask Forgiveness or Look First
*****************************

Python programmers often try an operation and handle the failure, instead of
checking first. This style is called EAFP, for "easier to ask for forgiveness
than permission":

.. code-block:: python

    from pathlib import Path

    # Look before you leap
    if Path("settings.toml").exists():
        text = Path("settings.toml").read_text(encoding="utf-8")

    # Ask forgiveness
    try:
        text = Path("settings.toml").read_text(encoding="utf-8")
    except FileNotFoundError:
        text = ""

The second version is safer here, because the file could disappear between the
check and the read. Checking first is still fine when it reads better and
nothing can change in between. Real Python `compares the two styles
<https://realpython.com/python-lbyl-vs-eafp/>`_.


***********
Cleaning Up
***********

Files, locks, and connections must be released even when something fails. Use
the ``with`` statement, which does that for you:

.. code-block:: python

    with open("report.txt", "w", encoding="utf-8") as f:
        f.write(build_report())

See :doc:`/writing/structure` for how to write your own context managers.


***********************
Where to Handle Errors
***********************

Handle errors where you know what to do about them, which is rarely where they
happen. A function deep inside your program can't know whether to retry, show a
message, or give up. Let it raise, and decide near the top: in the command, the
request handler, or the job.

That's also the one place where catching ``Exception`` is reasonable. Log it
with its traceback, and report the failure:

.. code-block:: python

    import logging
    import sys

    logger = logging.getLogger(__name__)

    def main():
        try:
            run()
        except KeyboardInterrupt:
            sys.exit(130)
        except Exception:
            logger.exception("Unexpected error")
            sys.exit(1)

``logger.exception()`` includes the traceback. See :doc:`/writing/logging`. Web
frameworks and task queues already have this outer layer, so use theirs.

In production, a service that collects errors is easier to live with than
searching through logs. `Sentry <https://docs.sentry.io/platforms/python/>`_ is
a popular choice for Python.


****************
Exception Groups
****************

When several tasks run at once, more than one can fail. Since Python 3.11,
``asyncio.TaskGroup`` reports all the failures together in an
``ExceptionGroup``, which you handle with ``except*``:

.. code-block:: python

    import asyncio

    async def main():
        try:
            async with asyncio.TaskGroup() as group:
                group.create_task(fetch_users())
                group.create_task(fetch_orders())
        except* TimeoutError as errors:
            print(f"{len(errors.exceptions)} requests timed out")

You'll rarely need to raise a group yourself.
