.. meta::
   :description: Parse and generate JSON in Python: the standard library json module, handling dates and custom types, validation with Pydantic, and faster libraries like orjson.


####
JSON
####

.. image:: /_static/photos/33928819683_97b5c6a184_k_d.jpg

This page makes a recommendation first, then covers the alternatives:

- **To read and write JSON, use** the standard library's :mod:`json` module.
- **To check that JSON has the shape you expect, use** :ref:`Pydantic
  <json-validation-ref>`.
- **If profiling shows JSON is your bottleneck, use** :ref:`orjson or msgspec
  <json-faster-ref>`.

Real Python's `guide to working with JSON in Python
<https://realpython.com/python-json/>`_ goes further. If the other end is a
browser, RealJS covers `JSON on the JavaScript side
<https://realjs.com/ref/builtins/json/>`_.


************
Parsing JSON
************

``json.loads()`` turns a string into Python dictionaries, lists, strings,
numbers, booleans, and ``None``:

.. code-block:: python

    import json

    json_string = '{"first_name": "Guido", "last_name": "van Rossum"}'
    person = json.loads(json_string)

    print(person["first_name"])  # Guido

To read from a file, use ``json.load()``:

.. code-block:: python

    with open("person.json", encoding="utf-8") as f:
        person = json.load(f)

Invalid input raises ``json.JSONDecodeError``, which tells you the line and
column of the problem:

.. code-block:: python

    try:
        person = json.loads("{'first_name': 'Guido'}")
    except json.JSONDecodeError as error:
        print(f"Invalid JSON: {error}")

This example fails because JSON strings need double quotes. If your data has
single quotes, it's probably a printed Python dictionary rather than JSON.

You rarely need this module for web APIs. HTTP clients such as Requests and
HTTPX parse a response with ``response.json()``. See :doc:`/scenarios/client`.


************
Writing JSON
************

``json.dumps()`` returns a string, and ``json.dump()`` writes to a file:

.. code-block:: python

    person = {
        "first_name": "Guido",
        "last_name": "van Rossum",
        "titles": ["BDFL Emeritus", "Developer"],
    }

    print(json.dumps(person, indent=2, ensure_ascii=False))

    with open("person.json", "w", encoding="utf-8") as f:
        json.dump(person, f, indent=2, ensure_ascii=False)

``ensure_ascii=False`` keeps characters like ``é`` readable instead of
escaping them.

Dates and Other Types
---------------------

JSON has no type for dates, decimals, sets, or your own classes, so ``json``
raises a ``TypeError`` when it meets one. Pass a ``default`` function that
converts them:

.. code-block:: python

    from datetime import UTC, datetime

    def to_json(value):
        if isinstance(value, datetime):
            return value.isoformat()
        raise TypeError(f"Can't serialize {type(value).__name__}")

    event = {"name": "launch", "at": datetime(2026, 10, 9, tzinfo=UTC)}
    print(json.dumps(event, default=to_json))
    # {"name": "launch", "at": "2026-10-09T00:00:00+00:00"}

Two more conversions happen silently: tuples become lists, and dictionary
keys such as ``1`` become strings.


.. _json-validation-ref:

***************
Validating JSON
***************

``json.loads()`` only checks the syntax. When the data comes from outside
your program, check its contents as well, or a missing field will surface as
a confusing error somewhere else. `Pydantic <https://docs.pydantic.dev/>`_
does this from ordinary type hints:

.. code-block:: python

    from datetime import datetime

    from pydantic import BaseModel

    class Event(BaseModel):
        name: str
        at: datetime

    raw = '{"name": "launch", "at": "2026-10-09T00:00:00Z"}'
    event = Event.model_validate_json(raw)

    print(event.at.year)  # 2026
    print(event.model_dump_json())

The date arrives as a real ``datetime``, and bad input raises a
``ValidationError`` that lists every problem. See :doc:`/writing/typing` for
more on type hints.


.. _json-faster-ref:

****************
Faster Libraries
****************

The standard library is fast enough for most programs. If profiling says
otherwise:

`orjson <https://github.com/ijl/orjson>`_
  A fast JSON library written in Rust. It handles dataclasses, dates, and
  UUIDs without a ``default`` function. Its ``dumps()`` returns ``bytes``, not
  a string.

`msgspec <https://msgspec.dev/>`_
  Decodes JSON straight into typed objects and validates it in the same step.

For a file that's too large to fit in memory, store one JSON object per line
(often called JSON Lines) and parse it line by line:

.. code-block:: python

    with open("events.jsonl", encoding="utf-8") as f:
        for line in f:
            event = json.loads(line)

Older guides recommend ``simplejson``. It's the project the standard library
module grew out of, and new code rarely needs it.
