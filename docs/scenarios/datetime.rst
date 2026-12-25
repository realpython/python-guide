.. meta::
   :description: Handle dates, times, and time zones in Python: timezone-aware datetimes, zoneinfo, UTC storage, parsing and formatting, and daylight saving time.


###############
Dates and Times
###############

.. image:: /_static/photos/33573767786_eececc5d27_k_d.jpg

Time is an illusion, and lunchtime doubly so. Code that handles time has to be
more careful than that.

This page makes a recommendation first, then covers the details:

- **Use** :mod:`datetime` **and** :mod:`zoneinfo` from the standard library.
- **Always attach a time zone** to a ``datetime``. One without a time zone is
  ambiguous.
- **Store and compare moments in UTC.** Convert to local time when you show
  them to someone.
- **Exchange dates as ISO 8601 strings**, such as
  ``2026-10-09T14:30:00+00:00``.

Real Python's `guide to datetime <https://realpython.com/python-datetime/>`_
covers the module from the beginning.


***************
Aware and Naive
***************

A ``datetime`` with a time zone is *aware*. One without is *naive*, and
nothing in it says whether 14:30 means London or Tokyo. Ask for the current
time in UTC, and you avoid the problem:

.. code-block:: python

    from datetime import UTC, datetime

    now = datetime.now(UTC)

Don't use ``datetime.utcnow()``. It returns a naive value, so other code will
treat it as local time, and it's been deprecated since Python 3.12. Before
Python 3.11, write ``timezone.utc`` instead of ``UTC``.

Python refuses to compare or subtract a naive and an aware ``datetime``. If
you hit that ``TypeError``, find out which time zone the naive value was meant
to be in, and attach it where the value enters your program.
`Ruff's DTZ rules <https://docs.astral.sh/ruff/rules/#flake8-datetimez-dtz>`_
can find the calls that create naive values.


**********
Time Zones
**********

:mod:`zoneinfo` gives you the time zones of the IANA database by name:

.. code-block:: python

    from datetime import UTC, datetime
    from zoneinfo import ZoneInfo

    launch = datetime(2026, 10, 9, 14, 30, tzinfo=UTC)

    print(launch.astimezone(ZoneInfo("Asia/Tokyo")))
    # 2026-10-09 23:30:00+09:00

Use names like ``Europe/Berlin`` rather than a fixed offset like ``+01:00``. A
name knows about daylight saving time, and an offset doesn't.

Windows doesn't ship the time zone database, and some slim containers don't
either. Add the `tzdata <https://tzdata.python.org>`_ package to your
dependencies if your code runs there.

Older guides recommend ``pytz``. ``zoneinfo`` replaces it, and doesn't need
the special ``localize()`` calls.


**********************
Parsing and Formatting
**********************

For data that programs exchange, use ISO 8601 in both directions:

.. code-block:: python

    launch = datetime.fromisoformat("2026-10-09T14:30:00Z")
    print(launch.isoformat())
    # 2026-10-09T14:30:00+00:00

For other formats, ``strptime()`` parses and ``strftime()`` formats:

.. code-block:: python

    day = datetime.strptime("09/10/2026", "%d/%m/%Y").date()
    print(day.strftime("%A, %B %d, %Y"))
    # Friday, October 09, 2026

Is 09/10 in September or October? You can't tell from the string. Spell out
the format rather than letting a library guess it.


********************
Daylight Saving Time
********************

Adding a ``timedelta`` to a local time moves the clock on the wall, not the
time that has passed. This matters twice a year:

.. code-block:: python

    from datetime import UTC, datetime, timedelta
    from zoneinfo import ZoneInfo

    berlin = ZoneInfo("Europe/Berlin")
    start = datetime(2026, 3, 28, 12, 0, tzinfo=berlin)

    # The same time on the clock the next day, only 23 hours later
    print(start + timedelta(days=1))
    # 2026-03-29 12:00:00+02:00

    # Exactly 24 hours later
    later = start.astimezone(UTC) + timedelta(hours=24)
    print(later.astimezone(berlin))
    # 2026-03-29 13:00:00+02:00

For "every day at noon", the first is right. For "24 hours from now", do the
arithmetic in UTC.

There's one exception to storing UTC. For an event in the future at a local
time, such as a meeting at 9:00 in Berlin next year, store the local time and
the name of the time zone. Governments change their time zone rules, and the
UTC value you worked out today may be wrong by then.


******************
Measuring Duration
******************

Don't subtract two readings of the clock to time something. The system clock
can be adjusted while your code runs. Use ``time.perf_counter()``, which only
goes forward:

.. code-block:: python

    import time

    start = time.perf_counter()
    sum(range(1_000_000))
    print(f"Took {time.perf_counter() - start:.3f} seconds")


***************
Other Libraries
***************

`whenever <https://whenever.readthedocs.io/>`_
  Uses separate types for exact moments, local times, and times in a zone, so
  a type checker catches mix-ups. Worth a look if your application does a lot
  of date arithmetic.

`python-dateutil <https://dateutil.readthedocs.io/en/stable/>`_
  Adds ``relativedelta`` for steps like "one month later" and support for
  recurring events.

`Pendulum <https://pendulum.eustace.io/>`_ and `Arrow <https://arrow.readthedocs.io/>`_
  Friendlier replacements for ``datetime``. You'll find them in many existing
  projects. New code needs them less now that the standard library has
  ``zoneinfo`` and a better ``fromisoformat()``.

In tests, freeze the clock instead of depending on today's date. `time-machine
<https://time-machine.readthedocs.io/>`_ and `freezegun
<https://github.com/spulec/freezegun>`_ both do this.
