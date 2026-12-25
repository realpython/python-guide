.. meta::
   :description: Process images in Python with Pillow, OpenCV, and scikit-image: resize, convert, read EXIF data, and avoid common problems with photos and color.


##################
Image Manipulation
##################

.. image:: /_static/photos/34575689432_3de8e9a348_k_d.jpg

This page makes a recommendation first, then covers the alternatives:

- **To open, resize, crop, convert, and save images, use** :ref:`Pillow
  <imaging-pillow-ref>`.
- **For computer vision and video, use** :ref:`OpenCV <imaging-opencv-ref>`.
- **For scientific image analysis, use** `scikit-image
  <https://scikit-image.org/>`_, which works on NumPy arrays and fits in with
  the rest of the :doc:`scientific Python stack </scenarios/scientific>`.


.. _imaging-pillow-ref:

******
Pillow
******

`Pillow <https://python-pillow.org/>`_ is the standard imaging library for
Python. It's the maintained successor of the Python Imaging Library (PIL),
whose last release was in 2009, and you still import it as ``PIL``.

Installation
------------

.. code-block:: console

    $ uv add pillow

The prebuilt packages for Windows, macOS, and Linux include the libraries
Pillow needs, so there's nothing else to install.

Example
-------

This makes a small version of a photo and saves it as WebP:

.. code-block:: python

    from PIL import Image, ImageOps

    with Image.open("photo.jpg") as im:
        im = ImageOps.exif_transpose(im)
        im.thumbnail((800, 800))
        im.save("photo-small.webp", quality=80)

``thumbnail()`` shrinks the image to fit inside the given size and keeps its
proportions. ``exif_transpose()`` matters for photos from phones, which often
store the picture sideways along with a note on how to turn it. Skip that
step, and some of your thumbnails come out rotated.

Filters and metadata work in a similar way:

.. code-block:: python

    from PIL import ExifTags, Image, ImageFilter

    with Image.open("photo.jpg") as im:
        im.filter(ImageFilter.SHARPEN).save("photo-sharp.jpg")

        for tag_id, value in im.getexif().items():
            print(ExifTags.TAGS.get(tag_id, tag_id), value)

EXIF data can include the exact location where a photo was taken. If people
upload photos to your application, don't publish the original files. Copies that
you save with Pillow, like the ones above, leave the EXIF data out.

The `Pillow tutorial
<https://pillow.readthedocs.io/en/stable/handbook/tutorial.html>`_ has more
examples, and so does Real Python's `tutorial on image processing with Pillow
<https://realpython.com/image-processing-with-the-python-pillow-library/>`_.


.. _imaging-opencv-ref:

******
OpenCV
******

`OpenCV <https://opencv.org/>`_, the Open Source Computer Vision library,
covers object and face detection, feature matching, camera calibration, and
video. It's written in C++, and its Python package represents images as NumPy
arrays.

Installation
------------

.. code-block:: console

    $ uv add opencv-python

On servers and in containers, install ``opencv-python-headless`` instead. It
leaves out the window functions, which need graphics libraries that a server
usually doesn't have. Install only one of the two.

Example
-------

.. code-block:: python

    import cv2

    img = cv2.imread("photo.jpg")
    if img is None:
        raise FileNotFoundError("Could not read photo.jpg")

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(gray, 100, 200)
    cv2.imwrite("edges.jpg", edges)

Two things surprise newcomers. ``imread()`` returns ``None`` instead of raising
an exception when it can't read a file. And OpenCV stores colors as blue,
green, red, so an image passed straight to Pillow or Matplotlib has red and
blue swapped. Convert it first with ``cv2.cvtColor(img,
cv2.COLOR_BGR2RGB)``.

The `OpenCV-Python tutorials
<https://docs.opencv.org/4.x/d6/d00/tutorial_py_root.html>`_ cover the rest.
