.. meta::
   :description: Choose a Python GUI toolkit for desktop applications: Tkinter, PySide6 and PyQt, wxPython, Kivy, Toga, browser-based options like NiceGUI and Flet, and Textual for terminal apps.


################
GUI Applications
################

.. image:: /_static/photos/33907143624_cd621b535c_k_d.jpg

This page makes a recommendation first, then covers the alternatives:

- **For a small tool or a first GUI, use** :ref:`Tkinter <gui-tk-ref>`. It
  comes with Python, so there's nothing to install.
- **For a full desktop application, use** :ref:`PySide6 <gui-qt-ref>`, the
  official Python bindings for Qt.
- **If it can live in a terminal, consider** :ref:`Textual
  <gui-textual-ref>`.

To ship the finished app to users who don't have Python, see
:doc:`/shipping/freezing`.


.. _gui-tk-ref:

*******
Tkinter
*******

Tkinter is a thin object-oriented layer on top of Tcl/Tk. **It has the
advantage of being included with the Python standard library, making it the
most convenient and compatible toolkit to program with.** Its themed widgets,
in the ``tkinter.ttk`` module, use the native look on Windows and macOS.

.. code-block:: python

    import tkinter as tk
    from tkinter import ttk

    root = tk.Tk()
    root.title("Hello")
    ttk.Label(root, text="Hello, World!").pack(padx=20, pady=10)
    ttk.Button(root, text="Quit", command=root.destroy).pack(pady=10)
    root.mainloop()

Some Linux distributions package Tkinter separately from Python, for example
as ``python3-tk`` on Debian and Ubuntu. Python installed with uv includes it.

There's a good multi-language Tk tutorial with Python examples at `TkDocs
<https://tkdocs.com/tutorial/index.html>`_, and the `tkinter documentation
<https://docs.python.org/3/library/tkinter.html>`_ covers the API. Real
Python's `Tkinter tutorial <https://realpython.com/python-gui-tkinter/>`_
walks through building complete apps step by step. `CustomTkinter
<https://customtkinter.tomschimansky.com/>`_ adds modern-looking widgets with
light and dark modes.

Tkinter is the recommended toolkit for small tools and for learning.


.. _gui-qt-ref:

***************
PySide and PyQt
***************

`Qt <https://www.qt.io/>`_ is a cross-platform application framework, and
the most complete toolkit you can use from Python: widgets, a visual
designer, charts, multimedia, web views, and a declarative UI language
called QML. Qt apps run on Windows, macOS, and Linux.

There are two sets of Python bindings, with nearly identical APIs:

`PySide6 <https://doc.qt.io/qtforpython-6/>`_
  The official bindings from The Qt Company, licensed under the LGPL, which
  lets you ship closed-source applications.

`PyQt6 <https://www.riverbankcomputing.com/software/pyqt/>`_
  The older bindings from Riverbank Computing, licensed under the GPL or a
  commercial license. If your software isn't GPL-compatible, you need to
  buy the commercial license.

.. code-block:: console

    $ pip install pyside6

The number in the package name is the Qt version: ``PySide6`` and ``PyQt6``
are for Qt 6. Use those for new projects; ``PySide2`` and ``PyQt5`` are for
Qt 5, which is no longer supported. Real Python's `PyQt calculator course
<https://realpython.com/courses/build-gui-calculator-pyqt/>`_ applies to
PySide6 with minor changes.

PySide6 is the recommended toolkit for full desktop applications.


**************
Other Toolkits
**************

`wxPython <https://wxpython.org/>`_
  Bindings for wxWidgets, a C++ toolkit that uses each platform's native
  widgets, so apps look at home everywhere. Mature and actively maintained.

`PyGObject <https://pygobject.gnome.org/>`_
  Bindings for GTK and the GNOME platform. The natural choice for apps that
  target the Linux desktop. The old PyGTK bindings are long dead; PyGObject
  replaces them.

`Kivy <https://kivy.org/>`_
  An OpenGL-based toolkit with its own look, built for touch, which also
  runs on Android and iOS. A good fit for games, kiosks, and custom
  interfaces.

.. _gui-toga-ref:

`Toga <https://toga.readthedocs.io/>`_
  BeeWare's toolkit, which wraps native widgets on macOS, Windows, Linux,
  Android, and iOS behind one Python API. Pairs with `Briefcase
  <https://briefcase.readthedocs.io/>`_ for packaging.

`Dear PyGui <https://dearpygui.readthedocs.io/>`_
  A fast, GPU-rendered toolkit, popular for tools, dashboards, and
  visualizations rather than conventional apps.

`PyObjC <https://pyobjc.readthedocs.io/>`_
  Direct bindings to Apple's Cocoa frameworks. macOS only, so don't pick it
  for a cross-platform application.

`PySimpleGUI <https://pypi.org/project/PySimpleGUI/>`_ and `FreeSimpleGUI <https://freesimplegui.readthedocs.io/>`_
  Wrappers that make simple forms and windows very short to write.
  PySimpleGUI's license has changed more than once since 2024, so check it
  before you adopt it. FreeSimpleGUI is a community fork under the LGPL.

Older guides also recommend Camelot and Pyjs Desktop. Neither has been
maintained in a decade.


****************************
Using Web Technology for UIs
****************************

Many apps that used to be desktop GUIs are now built with HTML, rendered
either in a browser or in a desktop window. Several libraries let you do that
in Python alone:

`NiceGUI <https://nicegui.io/>`_
  Builds a web UI from Python code, served locally or on a server, with
  live updates and a rich set of components.

`Flet <https://flet.dev/>`_
  Builds apps with Flutter widgets from Python, for desktop, web, and
  mobile.

`pywebview <https://pywebview.flowrl.com/>`_
  Shows your own HTML, CSS and JavaScript front end in a native desktop
  window, with a bridge to Python.

For data apps and dashboards, see also Streamlit and Gradio on the
:doc:`/scenarios/scientific` page.


.. _gui-textual-ref:

************
Terminal UIs
************

`Textual <https://textual.textualize.io/>`_ builds full interactive
applications that run in a terminal, with widgets, mouse support, and CSS
styling. Terminal apps work over SSH and need no packaging for each desktop
platform, which makes Textual a strong choice for developer tools. The same
app can also be served in a web browser.
