.. meta::
   :description: Use Python's logging module effectively: when to log instead of print, how to configure logging in libraries and applications, and when to use structlog or Loguru.



#######
Logging
#######

.. image:: /_static/photos/35254379756_c9fe23f843_k_d.jpg

Logging serves two purposes:

- **Diagnostic logging** records events related to the application's
  operation. If a user calls in to report an error, for example, the logs
  can be searched for context.
- **Audit logging** records events for business analysis. A user's
  transactions can be extracted and combined with other user details for
  reports or to optimize a business goal.

This page makes a recommendation first, then covers the details:

- **Use the standard library's** :mod:`logging` **module.** Your dependencies
  use it already, so their messages end up in the same place as yours.
- **In every module, create a logger** with ``logging.getLogger(__name__)``.
- **Configure logging once**, where your application starts, and never in a
  library.
- **If machines read your logs, use** :ref:`structlog
  <logging-alternatives-ref>` to write them as JSON.

Real Python's `guide to logging in Python
<https://realpython.com/python-logging/>`_ is a readable way in, and so is the
official `basic logging tutorial`_.


*************
... or Print?
*************

``print`` is the right choice for the output of a command-line tool, the part
that people asked for or pipe into another program. For messages *about* what
the program is doing, logging is better:

- The `log record`_, which is created with every logging event, contains
  readily available diagnostic information such as the file name, full path,
  function, and line number of the logging event.
- Events logged in included modules are automatically accessible via the root
  logger to your application's logging stream, unless you filter them out.
- You can choose how much to see, for the whole program or for one noisy
  package, with :meth:`logging.Logger.setLevel`.


****************
Writing Messages
****************

.. code-block:: python

    import logging

    logger = logging.getLogger(__name__)

    def charge(order_id, amount):
        logger.info("Charging order %s: %s", order_id, amount)
        try:
            send_payment(order_id, amount)
        except ConnectionError:
            logger.exception("Payment failed for order %s", order_id)
            raise

- **Pass values as arguments** instead of using an f-string. The message is only
  put together if it's going to be written, and tools that collect errors can
  group messages with the same text.
- **Use** ``logger.exception()`` **inside an** ``except`` **block.** It logs at
  the error level and adds the traceback. See :doc:`/writing/errors`.
- **Pick the level by who should care.** ``DEBUG`` is for you while developing,
  ``INFO`` for normal events worth recording, ``WARNING`` for something odd that
  the program coped with, and ``ERROR`` for a failure that someone should look
  at.
- **Leave out passwords, tokens, and personal data.** Logs get copied to many
  places.


********************
Logging in a Library
********************

Notes for `configuring logging for a library`_ are in the
logging tutorial. Because the *user*, not the library, should
dictate what happens when a logging event occurs, one admonition bears
repeating:

.. note::
    It is strongly advised that you do not add any handlers other than
    NullHandler to your library’s loggers.


Best practice when instantiating loggers in a library is to only create them
using the ``__name__`` global variable: the :mod:`logging` module creates a
hierarchy of loggers using dot notation, so using ``__name__`` ensures
no name collisions.

Place this in your ``__init__.py``, as `Requests`_ and many other libraries do:

.. code-block:: python

    import logging

    logging.getLogger(__name__).addHandler(logging.NullHandler())


*************************
Logging in an Application
*************************

The `twelve factor app <https://12factor.net>`_, an authoritative reference
for good practice in application development, contains a section on
`logging best practice <https://12factor.net/logs>`_. It emphatically
advocates for treating log events as an event stream, and for
sending that event stream to standard output to be handled by the
application environment. Docker, systemd, and every hosting platform collect
that stream for you, so you don't need to manage log files.

Basic Configuration
~~~~~~~~~~~~~~~~~~~

For scripts and small applications, one call at the start is enough:

.. code-block:: python

    import logging

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)-8s %(name)s: %(message)s",
    )

    logger = logging.getLogger(__name__)
    logger.info("Often makes a very good meal of %s", "visiting tourists")

Without any configuration, Python only shows warnings and errors. That's the
usual reason why ``logger.info()`` seems to do nothing. ``basicConfig()`` writes
to standard error; pass ``stream=sys.stdout`` if you want standard output.

Configuration With a Dictionary
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Once you need several handlers, or different levels for different packages, use
:func:`logging.config.dictConfig`:

.. code-block:: python

    import logging
    from logging.config import dictConfig

    dictConfig({
        "version": 1,
        "disable_existing_loggers": False,
        "formatters": {
            "default": {
                "format": "%(asctime)s %(levelname)-8s %(name)s: %(message)s",
            },
        },
        "handlers": {
            "console": {
                "class": "logging.StreamHandler",
                "formatter": "default",
            },
        },
        "root": {"handlers": ["console"], "level": "INFO"},
        "loggers": {
            "urllib3": {"level": "WARNING"},
        },
    })

    logger = logging.getLogger(__name__)
    logger.info("Often makes a very good meal of %s", "visiting tourists")

Set ``disable_existing_loggers`` to ``False``. It defaults to ``True``, which
silences every logger that was created before this code ran, including those of
the packages you've imported.

The dictionary can come from a file, so that you can change the configuration
without touching the code. Load it with :mod:`json`, :mod:`tomllib`, or PyYAML
and pass the result to ``dictConfig()``:

.. code-block:: python

    import tomllib
    from logging.config import dictConfig

    with open("logging.toml", "rb") as f:
        dictConfig(tomllib.load(f))

You'll also see INI files loaded with :func:`logging.config.fileConfig`. That's
the older format and it supports less, so prefer ``dictConfig()`` for new code.


.. _logging-alternatives-ref:

************
Alternatives
************

`structlog <https://www.structlog.org/>`_
  Logs events with named values, such as ``log.info("charged",
  order_id=42)``, and writes them as readable text during development and JSON
  in production. The best choice when a log service indexes and searches your
  logs. It works together with the standard library.

`Loguru <https://loguru.readthedocs.io/en/stable/>`_
  Makes logging nearly as simple as ``print``, with one ready-made logger to
  import. It's pleasant in scripts and applications. Avoid it in libraries,
  which should leave the choice to their users.


.. _basic logging tutorial: https://docs.python.org/3/howto/logging.html
.. _configuring logging for a library: https://docs.python.org/3/howto/logging.html#configuring-logging-for-a-library
.. _log record: https://docs.python.org/3/library/logging.html#logrecord-attributes
.. _Requests: https://github.com/psf/requests
