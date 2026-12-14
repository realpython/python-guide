.. meta::
   :description: Work with databases in Python: the DB-API and drivers like psycopg, SQLAlchemy and Alembic, the Django ORM, SQLModel, async drivers, and lighter options like peewee.


#########
Databases
#########

.. image:: /_static/photos/33907152464_a99fdcc8de_k_d.jpg

This page makes a recommendation first, then covers the alternatives:

- **Inside a Django project, use** the :ref:`Django ORM <django-orm-ref>`.
- **Everywhere else, use** :ref:`SQLAlchemy <sqlalchemy-ref>`, with
  `Alembic <https://alembic.sqlalchemy.org/>`_ for schema migrations.
- **For PostgreSQL, the driver underneath is** `psycopg
  <https://www.psycopg.org/psycopg3/>`_ (version 3).


******
DB-API
******

The Python Database API (DB-API) defines a standard interface for Python
database access modules. It's documented in :pep:`249`. Nearly all Python
database drivers conform to it, so connecting, running a query, and fetching
rows look the same whichever database you use:

.. code-block:: python

    import sqlite3

    with sqlite3.connect("movies.db") as conn:
        rows = conn.execute(
            "SELECT title FROM movies WHERE year > ?", (1999,)
        ).fetchall()

Always pass values as parameters like ``(1999,)`` above, never by building
the SQL string yourself, so the driver can escape them and protect you from
SQL injection.

Common drivers:

- `sqlite3 <https://docs.python.org/3/library/sqlite3.html>`_ comes with
  Python and needs no server, which makes it ideal for small applications,
  tests, and local tools.
- `psycopg <https://www.psycopg.org/psycopg3/>`_ for PostgreSQL. Version 3 is
  installed as ``psycopg``, and supports both sync and ``async`` code. Older
  code uses ``psycopg2``, which is still maintained but gets no new features.
- `PyMySQL <https://pymysql.readthedocs.io/>`_ or `mysqlclient
  <https://github.com/PyMySQL/mysqlclient>`_ for MySQL and MariaDB.
- `python-oracledb <https://python-oracledb.readthedocs.io/>`_ for Oracle.
- `DuckDB <https://duckdb.org/docs/stable/clients/python/overview>`_ for
  analytical queries on local files, such as CSV and Parquet, without a
  server.

Most applications use one of these through an ORM or query builder rather
than directly.


.. _sqlalchemy-ref:

**********
SQLAlchemy
**********

`SQLAlchemy <https://www.sqlalchemy.org/>`_ is the most widely used database
toolkit for Python. It has two layers: *Core*, a SQL expression language for
writing database-agnostic queries in Python, and an *ORM* that maps classes
to tables. You can use either one, or both in the same project.

SQLAlchemy 2.0 brought a new, type-annotated style for models and queries,
so many older tutorials no longer match the current API:

.. code-block:: python

    from sqlalchemy import create_engine, select
    from sqlalchemy.orm import (
        DeclarativeBase, Mapped, Session, mapped_column,
    )


    class Base(DeclarativeBase):
        pass


    class Movie(Base):
        __tablename__ = "movies"
        id: Mapped[int] = mapped_column(primary_key=True)
        title: Mapped[str]
        year: Mapped[int]


    engine = create_engine("sqlite:///movies.db")
    Base.metadata.create_all(engine)

    with Session(engine) as session:
        query = select(Movie).where(Movie.year > 1999)
        for movie in session.scalars(query):
            print(movie.title)

SQLAlchemy supports ``async`` code too, through drivers such as psycopg or
`asyncpg <https://magicstack.github.io/asyncpg/>`_. Use `Alembic
<https://alembic.sqlalchemy.org/>`_, from the same authors, to generate and
apply schema migrations.

Real Python's `guide to SQLite and SQLAlchemy
<https://realpython.com/python-sqlite-sqlalchemy/>`_ shows both in action.

SQLAlchemy is the recommended database library for Python applications
outside Django.


********
SQLModel
********

`SQLModel <https://sqlmodel.tiangolo.com/>`_ is a thin layer on top of
SQLAlchemy by the author of FastAPI. Each model is both a SQLAlchemy table
and a Pydantic model, so in a FastAPI app the same class can define the
table, validate request data, and shape the response. Anything SQLModel
doesn't cover, you do with SQLAlchemy directly.


.. _django-orm-ref:

**********
Django ORM
**********

The Django ORM is the interface used by `Django
<https://www.djangoproject.com>`_ to provide database access.

It's based on the idea of `models
<https://docs.djangoproject.com/en/stable/topics/db/models/>`_, an
abstraction that makes it easier to manipulate data in Python.

The basics:

- Each model is a Python class that subclasses
  ``django.db.models.Model``.
- Each attribute of the model represents a database field.
- Django gives you an automatically-generated database-access API; see
  `Making queries
  <https://docs.djangoproject.com/en/stable/topics/db/queries/>`__.
- Django generates and applies schema migrations for you with
  ``makemigrations`` and ``migrate``.

It's tied to Django, so it's the obvious choice inside a Django project and
rarely used outside one.


***************
Other Libraries
***************

`peewee <https://docs.peewee-orm.com/>`_
  A small, expressive ORM for SQLite, MySQL, and PostgreSQL, with a model
  layer similar to Django's. A good fit for scripts and small applications
  where SQLAlchemy feels like too much.

`PugSQL <https://pugsql.org>`_
  An "anti-ORM": you write SQL in files and PugSQL turns each query into a
  Python function.

`PonyORM <https://ponyorm.org/>`_
  Writes queries as Python generator expressions, which it translates to
  SQL.

`Tortoise ORM <https://tortoise.github.io/>`_ and `Piccolo <https://piccolo-orm.com/>`_
  ORMs designed for ``async`` code from the start.

Older guides also recommend Records and SQLObject. Records hasn't had a
release since 2024, and SQLObject has few users today. Use SQLAlchemy
instead.


*******************
Non-Relational Data
*******************

For MongoDB, use `PyMongo <https://pymongo.readthedocs.io/>`_, which includes
an ``async`` API. The separate Motor driver is deprecated in its favor. For
Redis, use `redis-py <https://redis.readthedocs.io/>`_, which also has an
``async`` client.
