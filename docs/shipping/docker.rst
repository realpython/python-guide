.. meta::
   :description: Package a Python application in a Docker container: a small, fast, reproducible Dockerfile with uv, plus .dockerignore and production tips.


#######################
Containers with Docker
#######################

.. image:: /_static/photos/33907150054_5ee79e8940_k_d.jpg

A container bundles your application with everything it needs to run: the
Python interpreter, your dependencies, and the operating system libraries
underneath. The same image runs on your laptop, in CI, and on any server or
cloud platform that runs containers. That makes `Docker <https://www.docker.com/>`_
images the most common way to deploy Python web applications, APIs and
background workers today.

Containers are the right tool for **services you deploy**. For a library,
:doc:`publish a package </shipping/publishing>` instead. For a desktop or
command line tool that people install themselves, see :doc:`/shipping/freezing`.


*****************
A Good Dockerfile
*****************

Here's a Dockerfile for a project managed with :ref:`uv
<virtualenvironments-ref>`, with a ``pyproject.toml`` and ``uv.lock``. It
uses two stages: the first installs everything, the second copies only the
result into a clean image.

.. code-block:: docker

    # syntax=docker/dockerfile:1

    # ---- build stage ----
    FROM python:3.15-slim AS builder
    COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

    ENV UV_COMPILE_BYTECODE=1 \
        UV_LINK_MODE=copy \
        UV_PYTHON_DOWNLOADS=0

    WORKDIR /app

    # Install dependencies first, in their own cached layer.
    RUN --mount=type=cache,target=/root/.cache/uv \
        --mount=type=bind,source=uv.lock,target=uv.lock \
        --mount=type=bind,source=pyproject.toml,target=pyproject.toml \
        uv sync --frozen --no-install-project --no-dev --no-editable

    # Then install the project itself.
    COPY . /app
    RUN --mount=type=cache,target=/root/.cache/uv \
        uv sync --locked --no-dev --no-editable

    # ---- runtime stage ----
    FROM python:3.15-slim

    RUN useradd --create-home app
    COPY --from=builder --chown=app:app /app/.venv /app/.venv

    ENV PATH="/app/.venv/bin:$PATH" \
        PYTHONUNBUFFERED=1

    USER app
    WORKDIR /app
    CMD ["myapp"]

Why it's built this way:

**Dependencies before code.**
  Docker caches each step and reuses it until its inputs change. Installing
  dependencies from ``uv.lock`` *before* copying your source means editing
  your code doesn't trigger a full reinstall; only changing dependencies
  does. The cache mount keeps uv's download cache between builds too.

**The lockfile decides.**
  ``--locked`` fails the build if ``uv.lock`` is out of date, and ``--no-dev``
  leaves out test and lint tools. The image contains exactly what you tested.

**Two stages.**
  The runtime image gets only the virtual environment, not uv, the build
  cache or your source tree. ``--no-editable`` installs your project into
  the environment so it works without the source.

**A slim base image.**
  ``python:3.x-slim`` is Debian with Python and little else, which keeps
  images small while staying compatible with the prebuilt wheels on PyPI.
  Alpine-based images are smaller still, but packages with C extensions may
  need compiling there, which can make builds slow or fail. Start with
  ``slim``.

**Not root.**
  The app runs as an unprivileged ``app`` user, which limits the damage if
  it's ever compromised.

**Unbuffered output.**
  ``PYTHONUNBUFFERED=1`` makes ``print`` and log output show up immediately
  in ``docker logs`` instead of sitting in a buffer.

Replace ``myapp`` with the command your project defines in
``[project.scripts]``, or with whatever starts your server, for example
``["uvicorn", "myapp.main:app", "--host", "0.0.0.0", "--port", "8000"]``.
Pin the uv image to a specific version instead of ``latest`` once things
work, so builds stay reproducible.

If you don't use uv, the same shape works with pip: copy and install
``requirements.txt`` first, then copy your code.


**************
.dockerignore
**************

``COPY . /app`` copies everything in your project directory into the image.
Keep out what doesn't belong there, especially your local virtual
environment and anything secret, with a ``.dockerignore`` file next to the
Dockerfile:

::

    .venv/
    __pycache__/
    *.py[cod]
    .git/
    .env
    .pytest_cache/
    .ruff_cache/
    dist/

Never bake passwords or API keys into an image. Pass them in at runtime as
environment variables or through your platform's secrets mechanism.


*********************
Building and Running
*********************

.. code-block:: console

    $ docker build -t myapp .
    $ docker run --rm -p 8000:8000 myapp

For local development with a database or cache alongside your app, describe
the services in a ``compose.yaml`` file and start them all with
``docker compose up``. See the `Docker Compose documentation
<https://docs.docker.com/compose/>`_.

Run your tests in CI against the same image you deploy, or at least the same
base image, so "works on my machine" means "works in production".

For more ways to use Docker with Python, from trying out new Python releases
to running your CI in containers, see Real Python's
`Docker tutorials <https://realpython.com/tutorials/docker/>`_.

Further Reading
---------------

- `uv's Docker integration guide <https://docs.astral.sh/uv/guides/integration/docker/>`_
- `The official Python images on Docker Hub <https://hub.docker.com/_/python>`_
- `Dockerfile best practices <https://docs.docker.com/build/building/best-practices/>`_
