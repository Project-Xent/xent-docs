C API Reference
===============

Public header declarations extracted by `Hawkmoth
<https://hawkmoth.readthedocs.io/>`__. Comments on declarations note ownership,
``NULL`` rules, callback lifetimes, and thread requirements.

- :doc:`core` — Layout, node tree, text measurement, and display lists
  (``<xent/...>``).
- :doc:`kit` — Batch protocol, scene transactions, events, reconciler, and hot
  reload module contract (``<xtk/...>``).
- :doc:`controls` — Generated typed imperative control APIs
  (``<xtk/xtk_controls.h>``).
- :doc:`fluxent` — Windows app lifecycle, windowing, themes, motion, dialogs,
  clipboard, drag-and-drop, taskbar, system tray, toast notifications, and hot
  reload loader (``<fluxent/...>``).

.. toctree::
   :hidden:

   core
   kit
   controls
   fluxent
