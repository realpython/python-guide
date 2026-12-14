.. meta::
   :description: Python libraries for asynchronous and event-driven networking: asyncio, Trio and AnyIO, Twisted, PyZMQ, and gevent.


##########
Networking
##########

.. image:: /_static/photos/34151833832_6bdfd930af_k_d.jpg


This page makes a recommendation first, then covers the alternatives:

- **For new networked code, use** :ref:`asyncio <network-asyncio-ref>`
  from the standard library.
- **For HTTP specifically, start from** :doc:`/scenarios/client` **or**
  :doc:`/scenarios/web` instead of raw sockets.


.. _network-asyncio-ref:

*******
asyncio
*******

:mod:`asyncio` is the standard library's framework for asynchronous I/O. It
runs many network connections concurrently in a single thread, using
``async`` and ``await``, and provides streams, servers, subprocesses, and
synchronization primitives. Most modern networking libraries, including
ASGI web frameworks, HTTPX, and database drivers, are built on it.

A minimal TCP echo server:

.. code-block:: python

    import asyncio


    async def handle(reader, writer):
        data = await reader.read(1024)
        writer.write(data)
        await writer.drain()
        writer.close()
        await writer.wait_closed()


    async def main():
        server = await asyncio.start_server(handle, "127.0.0.1", 8888)
        async with server:
            await server.serve_forever()


    asyncio.run(main())

`uvloop <https://uvloop.readthedocs.io/>`_ is a drop-in replacement for
asyncio's event loop that makes it noticeably faster on Linux and macOS.
Real Python's `asyncio walkthrough <https://realpython.com/async-io-python/>`_
explains the model.

asyncio is the recommended foundation for networking code.


**************
Trio and AnyIO
**************

`Trio <https://trio.readthedocs.io/>`_ is an alternative async library built
around *structured concurrency*: tasks live in "nurseries" that don't exit
until all their children have finished, which makes errors and cancellation
much easier to reason about. asyncio adopted the same idea with
``TaskGroup`` in Python 3.11.

`AnyIO <https://anyio.readthedocs.io/>`_ offers Trio-style APIs that run on
either asyncio or Trio. Library authors use it to support both, and it
powers Starlette and HTTPX.


*******
Twisted
*******

`Twisted <https://twisted.org/>`_ is an event-driven networking
engine. It can be used to build applications around many different networking
protocols, including HTTP servers and clients, applications using SMTP, POP3,
IMAP, or SSH protocols, instant messaging,
and `much more <https://docs.twisted.org/>`_. It predates asyncio by more
than a decade, is still maintained, and interoperates with it, so it remains
a solid choice for protocols it already implements.


*****
PyZMQ
*****

`PyZMQ <https://pyzmq.readthedocs.io/>`_ is the Python binding for
`ZeroMQ <https://zeromq.org/>`_, which is a high-performance asynchronous
messaging library. One great advantage of ZeroMQ is that it can be used for
message queuing without a message broker. The basic patterns for this are:

- request-reply: connects a set of clients to a set of services. This is a
  remote procedure call and task distribution pattern.
- publish-subscribe: connects a set of publishers to a set of subscribers.
  This is a data distribution pattern.
- push-pull (or pipeline): connects nodes in a fan-out/fan-in pattern that
  can have multiple steps and loops. This is a parallel task distribution
  and collection pattern.

For a quick start, read the `ZeroMQ guide <https://zguide.zeromq.org/>`_.


******
gevent
******

`gevent <https://www.gevent.org/>`_ is a coroutine-based Python networking
library that uses greenlets to provide a high-level synchronous API on top of
the libev or libuv event loop. Its "monkey patching" makes ordinary blocking
code cooperative without rewriting it with ``async`` and ``await``, which is
why it's still used to scale older WSGI applications. For new code, prefer
asyncio.
