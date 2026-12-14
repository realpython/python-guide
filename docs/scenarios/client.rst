.. meta::
   :description: Write network client applications in Python: HTTP with Requests and HTTPX, messaging with ZeroMQ and RabbitMQ, and background task queues with Celery.


####################
Network Applications
####################

.. image:: /_static/photos/34364815780_bea6614025_k_d.jpg


****
HTTP
****

The Hypertext Transfer Protocol (HTTP) is an application protocol for
distributed, collaborative, hypermedia information systems. HTTP is the
foundation of data communication for the World Wide Web.

This page makes a recommendation first, then covers the alternatives:

- **For HTTP requests, use** `Requests`_.
- **If you need** ``async`` **or HTTP/2, use** `HTTPX`_.

.. _Requests: https://requests.readthedocs.io/
.. _HTTPX: https://www.python-httpx.org/

Requests
--------

Python's standard library has an HTTP client in ``urllib.request``, but its
API makes simple tasks verbose. Requests takes all of the work out of Python
HTTP, making your integration with web services seamless. There's no need to
manually add query strings to your URLs, or to form-encode your POST data,
and it decodes JSON for you. Keep-alive and connection pooling are
automatic, powered by urllib3.

.. code-block:: python

    import requests

    response = requests.get(
        "https://pypi.org/pypi/requests/json", timeout=10
    )
    response.raise_for_status()
    print(response.json()["info"]["version"])

Always pass a ``timeout``: without one, a request to an unresponsive server
can hang forever.

For a hands-on introduction, see Real Python's `guide to the Requests library
<https://realpython.com/python-requests/>`_.

- `Documentation <https://requests.readthedocs.io/>`_
- `PyPI <https://pypi.org/project/requests/>`_
- `GitHub <https://github.com/psf/requests>`_

Requests is the recommended HTTP client for most Python code.

HTTPX
-----

`HTTPX`_ has an API modeled on Requests, so the example above works by
changing the import, and adds what Requests lacks: an ``async`` client for
use with ``asyncio``, optional HTTP/2 support, and timeouts by default. It's
the HTTP client used by many modern libraries and API SDKs, and a good
choice for new code that may become ``async`` later.

.. code-block:: python

    import asyncio
    import httpx


    async def main():
        async with httpx.AsyncClient(timeout=10) as client:
            response = await client.get("https://www.python.org/")
            print(response.status_code)


    asyncio.run(main())

`aiohttp <https://docs.aiohttp.org/>`_ is the other established ``async``
HTTP library. It's also a web server framework, and is very fast with many
concurrent connections.


*******************
Distributed Systems
*******************


ZeroMQ
------

ØMQ (also spelled ZeroMQ, 0MQ or ZMQ) is a high-performance asynchronous
messaging library aimed at use in scalable distributed or concurrent
applications. It provides a message queue, but unlike message-oriented
middleware, a ØMQ system can run without a dedicated message broker. The
library is designed to have a familiar socket-style API. Use it from Python
with `pyzmq <https://pyzmq.readthedocs.io/>`_.

RabbitMQ
--------

RabbitMQ is an open source message broker software that implements the Advanced
Message Queuing Protocol (AMQP).  The RabbitMQ server is written in the Erlang
programming language and is built on the Open Telecom Platform framework for
clustering and failover. Client libraries to interface with the broker are
available for all major programming languages.

From Python, use `pika <https://pika.readthedocs.io/>`_, or `aio-pika
<https://docs.aio-pika.com/>`_ with ``asyncio``.

- `Homepage <https://www.rabbitmq.com/>`_
- `GitHub Organization <https://github.com/rabbitmq>`_

Task Queues
-----------

To run work in the background, such as sending emails or processing uploads
outside a web request, you usually don't talk to the broker directly.
`Celery <https://docs.celeryq.dev/>`_ is the established task queue, and runs
on RabbitMQ or Redis. For simpler needs, `RQ <https://python-rq.org/>`_ uses
Redis only and is much smaller.
