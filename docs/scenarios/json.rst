.. meta::
   :description: Parse and generate JSON in Python with the standard library json module, and when to use simplejson.


####
JSON
####

.. image:: /_static/photos/33928819683_97b5c6a184_k_d.jpg

The `json <https://docs.python.org/3/library/json.html>`_ library can parse
JSON from strings or files. The library parses JSON into a Python dictionary
or list. It can also convert Python dictionaries or lists into JSON strings.
Real Python's `guide to working with JSON in Python <https://realpython.com/python-json/>`_
goes further. If the other end is a browser, RealJS covers
`JSON on the JavaScript side <https://realjs.com/ref/builtins/json/>`_.


************
Parsing JSON
************

Take the following string containing JSON data:

.. code-block:: python

    json_string = '{"first_name": "Guido", "last_name":"Rossum"}'

It can be parsed like this:

.. code-block:: python

    import json
    parsed_json = json.loads(json_string)

and can now be used as a normal dictionary:

.. code-block:: python

    print(parsed_json['first_name'])
    "Guido"

You can also convert the following to JSON:

.. code-block:: python

    d = {
        'first_name': 'Guido',
        'second_name': 'Rossum',
        'titles': ['BDFL', 'Developer'],
    }

    json.dumps(d)
    # '{"first_name": "Guido", "second_name": "Rossum",
    #   "titles": ["BDFL", "Developer"]}'
