.. meta::
   :description: Parse XML in Python with ElementTree or lxml, turn it into dictionaries with xmltodict, validate it with xmlschema, and handle untrusted XML safely.


###########
XML parsing
###########

.. image:: /_static/photos/33888714601_a1f7d020a2_k_d.jpg

This page makes a recommendation first, then covers the alternatives:

- **For most XML, use** :ref:`ElementTree <xml-elementtree-ref>` from the
  standard library.
- **For full XPath, XSLT, or very large files, use** :ref:`lxml
  <xml-lxml-ref>`.
- **To get a dictionary and move on, use** :ref:`xmltodict
  <xml-xmltodict-ref>`.
- **If the XML comes from someone else**, read :ref:`xml-untrusted-ref`
  first.

Real Python's `roadmap to XML parsers in Python
<https://realpython.com/python-xml-parser/>`_ compares the options in detail.

The examples use this file, saved as :file:`books.xml`:

.. code-block:: xml

    <?xml version="1.0"?>
    <library>
      <book id="42">
        <title>The Hitchhiker's Guide to the Galaxy</title>
        <year>1979</year>
      </book>
      <book id="43">
        <title>The Restaurant at the End of the Universe</title>
        <year>1980</year>
      </book>
    </library>


.. _xml-elementtree-ref:

***********
ElementTree
***********

:mod:`xml.etree.ElementTree` parses a document into a tree of elements. Each
element has a tag, attributes, text, and children:

.. code-block:: python

    import xml.etree.ElementTree as ET

    root = ET.parse("books.xml").getroot()

    for book in root.findall("book"):
        print(book.get("id"), book.findtext("title"))

Use ``ET.fromstring()`` for XML that's already in a string. If a document uses
namespaces, a plain tag name finds nothing. Pass a mapping of prefixes to
``findall()``:

.. code-block:: python

    feed = ET.fromstring(
        '<feed xmlns="http://www.w3.org/2005/Atom">'
        "<entry><title>Hello</title></entry></feed>"
    )

    ns = {"atom": "http://www.w3.org/2005/Atom"}
    for entry in feed.findall("atom:entry", ns):
        print(entry.findtext("atom:title", namespaces=ns))


.. _xml-lxml-ref:

****
lxml
****

`lxml <https://lxml.de/>`_ wraps the C libraries libxml2 and libxslt. Its API
closely follows ElementTree, and it adds complete XPath support, XSLT, and
schema validation:

.. code-block:: python

    from lxml import etree

    tree = etree.parse("books.xml")
    titles = tree.xpath("//book[year < 1980]/title/text()")
    print(titles)

It can parse messy real-world HTML too. See :doc:`/scenarios/scrape`.


.. _xml-xmltodict-ref:

*********
xmltodict
*********

`xmltodict <https://github.com/martinblech/xmltodict>`_ makes working with XML
feel like working with JSON. Attributes get an ``@`` prefix, and repeated
elements become a list:

.. code-block:: python

    import xmltodict

    with open("books.xml", "rb") as f:
        doc = xmltodict.parse(f, force_list=("book",))

    for book in doc["library"]["book"]:
        print(book["@id"], book["title"])

``force_list`` matters. Without it, a library with a single book gives you a
dictionary instead of a list, and the loop breaks.

``xmltodict.unparse()`` turns a dictionary back into XML, and a streaming mode
handles files that don't fit in memory.


*********
xmlschema
*********

`xmlschema <https://xmlschema.readthedocs.io/>`_ validates documents against
an XSD schema, and uses the schema to convert values to the right Python
types. An element declared as ``xs:integer`` comes back as an ``int``:

.. code-block:: python

    import xmlschema

    schema = xmlschema.XMLSchema("books.xsd")

    schema.validate("books.xml")  # Raises an exception if it's invalid
    data = schema.to_dict("books.xml")


.. _xml-untrusted-ref:

*************
Untrusted XML
*************

A few lines of malicious XML can expand to gigabytes in memory, and some
parsers can be tricked into reading local files. When you don't control where
a document comes from:

- Keep Python up to date. The standard library relies on the Expat parser,
  and `versions before 2.7.2 may be vulnerable
  <https://docs.python.org/3/library/xml.html#xml-security>`_. Check
  ``pyexpat.EXPAT_VERSION`` to see yours.
- With lxml, turn off entity expansion and network access:

  .. code-block:: python

      from lxml import etree

      parser = etree.XMLParser(resolve_entities=False, no_network=True)
      tree = etree.parse("upload.xml", parser)

- Limit the size of the documents you accept.

Older guides recommend ``defusedxml``, which blocks these attacks in the
standard library's parsers. Its last stable release dates from 2021, and
current versions of Expat include their own protection against the expansion
attacks.
