.. meta::
   :description: Write secure Python code: avoid injection and unsafe deserialization, keep secrets out of your repository, audit dependencies, and automate the checks.


####################
Writing Secure Code
####################

.. image:: /_static/photos/33573755856_7f43d43adf_k_d.jpg

Most security problems in Python programs come from a short list of familiar
mistakes. In short:

- **Never mix untrusted data into code**, whether it's SQL, a shell command,
  HTML, or Python itself.
- **Keep secrets out of your repository.**
- **Lock your dependencies, audit them, and keep them up to date.**
- **Let tools look for the obvious problems** on every commit.

"Untrusted" means anything your program didn't create: form fields, uploaded
files, API responses, email, and the output of a language model.


**************
Untrusted Data
**************

SQL
---

Pass values as parameters, and let the database driver handle them. Never build
a query with string formatting.

**Bad**

.. code-block:: python

    db.execute(f"SELECT * FROM users WHERE name = '{name}'")

**Good**

.. code-block:: python

    db.execute("SELECT * FROM users WHERE name = ?", (name,))

With the first version, a "name" like ``' OR '1'='1`` returns every user. The
placeholder is ``?`` in :mod:`sqlite3` and ``%s`` in psycopg. ORMs such as
SQLAlchemy and Django's use parameters for you. Real Python explains `how to
prevent SQL injection <https://realpython.com/prevent-python-sql-injection/>`_
in detail.

Shell Commands
--------------

Pass a list of arguments to :func:`subprocess.run`, and avoid ``shell=True``:

**Bad**

.. code-block:: python

    subprocess.run(f"gzip {filename}", shell=True)

**Good**

.. code-block:: python

    subprocess.run(["gzip", "--", filename], check=True)

In the first version, a file called ``x; rm -rf ~`` is a disaster. Where the
program supports it, ``--`` marks the end of the options, so a file name that
starts with a dash isn't mistaken for one.

File Paths
----------

A user who can choose a file name can also choose ``../../etc/passwd``. Resolve
the path, then check that it's still inside the directory you meant:

.. code-block:: python

    from pathlib import Path

    UPLOADS = Path("uploads").resolve()

    def upload_path(name):
        path = (UPLOADS / name).resolve()
        if not path.is_relative_to(UPLOADS):
            raise ValueError(f"Invalid file name: {name!r}")
        return path

For new uploads, it's simpler to ignore the name you were given and make up
your own.

Loading Data
------------

Some ways of loading data can run code:

- :mod:`pickle` executes instructions stored in the file. Use JSON for
  anything that crosses a trust boundary. See
  :doc:`/scenarios/serialization`.
- PyYAML needs ``yaml.safe_load()``, not ``yaml.unsafe_load()``.
- ``eval()`` and ``exec()`` can't be made safe by filtering the input. To read
  a Python literal such as a list or a dictionary, use
  :func:`ast.literal_eval`, and limit the size of the input.
- XML has its own problems. See :ref:`xml-untrusted-ref`.

HTML
----

Text from a user that ends up in a web page can contain a script. Render pages
with a template engine that escapes values automatically, as Django templates
and Flask's Jinja setup do, and be suspicious of every ``|safe`` filter. See
:doc:`/scenarios/web`.


*******
Secrets
*******

Passwords, API keys, and tokens don't belong in your code. Git remembers them
forever, even after you delete the line. Read them from the environment:

.. code-block:: python

    import os

    API_KEY = os.environ["PAYMENT_API_KEY"]

``os.environ["..."]`` fails right away when the variable is missing, which is
better than finding out at the first payment. During development, keep the
values in a ``.env`` file that's listed in your ``.gitignore``. ``uv run
--env-file .env`` loads it. In production, use the secrets manager of your
hosting platform.

If a secret does end up in a repository, replace it. Removing the commit isn't
enough, because someone may already have copied it.

To generate tokens, use :mod:`secrets` and never :mod:`random`. To store
passwords, use a password hash such as Argon2. Both are covered in
:doc:`/scenarios/crypto`.


************
Dependencies
************

Every package you install runs with your permissions, and attackers do publish
malicious ones.

- **Commit a lockfile**, so that every install uses the versions you tested.
  uv's lockfile records a hash of each file too. See :doc:`/dev/virtualenvs`.
- **Check the name before you install.** Attackers register misspellings of
  popular packages. AI assistants also invent package names that someone else
  can then claim.
- **Wait a few days before you adopt a new release.** Malicious versions are
  often found and removed quickly. uv can enforce a waiting period:

  .. code-block:: toml

      [tool.uv]
      exclude-newer = "1 week"

  When you need an urgent security fix, make an exception for that package
  with ``exclude-newer-package``.

- **Audit what you have.** `pip-audit <https://pypi.org/project/pip-audit/>`_
  compares your packages with a database of known vulnerabilities. With uv,
  export the lockfile and check that:

  .. code-block:: console

      $ uv export --no-emit-project -o audit.txt
      $ uvx pip-audit -r audit.txt --disable-pip

  uv also has a built-in ``uv audit`` command that reads the lockfile directly.
  It's still marked experimental.

- **Get updates automatically.** Dependabot and Renovate open a pull request
  when a new version comes out.

If you publish packages yourself, use Trusted Publishing instead of a stored
token. See :doc:`/shipping/packaging`. Real Python's guide to `supply chain
security <https://realpython.com/python-supply-chain-security/>`_ covers all of
this in more depth.


****************
Automated Checks
****************

:ref:`Ruff <ruff-ref>` includes the security rules of `Bandit
<https://bandit.readthedocs.io/>`_, which find things like ``shell=True``,
hard-coded passwords, and weak hashes. Turn them on in ``pyproject.toml``:

.. code-block:: toml

    [tool.ruff.lint]
    extend-select = ["S"]

    [tool.ruff.lint.per-file-ignores]
    "tests/**" = ["S101"]

The second table allows ``assert`` in your tests, which the rules otherwise
flag. Run this in :doc:`CI </scenarios/ci>` along with your dependency audit.

These tools find patterns, not design mistakes. They can't tell you that a page
forgot to check who's logged in.


******************
Before You Go Live
******************

- Run a :doc:`supported version of Python </starting/which-python>`. Versions
  past their end of life get no security fixes.
- Turn off debug mode. Flask's debugger lets anyone who can reach it run code,
  and Django's error pages reveal your settings.
- Set a timeout on every network request. Requests waits forever by default.
- Don't show tracebacks to users, and don't write passwords or tokens to your
  logs.
- Run your application as an unprivileged user. See :doc:`/shipping/docker`.
- For a web application, work through the `OWASP Top Ten
  <https://owasp.org/www-project-top-ten/>`_. Django users should run ``python
  manage.py check --deploy``.
