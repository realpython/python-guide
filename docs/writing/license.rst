.. meta::
   :description: Choose an open source license for your Python project, from permissive licenses like MIT and Apache to copyleft licenses like the GPL.



##################
Choosing a License
##################

.. image:: /_static/photos/33907149294_82d7535a6c_k_d.jpg

Your source publication *needs* a license. In the US, unless a license is
specified, users have no legal right to download, modify, or distribute the product.
Furthermore, people can't contribute to your code unless you tell them what
rules to play by.

Choosing a license is complicated, so here's a short version:

- **If you want as many people as possible to use your code, choose the**
  `MIT License <https://choosealicense.com/licenses/mit/>`_. It's short,
  permissive, and very common for Python packages.
- **If patents are a concern, choose** `Apache 2.0
  <https://choosealicense.com/licenses/apache-2.0/>`_. It's also permissive, and
  adds an explicit patent grant.
- **If changes must stay open source too, choose the** `GPLv3
  <https://choosealicense.com/licenses/gpl-3.0/>`_, or the `AGPLv3
  <https://choosealicense.com/licenses/agpl-3.0/>`_ if that should include
  people who run modified versions as a network service.

If you work for a company, ask who owns the code before you publish it. And if
your project belongs to an existing community, use the license that community
uses.


*******************
Kinds of Licenses
*******************

There are plenty of `open source licenses <https://opensource.org/licenses>`_
available to choose from. In general, they fall into one of two categories:

1. licenses that focus more on the user's freedom to do with the
   software as they please (these are the more permissive open
   source licenses such as the MIT, BSD, and Apache)

2. licenses that focus more on making sure that the code itself —
   including any changes made to it and distributed along with it —
   always remains free (these are the less permissive free software
   licenses such as the GPL and LGPL)

The latter are less permissive in the sense that they don't permit
someone to add code to the software and distribute it without also
including the source code for their changes.

**More Permissive**

- MIT, BSD, and ISC
- Apache 2.0
- PSFL (Python Software Foundation License), for contributing to Python itself

**Less Permissive**

- MPL 2.0 and LGPL, which apply to the library but not to the program that
  uses it
- GPLv2 and GPLv3
- AGPLv3

To compare them, use the `license chooser <https://choosealicense.com/>`_. A good
overview of what one can, cannot, and must do under each license can be found at
`tl;drLegal <https://www.tldrlegal.com/>`_. Don't write your own license: nobody
will know what it means, and many companies won't touch it.


*************************************
Adding the License to Your Project
*************************************

1. Put the full text in a file called ``LICENSE`` at the root of your repository.

2. Name it in ``pyproject.toml``, using its `SPDX identifier
   <https://spdx.org/licenses/>`_:

   .. code-block:: toml

       [project]
       license = "MIT"
       license-files = ["LICENSE"]

Older projects write ``license = {text = "MIT"}`` or use a "License ::"
classifier. Both are deprecated in favor of the form above.
