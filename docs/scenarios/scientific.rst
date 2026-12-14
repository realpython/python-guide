.. meta::
   :description: Python for scientific computing and data analysis: Jupyter, NumPy, pandas, Polars, SciPy, Matplotlib and more, and how to install them with uv or conda-forge.


#######################
Scientific Applications
#######################

.. image:: /_static/photos/33925223870_97e44f5629_k_d.jpg


*******
Context
*******

Python is the most widely used language for scientific computing and data
analysis. It is easy to write, and the heavy lifting happens in fast
libraries written in C, C++, Fortran, or Rust.

The core libraries are `NumPy`_ for arrays, `pandas`_ or `Polars`_ for
tables, `SciPy`_ for algorithms, and `Matplotlib`_ for plots, usually used
from a `Jupyter`_ notebook. Going into detail about these libraries is beyond the scope
of the Python guide. However, a comprehensive introduction to the scientific
Python ecosystem can be found in the `Python Scientific Lecture Notes
<https://lectures.scientific-python.org/>`_.


This page makes a recommendation first, then covers the alternatives:

- **Work in** `Jupyter`_ **notebooks** for exploration, and move code into
  modules as it stabilizes.
- **Install packages with uv,** like any other project. Use **conda-forge**
  when you need non-Python libraries such as GDAL or CUDA toolkits.
- **Start with NumPy, pandas, and Matplotlib.** Reach for Polars when your
  data outgrows pandas.


************
Installation
************

The core scientific packages all publish prebuilt wheels for Windows, macOS,
and Linux, so installing them is no harder than any other package:

.. code-block:: console

    $ uv init analysis
    $ cd analysis
    $ uv add numpy pandas matplotlib jupyterlab
    $ uv run jupyter lab

Some scientific stacks depend on large non-Python libraries, such as GDAL
for geospatial work, or compilers and GPU toolkits. The `conda-forge
<https://conda-forge.org/>`_ community channel packages those alongside
Python packages. Use it through `Miniforge
<https://conda-forge.org/download/>`_ or `pixi <https://pixi.sh/>`_, which
manages conda-forge environments per project, the way uv does for PyPI.

The `Anaconda Distribution <https://www.anaconda.com/>`_ bundles hundreds of
packages in one installer. Note that its default package channel requires a
paid license for organizations with 200 or more employees; conda-forge
doesn't.

Older guides point Windows users to Christoph Gohlke's unofficial binaries
or to Enthought Canopy. Neither is needed today: the official wheels cover
Windows.


*****
Tools
*****

Jupyter
-------

`Jupyter <https://jupyter.org/>`__ notebooks mix code, results, plots, and
formatted text in one document, which makes them the standard tool for
exploring data and sharing analyses. `JupyterLab
<https://jupyterlab.readthedocs.io/>`_ is the main interface, and VS Code,
PyCharm, and Positron open notebooks too. Real Python's `JupyterLab guide
<https://realpython.com/using-jupyterlab/>`_ is a good start.

`marimo <https://marimo.io/>`_ is a newer notebook stored as a plain Python
file, which re-runs dependent cells automatically so results never go stale,
and diffs cleanly in Git.

IPython
-------

`IPython <https://ipython.org/>`_ is the enhanced interactive shell that runs
Python inside Jupyter. It's also useful on its own in the terminal, with
"magic" commands such as ``%timeit`` for quick benchmarks.


*********
Libraries
*********

NumPy
-----

`NumPy <https://numpy.org/>`__ is the foundation of scientific Python. Its
multidimensional arrays and the functions that operate on them run in
compiled code, so an algorithm expressed as operations on whole arrays runs
far faster than a Python loop. Nearly every library on this page builds on
it. Real Python's `NumPy tutorial <https://realpython.com/numpy-tutorial/>`_
is a hands-on introduction.

SciPy
-----

`SciPy <https://scipy.org/>`__ is a library that uses NumPy for more
mathematical functions. It comes with modules for various commonly used tasks
in scientific programming, including linear algebra, integration, optimization,
ordinary differential equation solving, statistics, and signal processing.

pandas
------

`pandas <https://pandas.pydata.org/>`__ is the standard library for tabular
data. Its DataFrame, close to what you'd find in R, gives you labeled columns
of mixed types, with tools for reading files, cleaning, merging, grouping, and
time series. pandas 3.0 made copy-on-write behavior and a dedicated string
type the default, so some older examples behave differently.

Polars
------

`Polars <https://pola.rs/>`__ is a DataFrame library written in Rust. It runs
queries in parallel, and its lazy API optimizes a whole query before running
it, which makes it much faster than pandas on large data, often without
needing a cluster. Its expression-based API is different from pandas', so
moving code over takes some rewriting. Real Python compares the two in
`Polars vs pandas <https://realpython.com/polars-vs-pandas/>`_.

For SQL on local files, `DuckDB <https://duckdb.org/>`_ fills a similar niche
and works with both pandas and Polars.

Matplotlib
----------

`Matplotlib <https://matplotlib.org/>`__ is a flexible plotting library for
creating 2D and 3D plots that can also be saved as publication-quality
figures. Many examples, along with the source code to recreate them, are
available in the `Matplotlib gallery
<https://matplotlib.org/stable/gallery/>`_.

For statistical charts with less code, `seaborn
<https://seaborn.pydata.org/>`_ builds on Matplotlib. For interactive charts
in notebooks and web pages, use `Plotly <https://plotly.com/python/>`_ or
`Altair <https://altair-viz.github.io/>`_.

xarray
------

`xarray <https://docs.xarray.dev/>`_ is similar to pandas, but it is intended
for multidimensional scientific data such as climate models or satellite
images. By labelling the data with dimensions, coordinates, and attributes,
it makes complex multidimensional operations clearer and more intuitive, and
it can process data larger than memory in parallel using `Dask
<https://www.dask.org/>`_.

Numba
-----

`Numba <https://numba.pydata.org>`_ is a just-in-time compiler for numerical
Python code. Add its ``@jit`` decorator to a function full of loops over
NumPy arrays, and Numba compiles it to machine code the first time it runs.
See :doc:`/scenarios/speed` for other ways to make Python faster.

Other Libraries
---------------

`SymPy <https://www.sympy.org/>`_
  Symbolic mathematics: algebra, calculus, and equation solving with exact
  results.

`statsmodels <https://www.statsmodels.org/>`_
  Statistical models and tests, such as regressions and time series
  analysis, with R-style formulas and detailed result summaries.

`Rpy2 <https://rpy2.github.io/>`_
  Calls R functions from Python and passes data between the two.

`PsychoPy <https://psychopy.org/>`_
  Builds cognitive psychology and neuroscience experiments, handling
  stimulus presentation and data collection.

For machine learning, see :doc:`/scenarios/ml`.


********************
Sharing Your Results
********************

To turn an analysis into an interactive web app without writing any HTML,
use `Streamlit <https://streamlit.io/>`_ for data apps and dashboards, or
`Gradio <https://www.gradio.app/>`_ for demos of machine learning models.
Notebooks themselves can be published as web pages, slides, or documents with
`Quarto <https://quarto.org/>`_.
