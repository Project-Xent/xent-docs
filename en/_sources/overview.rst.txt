Overview
========

Xent splits a desktop application into three C23 libraries. In day-to-day code
you only include headers from ``xent-kit`` and ``fluxent``.

Packages
--------

.. list-table::
   :header-rows: 1
   :widths: 20 28 52

   * - Package
     - Header
     - What It Does
   * - ``xent-core``
     - Pulled automatically
     - Computes layout (Flex, Grid, stack, absolute), text sizing, and right-to-left
       mirroring.
   * - ``xent-kit``
     - ``<xtk/xtk.h>`` or ``<xtk/xtk_controls.h>``
     - Defines the built-in controls, properties, events, and both UI programming
       styles.
   * - ``fluxent``
     - ``<fluxent/fluxent.h>``
     - Runs the Windows 10 1903+ window, Direct2D/DirectWrite rendering, Mica and
       Acrylic backdrops, input, accessibility, file dialogs, system tray, and the
       event loop.

Registering Controls
--------------------

Each built-in control lives in its own module inside ``<fluxent/flux_controls.h>``.
At startup, register the controls your app uses so the linker can strip everything
else out of your ``.exe``:

.. code-block:: c

   #include <fluxent/fluxent.h>

   flux_controls_use(&flux_ctrl_container);
   flux_controls_use(&flux_ctrl_text);
   flux_controls_use(&flux_ctrl_button);

If a control depends on internal helper controls, ``flux_controls_use`` registers
them for you. While prototyping—or in large apps that use most of the catalog—you
can register every control at once:

.. code-block:: c

   flux_controls_all();

.. warning::

   Register your controls before opening the window. Creating a control whose
   module was not registered will fail the UI update.

Choose Your Style: Declarative or Imperative
--------------------------------------------

Xent supports two ways to write your UI on top of the exact same native controls
and window features. Pick one at the start of a project:

.. list-table::
   :header-rows: 1
   :widths: 20 40 40

   * -
     - Declarative (``fluxent.decl``)
     - Imperative (``fluxent.imp``)
   * - **How it works**
     - Keep your state in a C ``struct``, handle messages in ``update()``, and
       return the current UI from ``view()``.
     - Create controls inside a transaction, store ``XtkCtrl`` handles, and call
       setters from event callbacks.
   * - **Main header**
     - ``<xtk/xtk.h>`` + ``flux_run(...)``
     - ``<xtk/xtk_controls.h>`` + ``XtkScene`` / ``XtkTxn``
   * - **Best for**
     - Most desktop apps, forms, settings panels, and multi-page tools. Less
       boilerplate and no manual handle tracking.
     - Plugging UI into an existing callback- or tick-driven C codebase where you
       want direct handle control.

If you are not sure which one to pick, start with **Declarative**.

- Set up your compiler and run a project template in :doc:`quickstart` (or use
  the prebuilt archive in :doc:`sdk`).
- Go to the **Declarative** track: :doc:`declarative/basics` and
  :doc:`declarative/components/index`.
- Go to the **Imperative** track: :doc:`imperative/basics` and
  :doc:`imperative/components/index`.
