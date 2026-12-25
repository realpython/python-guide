.. meta::
   :description: Publish an open source Python project: create a GitHub repository, add the essential files, and grow the project over time.

.. _publishing-your-code-ref:


####################
Publishing Your Code
####################

A healthy open source project needs a place to publish its code and project
management stuff so other developers can collaborate with you. This lets your
users gain a better understanding of your code, keep up with new developments,
report bugs, and contribute code.

This development web site should include the source code history itself, a bug
tracker, a patch submission (aka "Pull Request") queue, and possibly additional
developer-oriented documentation.

There are several free open source project hosting sites (aka "forges"). These
include GitHub, GitLab, Codeberg, and Bitbucket. GitHub is currently the best.
Use GitHub.

This page is about sharing the source code. To let people install your project
with ``pip`` or ``uv``, see :doc:`/shipping/packaging`.


*********************************
Creating a Project Repo on GitHub
*********************************

To publish your Python project on GitHub:

1. Create a GitHub account if you don't already have one, and turn on two-factor
   authentication.

2. Create a new repo for your project.

   1. Click on the "+" menu in the upper right of the page and choose "New repository".

   2. Name it after your project and give it a description that says what it does.

   3. If you don't have an existing project repo, choose the settings to add a
      README, ``.gitignore``, and license. Use the Python ``.gitignore`` option.

3. On the newly created repo page, click the gear icon next to "About" and add
   topics such as "python", so people can find it.

4. Include a link to your new GitHub repo in the ``[project.urls]`` table of your
   ``pyproject.toml``, so people who just have the project distribution know
   where to find it.

If this is a brand new repo, clone it to your local machine and start working:

.. code-block:: console

    $ git clone https://github.com/<username>/<projectname>

Or, if you already have a project Git repo, add your new GitHub repo as a remote
and push your branch and tags:

.. code-block:: console

    $ cd <projectname>
    $ git remote add origin https://github.com/<username>/<projectname>
    $ git push -u origin main
    $ git push --tags

Before the first push, make sure that no passwords or API keys are in the
history. See :doc:`/writing/security`.


****************
What to Include
****************

A visitor decides in a minute or so whether your project is worth their time.
Help them:

``README.md``
  Say what the project does in the first sentence. Then show how to install it
  and a short example that works when it's pasted.

``LICENSE``
  Without one, nobody may legally use your code. See :doc:`/writing/license`.

``CHANGELOG.md``
  List what changed in each version, in words that users understand. `Keep a
  Changelog <https://keepachangelog.com/>`_ is a good format.

``CONTRIBUTING.md``
  Explain how to set up the project, run the tests, and propose a change. GitHub
  shows a link to it when someone opens an issue or a pull request.

``SECURITY.md``
  Tell people how to report a vulnerability in private.

See :doc:`/writing/structure` for how to lay out the code itself.


*********
Releases
*********

Run your tests on every pull request with :doc:`continuous integration
</scenarios/ci>`, so you can merge with confidence. When you're ready to release:

1. Pick a version number. With `semantic versioning <https://semver.org/>`_, a
   change that breaks existing code raises the first number, a new feature the
   second, and a bug fix the third.
2. Update the changelog.
3. Tag the commit and create a GitHub release from the tag.
4. Let CI build the package and publish it to PyPI. :doc:`/shipping/packaging`
   shows how to do that without storing a password.


***********************
When Your Project Grows
***********************

Popularity brings more issues than you can answer. It's fine to say no, to close
issues that don't fit the project, and to write down what you will and won't
support. When someone contributes regularly, invite them to help maintain the
project before you're tired of doing it alone.

For more information about managing an open source software project, see the book
`Producing Open Source Software <https://producingoss.com/>`_ and GitHub's
`Open Source Guides <https://opensource.guide/>`_. For scientific packages,
`pyOpenSci <https://www.pyopensci.org/>`_ offers peer review and advice.
