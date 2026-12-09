TitleBar
========

Build a custom window title bar with ``xtk_titlebar`` or embed left, center, and right header controls with ``xtk_titlebar_slots`` — register ``flux_controls_use(&flux_ctrl_titlebar)`` (plus ``flux_controls_use(&flux_ctrl_navslot)`` when using ``xtk_titlebar_slots``).

Basic Usage
-----------

.. code-block:: c

   XtkEl *bar = xtk_titlebar(
       ui,
       "Project Xent",
       (XtkTitleBarDesc){
           .subtitle         = "Preview",
           .icon             = "Home",
           .show_back        = true,
           .back_disabled    = !m->can_go_back,
           .show_pane_toggle = true,
           .integrate_window = true,
           .on_back          = xtk_msg(MSG_NAV_BACK),
           .on_pane_toggle   = xtk_msg(MSG_TOGGLE_PANE),
       }
   );

Common Patterns
---------------

Embedding Search and Action Controls (``xtk_titlebar_slots``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

``xtk_titlebar_slots(ui, title, desc, left_header, content, right_header)`` places custom controls into the three interactive regions of the title-bar band while keeping unoccupied areas draggable when ``.integrate_window = true``. Pass ``NULL`` for any unused slot:

.. code-block:: c

   XtkEl *search_box = xtk_sized(
       xtk_suggest(ui, "Search...", (XtkAutoSuggestDesc){
           .content    = m->search,
           .query_icon = "Search",
           .on_text    = xtk_msg(MSG_SEARCH_TEXT),
       }),
       280.0f,
       NAN
   );

   XtkEl *account = xtk_avatar(ui, (XtkPersonPictureDesc){.display_name = "Ada Lovelace", .size = 28.0f});

   XtkEl *custom_bar = xtk_titlebar_slots(
       ui,
       "Project Xent",
       (XtkTitleBarDesc){
           .subtitle         = "v0.4",
           .show_back        = m->depth > 0,
           .integrate_window = true,
           .on_back          = xtk_msg(MSG_NAV_BACK),
       },
       NULL,
       search_box,
       account
   );

Descriptor Fields
-----------------

The ``title`` argument to ``xtk_titlebar`` and ``xtk_titlebar_slots`` sets the primary title text.

.. list-table::
   :header-rows: 1
   :widths: 24 20 56

   * - Field
     - Type
     - Description
   * - ``subtitle``
     - ``char const *``
     - Optional muted subtitle rendered beside ``title``.
   * - ``icon``
     - ``char const *``
     - Optional Fluent icon name or UTF-8 glyph before the title.
   * - ``show_back``
     - ``bool``
     - Reveals the leading Back button when ``true``.
   * - ``back_disabled``
     - ``bool``
     - Disables the Back button while keeping it visible when ``true``.
   * - ``show_pane_toggle``
     - ``bool``
     - Reveals the hamburger pane-toggle button when ``true``.
   * - ``integrate_window``
     - ``bool``
     - Extends into the native window caption, handles drag/double-click maximize, and reserves space for minimize/maximize/close buttons.
   * - ``on_back``
     - ``XtkMsg``
     - Posted when the Back button is clicked.
   * - ``on_pane_toggle``
     - ``XtkMsg``
     - Posted when the pane-toggle button is clicked.

See :doc:`navigation_view` when using ``XtkNavDesc.window_title_bar`` directly on ``xtk_nav``.
