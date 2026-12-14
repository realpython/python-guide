.. meta::
   :description: Scrape data from web pages with Python: Requests or HTTPX with Beautiful Soup or lxml, Playwright for JavaScript-heavy sites, and Scrapy for large crawls.


#############
HTML Scraping
#############

.. image:: /_static/photos/34268661876_442428e122_k_d.jpg


************
Web Scraping
************

Web sites are written using HTML, which means that each web page is a
structured document. Sometimes it would be great to obtain some data from
them and preserve the structure while we're at it. Web sites don't always
provide their data in comfortable formats such as CSV or JSON.

This is where web scraping comes in. Web scraping is the practice of using a
computer program to sift through a web page and gather the data that you need
in a format most useful to you while at the same time preserving the structure
of the data. Real Python's `practical introduction to web scraping
<https://realpython.com/python-web-scraping-practical-introduction/>`_
covers the basics in more depth.

This page makes a recommendation first, then covers the alternatives:

- **For most pages, fetch with** :doc:`Requests </scenarios/client>` **and
  parse with** `Beautiful Soup`_.
- **If the data only appears after JavaScript runs, use** `Playwright`_.
- **To crawl many pages or a whole site, use** `Scrapy`_.

.. _Beautiful Soup: https://www.crummy.com/software/BeautifulSoup/
.. _Playwright: https://playwright.dev/python/
.. _Scrapy: https://scrapy.org/

Before you scrape, check whether the site offers an API or a data download,
which is more reliable than parsing HTML. Respect the site's terms of use and
its :file:`robots.txt`, and keep your request rate low so you don't overload
the server.


***************************
Requests and Beautiful Soup
***************************

`Beautiful Soup`_ parses HTML, including the messy, broken kind found on
real web sites, into a tree you can search with CSS selectors or by tag and
attribute. Install it together with Requests:

.. code-block:: console

    $ uv add requests beautifulsoup4

This example collects quotes from `quotes.toscrape.com
<https://quotes.toscrape.com/>`_, a site built for practicing web scraping:

.. code-block:: python

    import requests
    from bs4 import BeautifulSoup

    url = "https://quotes.toscrape.com/"
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")

    for quote in soup.select("div.quote"):
        text = quote.select_one("span.text").get_text()
        author = quote.select_one("small.author").get_text()
        print(f"{author}: {text}")

To find the right selectors, open the page in your browser, right-click the
element you want, and choose *Inspect*. Here, each quote is a ``div`` with
the class ``quote``, containing the text in a ``span`` and the author in a
``small`` element:

.. code-block:: html

    <div class="quote">
      <span class="text">“The world as we have created it...”</span>
      <span>by <small class="author">Albert Einstein</small></span>
    </div>

Running the script prints one line per quote:

.. code-block:: text

    Albert Einstein: “The world as we have created it...”
    ...

Real Python's `Beautiful Soup tutorial
<https://realpython.com/beautiful-soup-web-scraper-python/>`_ goes further,
including following links to the next page.

Requests and Beautiful Soup are the recommended starting point for web
scraping.


lxml and XPath
--------------

`lxml <https://lxml.de/>`_ is a fast library for parsing XML and HTML, and
supports XPath, a query language for locating elements in structured
documents. Use it directly when you're parsing a lot of pages and speed
matters, or when you prefer XPath to CSS selectors:

.. code-block:: python

    import requests
    from lxml import html

    response = requests.get("https://quotes.toscrape.com/", timeout=10)
    tree = html.fromstring(response.content)
    authors = tree.xpath('//small[@class="author"]/text()')

Beautiful Soup can also use lxml as its parser, with
``BeautifulSoup(response.text, "lxml")``, for a speedup without changing your
code.


**************************
Pages That Need JavaScript
**************************

Many modern sites send an almost empty HTML page and build the content with
JavaScript in the browser, so Requests never sees the data. Before reaching
for a browser, open your browser's developer tools, look at the *Network*
tab, and check whether the page loads its data from a JSON API you can call
directly. That's faster and more robust than parsing HTML.

Otherwise, drive a real browser with `Playwright`_. It runs Chromium,
Firefox or WebKit, waits for content to appear, and lets you read the
rendered page:

.. code-block:: console

    $ uv add playwright
    $ uv run playwright install chromium

.. code-block:: python

    from playwright.sync_api import sync_playwright

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto("https://quotes.toscrape.com/js/")
        authors = page.locator("small.author").all_inner_texts()
        browser.close()

`Selenium <https://www.selenium.dev/>`_ does the same job and is still widely
used, especially in existing test suites, but Playwright is easier to set up
and waits for elements automatically.


******
Scrapy
******

`Scrapy`_ is a framework for crawling: it follows links, schedules and
retries requests, runs many of them concurrently while throttling politely,
and exports the results to JSON, CSV, or a database. Use it when you're
collecting data from hundreds or thousands of pages rather than a few.
