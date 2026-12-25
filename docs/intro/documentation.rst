.. meta::
   :description: Where to find Python documentation: the official Python docs, Read the Docs, and the built-in pydoc tool.



#############
Documentation
#############

.. image:: /_static/photos/33928823133_2f3d32cf32_k_d.jpg


**********************
Official Documentation
**********************

The `official Python documentation <https://docs.python.org/3/>`_ covers the
language and the standard library. These parts are worth knowing:

- `The Python Tutorial <https://docs.python.org/3/tutorial/>`_, an introduction
  for people who can already program.
- `The Library Reference <https://docs.python.org/3/library/>`_, for looking up
  modules and functions.
- `The Language Reference <https://docs.python.org/3/reference/>`_, for the exact
  rules of the language.
- `What's New in Python <https://docs.python.org/3/whatsnew/>`_, for what changed
  in each version.

Check the version selector at the top of the page. If you're on an older Python,
a feature you're reading about may not exist yet.


*************
Read the Docs
*************

Read the Docs is a popular community project that hosts documentation
for open source software. It holds documentation for many Python modules,
both popular and exotic.

    `Read the Docs <https://readthedocs.org/>`_


*****
pydoc
*****

:program:`pydoc` is a utility that is installed when you install Python.
It allows you to quickly retrieve and search for documentation from your
shell. For example, if you needed a quick refresher on the
:mod:`time` module, pulling up documentation would be as simple as:

    .. code-block:: console

       $ python -m pydoc time

The above command is essentially equivalent to opening the Python REPL
and running:

    .. code-block:: pycon

       >>> import time
       >>> help(time)

``python -m pydoc -b`` starts a local web server and opens the documentation of
every installed module in your browser, which is handy when you're offline.
