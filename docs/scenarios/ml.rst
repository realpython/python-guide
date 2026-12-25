.. meta::
   :description: Python libraries for machine learning: scikit-learn, PyTorch, JAX and Keras, gradient boosting, and Hugging Face Transformers, with a worked example.



################
Machine Learning
################

.. image:: /_static/photos/34018729885_002ced9b54_k_d.jpg

Python has a vast number of libraries for data analysis, statistics, and
machine learning itself, making it the language of choice for most data
scientists and machine learning engineers.

This page makes a recommendation first, then covers the alternatives:

- **For classic machine learning on tabular data, use**
  :ref:`scikit-learn <ml-sklearn-ref>`.
- **For deep learning, use** :ref:`PyTorch <ml-pytorch-ref>`.
- **To use a pretrained model, start with** :ref:`Hugging Face Transformers
  <ml-transformers-ref>`.

All of them build on the scientific Python stack, NumPy, pandas, and
Matplotlib, usually used from Jupyter notebooks. See
:doc:`/scenarios/scientific` for those and for how to install them. To build an
application on top of a hosted language model, see :doc:`/scenarios/llm`.


.. _ml-sklearn-ref:

************
scikit-learn
************

`scikit-learn <https://scikit-learn.org/>`_ is a free and open source machine
learning library for Python. It offers consistent, well-documented
implementations of algorithms like linear and logistic regression, decision
trees, random forests, support vector machines, and k-means clustering, along
with tools for preprocessing, model selection, and evaluation. It also has a
few sample datasets which can be directly used for training and testing.

Every model has the same ``fit()`` and ``predict()`` interface, so trying a
different algorithm is usually a one-line change.

.. code-block:: console

    $ uv add scikit-learn

Example
-------

For this example, we train a simple classifier on the `Iris dataset
<https://en.wikipedia.org/wiki/Iris_flower_data_set>`_, which comes bundled
with scikit-learn.

The dataset takes four features of flowers: sepal length, sepal width, petal
length, and petal width, and classifies them into three flower species
(labels): setosa, versicolor, or virginica.

We split the data into a training set and a test set, train a decision tree
on the first, and measure its accuracy on the second:

.. code-block:: python

    from sklearn.datasets import load_iris
    from sklearn.metrics import accuracy_score
    from sklearn.model_selection import train_test_split
    from sklearn.tree import DecisionTreeClassifier

    X, y = load_iris(return_X_y=True)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = DecisionTreeClassifier(random_state=42)
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)

    print(f"Accuracy: {accuracy_score(y_test, predictions):.0%}")

Running the above code gives:

.. code-block:: text

    Accuracy: 100%

Iris is an easy dataset, so a perfect score is common. On real data, use
cross-validation with ``cross_val_score()`` to get a more reliable estimate.

More on scikit-learn can be read in the `user guide
<https://scikit-learn.org/stable/user_guide.html>`_.

scikit-learn is the recommended library for classic machine learning.


Gradient Boosting
-----------------

On tabular data, such as rows from a database or a spreadsheet, gradient
boosted trees often beat both simpler models and neural networks. `XGBoost
<https://xgboost.readthedocs.io/>`_ and `LightGBM
<https://lightgbm.readthedocs.io/>`_ are the most used implementations, and
both work as scikit-learn estimators.


*************
Deep Learning
*************

.. _ml-pytorch-ref:

PyTorch
-------

`PyTorch <https://pytorch.org/>`_ is the most widely used deep learning
framework, in research and increasingly in production. You define models as
Python classes and run them eagerly, which makes them easy to debug, and it
runs on CPUs and on NVIDIA, AMD, and Apple GPUs. Most new models and papers
publish PyTorch code first.

To get a build for your GPU, follow the install selector on the PyTorch
site, which gives you the right package index for ``pip`` or ``uv``.

PyTorch is the recommended framework for deep learning.

Other Frameworks
----------------

`JAX <https://docs.jax.dev/>`_
  Google's library for NumPy-style code that is compiled, automatically
  differentiated, and run on GPUs and TPUs. Popular in research, with
  neural network libraries such as Flax built on top.

`Keras <https://keras.io/>`_
  A high-level API for building and training models. Keras 3 runs on top of
  PyTorch, JAX, or TensorFlow, so the same model code works with any of
  them.

`TensorFlow <https://www.tensorflow.org/>`_
  Google's original deep learning framework. It still runs many production
  systems, but new projects mostly choose PyTorch or JAX.


.. _ml-transformers-ref:

*****************
Pretrained Models
*****************

Training a large model from scratch is rarely necessary. `Hugging Face
Transformers <https://huggingface.co/docs/transformers/>`_ gives you
thousands of pretrained models for text, images, and audio, from the
`Hugging Face Hub <https://huggingface.co/models>`_, with a few lines of
code, and tools to fine-tune them on your own data. It runs on PyTorch.

To call a hosted large language model instead of running one yourself, use
the provider's official Python SDK.
