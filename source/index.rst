Project Xent
============

Xent is a native Windows desktop UI toolkit written in C23 (release **0.4.2**).
You build real desktop interfaces with standard Fluent controls, native text
rendering, keyboard navigation, and screen reader support, compiling down to a
single small executable without a browser runtime.

Pick a path to get started:

- **New to Xent?** Read :doc:`overview` to see how the packages fit together
  and choose between the **Declarative** and **Imperative** styles, then run
  your first app in :doc:`quickstart` (or link against the :doc:`sdk`).
- **Building screens?** Jump straight to :doc:`declarative/components/index` or
  :doc:`imperative/components/index`.
- **Adding desktop features?** Browse the **Guides** below for window themes,
  file dialogs, system tray icons, keyboard shortcuts, localization, and hot
  reload.

.. toctree::
   :maxdepth: 1
   :caption: Start

   overview
   quickstart
   sdk

.. toctree::
   :maxdepth: 1
   :caption: Declarative

   declarative/basics
   declarative/layout_and_motion
   declarative/components/index

.. toctree::
   :maxdepth: 1
   :caption: Imperative

   imperative/basics
   imperative/transactions_and_events
   imperative/components/index

.. toctree::
   :maxdepth: 1
   :caption: Guides

   guides/window_and_themes
   guides/motion_and_transitions
   guides/keyboard_and_focus
   guides/localization_and_rtl
   guides/files_clipboard_dnd
   guides/tray_taskbar_notifications
   guides/background_threads
   guides/hot_reload

.. toctree::
   :maxdepth: 1
   :caption: Distribute

   distribute/release_build
   distribute/icon_and_dpi

.. toctree::
   :maxdepth: 1
   :caption: Reference

   api/index
   bindings
