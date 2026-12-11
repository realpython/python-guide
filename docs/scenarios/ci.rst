.. meta::
   :description: Set up continuous integration for Python projects with GitHub Actions and uv: run your tests and linters on every push and pull request.


######################
Continuous Integration
######################

.. image:: /_static/photos/33907150594_9abba7ad0a_k_d.jpg

.. note::
    For advice on writing your tests, see :doc:`/writing/tests`.


****
Why?
****

Martin Fowler, who first wrote about `Continuous Integration <https://martinfowler.com/articles/continuousIntegration.html>`_
(short: CI) together with Kent Beck, describes CI as follows:

    Continuous Integration is a software development practice where members of
    a team integrate their work frequently, usually each person integrates at
    least daily - leading to multiple integrations per day. Each integration is
    verified by an automated build (including test) to detect integration errors
    as quickly as possible. Many teams find that this approach leads to
    significantly reduced integration problems and allows a team to develop
    cohesive software more rapidly.

In practice, for a Python project, CI means: every time someone pushes a
commit or opens a pull request, a fresh machine checks out the code,
installs it, and runs your linters and tests. If anything fails, you find out
before the change is merged, not after it ships.


**************
GitHub Actions
**************

If your code lives on GitHub, use `GitHub Actions
<https://docs.github.com/en/actions>`_. It's built in, free for public
repositories, and comes with a generous free allowance for private ones.
There's nothing to sign up for: add a workflow file to your repository and it
runs.

A workflow is a YAML file in :file:`.github/workflows/`. Here's one for a
project managed with :ref:`uv <virtualenvironments-ref>` that lints the code
once and runs the test suite on three Python versions:

.. code-block:: yaml

    # .github/workflows/ci.yml
    name: CI

    on:
      push:
        branches: [main]
      pull_request:

    permissions:
      contents: read

    jobs:
      lint:
        runs-on: ubuntu-latest
        steps:
          - uses: actions/checkout@v7
          - uses: astral-sh/setup-uv@v10.4.0
          - run: uv run ruff check .
          - run: uv run ruff format --check .

      test:
        runs-on: ubuntu-latest
        strategy:
          matrix:
            python-version: ["3.13", "3.14", "3.15"]
        steps:
          - uses: actions/checkout@v7
          - uses: astral-sh/setup-uv@v10.4.0
            with:
              python-version: ${{ matrix.python-version }}
              enable-cache: true
          - run: uv sync --locked
          - run: uv run pytest

What each part does:

``on``
  Run on every push to ``main`` and on every pull request.

``permissions``
  Give the workflow read-only access to the repository. Start from the
  minimum and add permissions only when a job needs them.

``strategy.matrix``
  Run the ``test`` job once per Python version, in parallel. Test the oldest
  version you support and the newest; add more operating systems with a
  second matrix key such as ``os: [ubuntu-latest, windows-latest,
  macos-latest]``.

``astral-sh/setup-uv``
  Installs uv, and the requested Python if it's set. ``enable-cache`` keeps
  downloaded packages between runs, which makes repeat runs much faster.

``uv sync --locked``
  Installs exactly what's in ``uv.lock``, and fails if the lockfile is out of
  date with ``pyproject.toml``, so a forgotten ``uv lock`` doesn't slip
  through.

The version numbers after the ``@`` will move on. Check each action's page for
its latest release, and let `Dependabot
<https://docs.github.com/en/code-security/dependabot/working-with-dependabot/keeping-your-actions-up-to-date-with-dependabot>`_
or a similar tool keep them current. For extra safety against a compromised
action, pin each one to a full commit SHA instead of a tag.

The workflow's results show up as checks on every pull request. In your
repository's branch protection settings, you can require them to pass before
anything is merged.

If your project doesn't use uv, use `actions/setup-python
<https://github.com/actions/setup-python>`_ to install Python and run ``pip``
directly; the shape of the workflow stays the same.

For a step-by-step introduction, including publishing to PyPI from a
workflow, see Real Python's guide to
`continuous integration with GitHub Actions <https://realpython.com/github-actions-python/>`_.


*****************
Other CI Services
*****************

Every other hosted CI service follows the same idea: a configuration file in
your repository that lists the steps, and a fresh machine that runs them on
each push. The commands from the workflow above (``uv sync``,
``uv run pytest``) work unchanged in all of them.

`GitLab CI/CD <https://docs.gitlab.com/ci/>`_
  Built into GitLab, configured with a :file:`.gitlab-ci.yml` file. Use it if
  your code is on GitLab.

`Azure Pipelines <https://learn.microsoft.com/en-us/azure/devops/pipelines/>`_ and `CircleCI <https://circleci.com/>`_
  Hosted services that work with GitHub and other code hosts.

`Jenkins <https://www.jenkins.io/>`_
  The long-standing self-hosted CI server. Choose it when builds must run on
  your own infrastructure.

`Buildbot <https://docs.buildbot.net/current/>`_
  A self-hosted CI framework written in Python and configured in Python.
  CPython's own buildbots run on it.

Older guides recommend Travis CI. It ended its unlimited free plan for open
source projects in 2020, and most Python projects have since moved to GitHub
Actions.


************************************
Testing Several Environments Locally
************************************

CI is the place to test every supported Python version and operating system,
but it helps to reproduce a failing combination on your own machine.
`tox <https://tox.wiki/>`_ and `nox <https://nox.thea.codes/>`_ define those
environments once and run them anywhere, locally or in CI. See
:doc:`/writing/tests` for more. For a quick check of a single version, uv is
enough:

.. code-block:: console

    $ uv run --python 3.13 pytest
