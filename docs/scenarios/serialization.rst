.. meta::
   :description: Serialize Python data safely: when to use JSON, CSV, TOML, YAML, MessagePack, Parquet, or Protocol Buffers, and why to keep pickle away from untrusted data.


##################
Data Serialization
##################

.. image:: /_static/photos/33467946364_3e59bd376a_k_d.jpg

Data serialization is the process of converting structured data to a format
that can be stored or shared, and later turned back into its original
structure.

This page makes a recommendation first, then covers the formats:

- **To exchange data between programs, use** :ref:`JSON
  <serialization-json-ref>`.
- **For configuration files that people edit, use** :ref:`TOML
  <serialization-toml-ref>`.
- **For rows and columns, use** :ref:`CSV <serialization-csv-ref>` when
  people or spreadsheets need to read them, and :ref:`Parquet
  <serialization-parquet-ref>` when the files get large.
- **Never load** :ref:`pickle <serialization-pickle-ref>` **data you didn't
  create yourself.** It can run arbitrary code.

Real Python's `guide to serializing data in Python
<https://realpython.com/python-serialize-data/>`_ compares the formats in
more depth.


************
Text Formats
************

Text formats are readable, easy to debug, and supported by every language.
Start here unless you have measured a reason not to.

.. _serialization-json-ref:

JSON
----

The :mod:`json` module in the standard library reads and writes JSON, which
handles nested data and is what most web APIs speak:

.. code-block:: python

    import json

    settings = {"theme": "dark", "recent_files": ["a.txt", "b.txt"]}

    with open("settings.json", "w", encoding="utf-8") as f:
        json.dump(settings, f, indent=2)

    with open("settings.json", encoding="utf-8") as f:
        settings = json.load(f)

See :doc:`/scenarios/json` for handling dates and other types that JSON
doesn't know about, for validation, and for faster libraries.

.. _serialization-csv-ref:

CSV
---

The :mod:`csv` module reads and writes tabular data. ``DictReader`` and
``DictWriter`` use the header row, so your code refers to columns by name:

.. code-block:: python

    import csv

    rows = [
        {"name": "Arthur", "towels": 1},
        {"name": "Ford", "towels": 2},
    ]

    with open("towels.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["name", "towels"])
        writer.writeheader()
        writer.writerows(rows)

    with open("towels.csv", newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            print(row["name"], int(row["towels"]))

CSV has no types: every value comes back as a string, so convert the numbers
and dates yourself. Always open the file with ``newline=""``, or you may get
blank lines between rows on Windows. If you're going to analyze the data
rather than loop over it, load it with pandas or Polars instead. See
:doc:`/scenarios/scientific`.

.. _serialization-toml-ref:

TOML
----

TOML is a configuration format that's easy to read and hard to get wrong.
It's what ``pyproject.toml`` uses. The :mod:`tomllib` module has been in the
standard library since Python 3.11:

.. code-block:: python

    import tomllib

    with open("pyproject.toml", "rb") as f:
        config = tomllib.load(f)

    print(config["project"]["name"])

``tomllib`` only reads. To write TOML, use `tomli-w
<https://pypi.org/project/tomli-w/>`_, or `TOML Kit
<https://tomlkit.readthedocs.io/>`_ if you need to keep the comments and
formatting of an existing file.

YAML
----

You'll meet YAML in tools such as GitHub Actions, Kubernetes, and Ansible.
`PyYAML <https://pyyaml.org/wiki/PyYAMLDocumentation>`_ is the usual library:

.. code-block:: python

    import yaml

    with open("config.yaml", encoding="utf-8") as f:
        config = yaml.safe_load(f)

Always use ``safe_load()``. PyYAML's unsafe loaders can build arbitrary
Python objects, which lets a malicious file run code. Watch out for
surprising conversions too: an unquoted ``no`` becomes ``False``. For a new
project's own configuration, prefer TOML.

`ruamel.yaml <https://yaml.dev/doc/ruamel.yaml/>`_ is the alternative when you
need to edit a file and keep its comments.

XML
---

See :doc:`/scenarios/xml`.


**************
Binary Formats
**************

Binary formats are smaller and faster to read, but you can't open them in a
text editor.

.. _serialization-parquet-ref:

Parquet
-------

`Parquet <https://parquet.apache.org/>`_ is the standard file format for
tabular data in analytics. It stores columns together, compresses well, and
remembers the type of each column. pandas and Polars both read and write it:

.. code-block:: python

    import pandas as pd

    df = pd.DataFrame({"name": ["Arthur", "Ford"], "towels": [1, 2]})
    df.to_parquet("towels.parquet")
    df = pd.read_parquet("towels.parquet")

pandas needs `PyArrow <https://arrow.apache.org/docs/python/>`_ installed for
this.

NumPy Arrays
------------

Use NumPy's own ``.npy`` format, which stores the array's shape and data type
along with the numbers:

.. code-block:: python

    import numpy as np

    grid = np.array([[1, 2, 3], [4, 5, 6]])
    np.save("grid.npy", grid)
    grid = np.load("grid.npy")

Older guides use ``tobytes()`` and ``frombuffer()``. Those drop the shape and
type, so you have to know both to get the same array back.

Protocol Buffers
----------------

Google's `Protocol Buffers <https://protobuf.dev/>`_ suit services written in
several languages that need to agree on a strict message format. You describe
the messages in a ``.proto`` file and generate Python classes from it. The
`Python tutorial <https://protobuf.dev/getting-started/pythontutorial/>`_
walks through the process.

MessagePack
-----------

`MessagePack <https://msgpack.org/>`_ is like JSON in a compact binary form,
with no schema to maintain. Use the `msgpack
<https://msgpack-python.readthedocs.io/>`_ package, or `msgspec
<https://msgspec.dev/>`_ if you also want to validate the data against type
hints.

.. _serialization-pickle-ref:

pickle
------

:mod:`pickle` is Python's own serialization format. It can store almost any
Python object, including instances of your own classes:

.. code-block:: python

    import pickle

    grades = {"Alice": 89, "Bob": 72, "Charles": 87}

    data = pickle.dumps(grades)
    grades = pickle.loads(data)

.. warning::

    Unpickling data can execute arbitrary code. Never unpickle data that
    came from a user, a network, or anywhere else you don't control. This
    includes machine learning models shared as pickle files.

Pickle also ties your data to your code: rename or move a class, and old
pickles stop loading. It's fine for short-lived data that stays inside one
application, such as a local cache or values passed between processes. For
anything you store long term or share, pick one of the formats above.


*******************
Flat or Nested Data
*******************

Decide on the shape of your data before you pick a format. Flat data has one
value per field, and fits CSV, Parquet, or a database table:

.. code-block:: python

    {"id": 1, "name": "Arthur", "city": "Cottington"}

Nested data has lists and dictionaries inside other values, and fits JSON,
TOML, or Protocol Buffers:

.. code-block:: python

    {"id": 1, "name": "Arthur", "address": {"city": "Cottington"}}

If you find yourself searching or updating parts of a large file, what you
want is a database, not a file format. :mod:`sqlite3` comes with Python. See
:doc:`/scenarios/db`.
