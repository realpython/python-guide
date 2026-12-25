.. meta::
   :description: Python libraries for cryptography: the cryptography package, the secrets and hashlib modules, password hashing with Argon2 and bcrypt, PyNaCl, and GnuPG.


############
Cryptography
############

.. image:: /_static/photos/33907152824_bf91078cc1_k_d.jpg

This page makes a recommendation first, then covers the alternatives:

- **For encryption and signatures, use** :ref:`cryptography
  <crypto-cryptography-ref>`, and stay in its high-level "recipes" layer
  when you can.
- **For random tokens and secure comparisons, use** :mod:`secrets` from the
  standard library, never :mod:`random`.
- **To store passwords, use** :ref:`Argon2 or bcrypt <crypto-passwords-ref>`,
  never a plain hash.

Don't design your own cryptographic schemes. Pick the highest-level API that
does the job, and leave the primitives to people who specialize in them.
Encryption is only one part of security. For the rest, see
:doc:`/writing/security`.


.. _crypto-cryptography-ref:

************
cryptography
************

`cryptography <https://cryptography.io/>`_ is the standard cryptography
library for Python, maintained by the Python Cryptographic Authority. It's
used under the hood by most libraries that need TLS, certificates, or
encryption.

cryptography is divided into two layers of recipes and hazardous materials
(hazmat). The recipes layer provides a simple API for proper symmetric
encryption and the hazmat layer provides low-level cryptographic primitives.

Installation
------------

.. code-block:: console

    $ pip install cryptography

Example
-------

Example code using high level symmetric encryption recipe:

.. code-block:: python

    from cryptography.fernet import Fernet

    key = Fernet.generate_key()
    f = Fernet(key)
    token = f.encrypt(b"A really secret message.")
    plain_text = f.decrypt(token)

Fernet encrypts and authenticates the message, so a tampered token is
rejected rather than decrypted into garbage. Keep the key secret, for
example in an environment variable or a secrets manager, not in your code.

cryptography is the recommended library for encryption in Python.


********************
The Standard Library
********************

Python's standard library covers the most common needs without installing
anything:

:mod:`secrets`
  Generates cryptographically secure random numbers, tokens, and URL-safe
  strings for password resets, API keys, and session IDs. Its
  ``compare_digest()`` compares secrets in constant time.

:mod:`hashlib` and :mod:`hmac`
  Hash functions such as SHA-256 and BLAKE2 for checksums and fingerprints,
  and HMAC for message authentication.

:mod:`ssl`
  TLS for sockets, used by every HTTP client.

.. code-block:: python

    import secrets

    reset_token = secrets.token_urlsafe(32)


.. _crypto-passwords-ref:

*****************
Hashing Passwords
*****************

Passwords need a hash that's deliberately slow and salted, so that a leaked
database can't be cracked quickly. Fast hashes like SHA-256 are the wrong
tool. Use `argon2-cffi <https://argon2-cffi.readthedocs.io/>`_ for Argon2,
the current recommendation, or `bcrypt <https://pypi.org/project/bcrypt/>`_:

.. code-block:: python

    from argon2 import PasswordHasher

    ph = PasswordHasher()
    stored_hash = ph.hash("correct horse battery staple")
    ph.verify(stored_hash, "correct horse battery staple")

If you use Django, its authentication system already does this for you.


***************
Other Libraries
***************

`PyNaCl <https://pynacl.readthedocs.io/>`_
  Bindings to libsodium, with a small, hard-to-misuse API for public-key
  encryption, signatures, and secret-key encryption.

`PyJWT <https://pyjwt.readthedocs.io/>`_
  Creates and verifies JSON Web Tokens, as used by many web APIs for
  authentication.

`PyCryptodome <https://www.pycryptodome.org/>`_
  A self-contained package of low-level primitives. Mostly found in code
  that used the long-dead PyCrypto, which it replaces.


*****
GnuPG
*****

To encrypt or sign files with OpenPGP keys, `python-gnupg
<https://docs.red-dove.com/python-gnupg/>`_ is the simplest option. It drives
the ``gpg`` command, so GnuPG must be installed:

.. code-block:: python

    import gnupg

    gpg = gnupg.GPG()
    with open("report.pdf", "rb") as f:
        result = gpg.encrypt_file(
            f, recipients=["alice@example.com"], output="report.pdf.asc"
        )
    print(result.ok)

The `GPGME bindings <https://gnupg.org/software/gpgme/index.html>`_, the
``gpg`` module, give lower-level access to the whole GnuPG suite through its
C library. Install them from your operating system's packages, which provide
the GPGME library they depend on.
