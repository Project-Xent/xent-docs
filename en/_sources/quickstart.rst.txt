Quick Start
===========

This guide sets up the C23 compiler and Xmake project templates on Windows, then
builds and runs a small counter window.

.. tip::

   Prefer using a precompiled ``libxent.a`` archive with ``clang``, ``Makefile``,
   or CMake instead of building packages with Xmake? Skip to :doc:`sdk`.

1. Install the Tools
--------------------

You need **Windows 10 version 1903 or newer**, **Git**, **Xmake 3.1.2+**, and
**llvm-mingw** (UCRT).

1. Install `Git <https://git-scm.com/>`__ and `Xmake
   <https://xmake.io/guide/quick-start.html>`__.
2. Download the latest **UCRT** archive from `llvm-mingw Releases
   <https://github.com/mstorsjo/llvm-mingw/releases>`__:

   - x64 Windows: ``llvm-mingw-<date>-ucrt-x86_64.zip``
   - ARM64 Windows: ``llvm-mingw-<date>-ucrt-aarch64.zip``

3. Extract it (for example to ``C:\llvm-mingw``) and add ``C:\llvm-mingw\bin`` to
   your ``PATH``.

Open a new terminal and check that all three tools respond:

.. code-block:: powershell

   git --version
   xmake --version
   x86_64-w64-mingw32-clang --version

2. Add the Project Templates
----------------------------

Install the official templates once for your user account:

.. code-block:: powershell

   xmake addon -i github:Project-Xent/xent-repo
   xmake create --list

Two C templates are added:

- ``fluxent.decl`` — Declarative app (``flux_run``)
- ``fluxent.imp`` — Imperative app (``XtkScene`` and ``XtkTxn``)

3. Create and Run a Project
---------------------------

Scaffold a new project from the template you want:

.. code-block:: powershell

   xmake create -l c -t fluxent.decl hello
   cd hello

Point Xmake at your ``llvm-mingw`` folder (pass ``-a arm64`` on ARM64 Windows),
fetch the Xent packages, and run the app:

.. code-block:: powershell

   xmake f -p mingw -a x86_64 --mingw="C:\llvm-mingw" -m debug -y
   xmake require
   xmake
   xmake run

The first ``xmake require`` downloads and caches ``fluxent``, ``xent-kit``,
``xent-core``, and ``cwinrt``. After that, editing ``src/main.c`` and running
``xmake && xmake run`` only recompiles your file.

A Mica window titled **hello** opens with a counter and ``−``, ``+``, and
``Reset`` buttons.

Next Steps
----------

- **Chose Declarative?** Continue to :doc:`declarative/basics`, then browse
  :doc:`declarative/components/index`.
- **Chose Imperative?** Continue to :doc:`imperative/basics`, then browse
  :doc:`imperative/components/index`.
