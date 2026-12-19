.. meta::
   :description: Python web development in 2026: choosing between Django, FastAPI and Flask, running them with Gunicorn, Uvicorn or Granian, hosting, and templating with Jinja2.


#############################
Web Applications & Frameworks
#############################

.. image:: /_static/photos/34309496175_b82d104282_k_d.jpg

As a powerful scripting language adapted to both fast prototyping
and bigger projects, Python is widely used in web application
development.

This page makes a recommendation first, then explains the pieces behind it:

- **For a full website with a database, accounts and an admin, use**
  :ref:`Django <django-ref>`.
- **For an API, use** :ref:`FastAPI <fastapi-ref>`.
- **For a small site or service where you'd rather pick each piece
  yourself, use** :ref:`Flask <flask-ref>`.

All three are mature, actively maintained, and among the most used Python
web frameworks: in the `2024 Python Developers Survey
<https://lp.jetbrains.com/python-developers-survey-2024/>`_, 38% of
respondents used FastAPI, 35% Django and 34% Flask. You won't go wrong with
any of them, so pick by the shape of your project, not by benchmarks.


*******
Context
*******

WSGI and ASGI
-------------

The Web Server Gateway Interface (or "WSGI" for short) is a standard
interface between web servers and Python web application frameworks. By
standardizing behavior and communication between web servers and Python web
frameworks, WSGI makes it possible to write portable Python web code that
can be deployed in any :ref:`WSGI-compliant server <wsgi-servers-ref>`.
WSGI is documented in :pep:`3333`.

WSGI handles one request per call and has no room for ``async`` code or
long-lived connections such as WebSockets. `ASGI
<https://asgi.readthedocs.io/>`_, the Asynchronous Server Gateway Interface,
is its successor for that world. FastAPI, Starlette, Litestar and Quart are
ASGI frameworks. Django speaks both, and Flask is WSGI only.

You don't need to choose between the two up front. Your framework decides
which interface it speaks, and the :ref:`application server
<wsgi-servers-ref>` you run it with has to match.


**********
Frameworks
**********

Broadly speaking, a web framework consists of a set of libraries and a main
handler within which you can build custom code to implement a web application
(i.e. an interactive web site). Most web frameworks include patterns and
utilities to accomplish at least the following:

URL Routing
  Matches an incoming HTTP request to a particular piece of Python code to
  be invoked

Request and Response Objects
  Encapsulates the information received from or sent to a user's browser

Template Engine
  Allows for separating Python code implementing an application's logic from
  the HTML (or other) output that it produces

Development Web Server
  Runs an HTTP server on development machines to enable rapid development;
  often automatically reloads server-side code when files are updated


.. _django-ref:

Django
------

`Django <https://www.djangoproject.com>`_ is a "batteries included" web
application framework, and is an excellent choice for creating content-oriented
websites. It ships with an ORM, database migrations, authentication, forms,
an admin interface and a templating system, so you can build complex,
database-backed web applications quickly without assembling the parts
yourself.

Django releases a new feature version every eight months, and every third
one is a long-term support (LTS) release with three years of security fixes.
If you deploy and then mostly leave a site alone, stay on an LTS release.
Check the `supported versions
<https://www.djangoproject.com/download/#supported-versions>`_ table for the
current ones.

Django has a large and active community, and many pre-built `re-usable
packages <https://djangopackages.org/>`_ that can be incorporated into a new
project as-is, or customized to fit your needs. For APIs on top of Django,
`Django REST framework <https://www.django-rest-framework.org/>`_ is the
long-standing choice, and `Django Ninja <https://django-ninja.dev/>`_ offers
a FastAPI-style alternative.

There are annual Django conferences `in the United States
<https://djangocon.us/>`_, `Europe <https://djangocon.eu>`_, and
`Africa <https://djangocon.africa/>`_.

Django is the default choice for a web application with users, a database,
and pages rendered on the server.

.. _fastapi-ref:

FastAPI
-------

`FastAPI <https://fastapi.tiangolo.com>`_ is a modern framework for building
APIs, based on `Starlette <https://starlette.dev/>`_ and `Pydantic
<https://docs.pydantic.dev/>`_.

FastAPI takes advantage of standard Python type hints in function parameters
to declare request parameters and bodies, perform data conversion and
validation, and generate interactive API documentation with **OpenAPI**
(including **JSON Schema**). It also includes a dependency injection system
and tools for security and authentication.

.. code-block:: python

    from fastapi import FastAPI

    app = FastAPI()


    @app.get("/items/{item_id}")
    def read_item(item_id: int, q: str | None = None):
        return {"item_id": item_id, "q": q}

FastAPI leaves the database, migrations and an admin interface to you. If
your project needs those, start with Django instead.

To try it out, follow Real Python's `introduction to FastAPI
<https://realpython.com/get-started-with-fastapi/>`_.

FastAPI is the recommended choice for new Python APIs.

.. _flask-ref:

Flask
-----

`Flask <https://flask.palletsprojects.com/>`_ is a "microframework" for
Python, and is an excellent choice for building smaller applications, APIs,
and web services.

Building an app with Flask is a lot like writing standard Python modules,
except some functions have routes attached to them. It's really beautiful.

Rather than aiming to provide everything you could possibly need, Flask
implements the most commonly-used core components of a web application
framework, like URL routing, request and response objects, and templates.
For anything else, such as database access or form validation, you choose a
library yourself or use one of the many `extensions
<https://flask.palletsprojects.com/extensions/>`_.

Flask is a WSGI framework. If you like its style but need ``async`` and
WebSockets, `Quart <https://quart.palletsprojects.com/>`_ is the same API on
top of ASGI, maintained by the same Pallets team.

Flask is the default choice for a small Python web application that isn't a
good fit for Django.

Other Frameworks
----------------

These are well maintained and have real users, but you should have a reason
to pick one of them over the three above.

`Litestar <https://litestar.dev/>`_
  An ASGI framework for APIs in the same space as FastAPI, run by a team of
  maintainers rather than one person, with more built in (such as data
  transfer objects and a plugin system for SQLAlchemy).

`Starlette <https://starlette.dev/>`_
  The lightweight ASGI toolkit underneath FastAPI. Use it directly when you
  want ASGI without FastAPI's validation layer.

`Falcon <https://falconframework.org/>`_
  A minimal, fast framework for REST APIs and microservices, mapping URIs to
  resources with responders such as ``on_get()`` and ``on_put()``. It
  supports both WSGI and ASGI.

`Tornado <https://www.tornadoweb.org/>`_
  An asynchronous framework and networking library that predates
  ``asyncio``. It's still maintained, but new async projects are better
  served by an ASGI framework.

`Pyramid <https://trypyramid.com/>`_
  A flexible framework with a focus on modularity. It powers `PyPI
  <https://pypi.org/>`_ and still has loyal users, but sees few new
  projects.


.. _wsgi-servers-ref:

*******************
Application Servers
*******************

The development server that comes with your framework isn't meant for
production. In production, an *application server* runs your Python code and
speaks WSGI or ASGI to it.

.. _gunicorn-ref:

Gunicorn
--------

`Gunicorn <https://gunicorn.org/>`_ (Green Unicorn) is a pure-Python server
with sane defaults that is extremely easy to use and configure. It manages a
pool of worker processes, restarts them if they crash, and reloads them
without dropping requests.

Gunicorn has served WSGI apps such as Django and Flask for over a decade.
Since version 25.1 its built-in ASGI worker is stable too, so the same server
can run FastAPI or async Django:

.. code-block:: console

    $ gunicorn myproject.wsgi            # Django or Flask (WSGI)
    $ gunicorn -k asgi myapp.main:app    # FastAPI and other ASGI apps

Gunicorn is the recommended application server for new Python web
applications. It runs on Linux and macOS, not Windows.

Uvicorn
-------

`Uvicorn <https://uvicorn.dev/>`_ is a fast ASGI server, and the one
FastAPI's own ``fastapi run`` command uses. It's a good choice on its own,
in a container where the orchestrator handles restarts and scaling.

Granian
-------

`Granian <https://github.com/emmett-framework/granian>`_ is an application
server written in Rust that serves WSGI and ASGI apps, with HTTP/2 support
built in. It's worth a look when you've measured that the server, not your
code or your database, is the bottleneck.

Waitress
--------

`Waitress <https://docs.pylonsproject.org/projects/waitress/>`_ is a
pure-Python WSGI server. Its main reason to exist today is that it runs on
Windows, where Gunicorn doesn't.

.. _uwsgi-ref:

uWSGI
-----

`uWSGI <https://uwsgi-docs.readthedocs.io>`_ is a full stack for building
hosting services, and was long a common choice behind Nginx. The project has
been in maintenance mode since October 2022: it gets bug fixes but no new
features.

Don't start new projects on uWSGI. If it already runs your app fine, there's
no rush to migrate, but plan to move to Gunicorn when you next touch the
deployment.

.. _nginx-ref:

.. _server-best-practices-ref:

*********************
Server Best Practices
*********************

A self-hosted Python application typically runs in an application server
such as :ref:`Gunicorn <gunicorn-ref>`, behind a reverse proxy such as
`Nginx <https://nginx.org/>`_ or `Caddy <https://caddyserver.com/>`_.

The application server runs your Python code, while the reverse proxy handles
tasks better suited for it such as TLS certificates, static file serving,
request buffering, and protecting the app from slow clients. Caddy obtains
and renews HTTPS certificates automatically, which makes it the easier of the
two to set up.

In a container setup, a load balancer or ingress usually plays the reverse
proxy's role, and the container runs only the application server. See
:doc:`/shipping/docker` for building the image.


*******
Hosting
*******

Platform-as-a-Service (PaaS) is a type of cloud computing infrastructure
which abstracts and manages infrastructure, routing, and scaling of web
applications. When using a PaaS, application developers can focus on writing
application code rather than needing to be concerned with deployment
details.

When a platform scales an application across multiple workers or instances,
each worker runs in a separate process with its own memory. Python objects
stored in memory are not automatically shared between workers, so a request
handled by a different worker may not see state stored by an earlier request.
In-memory state is also lost when a worker restarts. Use a shared database or
cache when state needs to be available across workers or survive restarts.

Most of today's platforms build and run a container from your repository or
your ``Dockerfile``, so the same app moves between them without much change.
Popular choices for Python include `Render <https://render.com/>`_,
`Fly.io <https://fly.io/>`_, and `Railway <https://railway.com/>`_.
`PythonAnywhere <https://www.pythonanywhere.com/>`_ is aimed at Python
specifically and has a free tier that is handy for learning.

Older guides recommend `Heroku <https://www.heroku.com/python>`_. It ended
its free plan in 2022, and in February 2026 Salesforce moved it into
"sustaining engineering", which means security and stability fixes but no
new features. Existing apps keep running, but it's no longer a good default
for new projects.


**********
Templating
**********

Most web applications respond to HTTP requests with content in HTML or other
markup languages. Instead of directly generating textual content from Python,
the concept of separation of concerns advises us to use templates. A template
engine manages a suite of template files, with a system of hierarchy and
inclusion to avoid unnecessary repetition, and is in charge of rendering
(generating) the actual content, filling the static content of the templates
with the dynamic content generated by the application.

Some general good practices apply to the part of the application passing
dynamic content to the template engine, and to the templates themselves.

- Template files should be passed only the dynamic
  content that is needed for rendering the template. Avoid
  the temptation to pass additional content "just in case":
  it is easier to add some missing variable when needed than to remove
  a likely unused variable later.

- Many template engines allow for complex statements
  or assignments in the template itself, and many
  allow some Python code to be evaluated in the
  templates. This convenience can lead to uncontrolled
  increase in complexity, and often make it harder to find bugs.

- It is often necessary to mix JavaScript templates with
  HTML templates. A sane approach to this design is to isolate
  the parts where the HTML template passes some variable content
  to the JavaScript code. If you're picking up JavaScript for this, RealJS
  teaches `JavaScript for Pythonistas <https://realjs.com/tutorials/py/>`_
  through side-by-side comparisons with the Python you already know.

Jinja
-----

`Jinja <https://jinja.palletsprojects.com/>`_ (installed as ``jinja2``) is a
very well-regarded template engine, and the one Flask uses. Django has its own
template language but can use Jinja as well.

It uses a text-based template language and can thus be used to generate any
type of markup, not just HTML. It allows customization of filters, tags,
tests, and globals, and escapes HTML automatically when you enable
``autoescape``.

A base template, :file:`templates/base.html`, defines the page layout and the
blocks that other pages fill in:

.. code-block:: html+jinja

    <!DOCTYPE html>
    <html lang="en">
    <head>
      <title>{{ title }} - My Webpage</title>
    </head>
    <body>
      <main>{% block content %}{% endblock %}</main>
      <footer>{% block footer %}&copy; 2026 you{% endblock %}</footer>
    </body>
    </html>

A page template, :file:`templates/movies.html`, extends it and fills in the
content block:

.. code-block:: html+jinja

    {% extends "base.html" %}
    {% block content %}
      <h1>{{ title }}</h1>
      <ul>
      {% for movie in movies %}
        <li>{{ movie.year }}: {{ movie.name }}</li>
      {% endfor %}
      </ul>
    {% endblock %}

Rendering it from Python takes a few lines. In Flask, ``render_template()``
does the same thing for you:

.. code-block:: python

    from jinja2 import Environment, FileSystemLoader, select_autoescape

    env = Environment(
        loader=FileSystemLoader("templates"),
        autoescape=select_autoescape(),
    )
    movies = [
        {"year": 1985, "name": "Back to the Future"},
        {"year": 1999, "name": "The Matrix"},
        {"year": 2005, "name": "The Hitchhiker's Guide to the Galaxy"},
    ]
    template = env.get_template("movies.html")
    print(template.render(title="Favorite movies", movies=movies))

Jinja is the recommended templating library for new Python web applications.

Mako
----

`Mako <https://www.makotemplates.org/>`_ is a template language that compiles
to Python for maximum performance. Its syntax lets you embed real Python in
templates, which is powerful but makes it easy to put logic where it doesn't
belong. Mako is best known today as the engine behind SQLAlchemy's
`Alembic <https://alembic.sqlalchemy.org/>`_ migration scripts.

An example template in Mako looks like:

.. code-block:: mako

    <%inherit file="base.html"/>
    <%
        rows = [[v for v in range(0,10)] for row in range(0,10)]
    %>
    <table>
        % for row in rows:
            ${makerow(row)}
        % endfor
    </table>

    <%def name="makerow(row)">
        <tr>
        % for name in row:
            <td>${name}</td>\
        % endfor
        </tr>
    </%def>

To render a very basic template, you can do the following:

.. code-block:: python

    from mako.template import Template
    print(Template("hello ${data}!").render(data="world"))

Chameleon
---------

`Chameleon <https://chameleon.readthedocs.io/>`_ implements the `Template
Attribute Language (TAL)
<https://en.wikipedia.org/wiki/Template_Attribute_Language>`_, where template
logic lives in HTML attributes, so unrendered templates are still valid HTML
that opens in a browser:

.. code-block:: html

  <ul>
    <li tal:repeat="fruit ['apple', 'banana']">${fruit.capitalize()}</li>
  </ul>

It's mostly used with Pyramid, and is rarely a first choice elsewhere.
