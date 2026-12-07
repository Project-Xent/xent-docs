NavigationView
==============

``xtk_nav`` provides a responsive top-level application shell with left, compact, minimal, and top-overflow pane modes, hierarchical menu items, a built-in Settings item, and window title-bar integration — register ``flux_controls_use(&flux_ctrl_nav)`` (plus ``flux_controls_use(&flux_ctrl_navslot)`` when using ``xtk_nav_slot`` or ``xtk_nav_header_template``).

Basic Usage
-----------

.. code-block:: c

   static XtkNavItemDesc const kNavItems[] = {
       {XTK_NAV_ITEM,      "Home",     "Home"},
       {XTK_NAV_SEPARATOR, NULL,       NULL},
       {XTK_NAV_ITEM,      "Document", "Documents"},
       {XTK_NAV_CHILD,     NULL,       "Recent"},
       {XTK_NAV_CHILD,     NULL,       "Shared"},
       {XTK_NAV_FOOTER,    "Help",     "Help"},
   };

   XtkEl *shell = xtk_grow(
       xtk_nav(
           ui,
           (XtkNavDesc){
               .items            = kNavItems,
               .nitem            = 6,
               .sel              = m->page,
               .pane_mode        = XTK_NAV_PANE_AUTO,
               .window_title_bar = XTK_NAV_TITLE_BAR_TALL,
               .app_title        = "Workspace",
               .select           = xtk_msg(MSG_NAV_SELECT),
           },
           xtk_kids(active_page_view(ui, m))
       ),
       1.0f
   );

Common Patterns
---------------

Top Mode and Built-In Settings (``XTK_NAV_SETTINGS``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Set ``.pane_mode = XTK_NAV_PANE_TOP`` for a horizontal navigation bar that shrinks and spills excess items into a ``More`` overflow flyout. Unless ``.hide_settings = true``, ``NavigationView`` includes a built-in Settings item whose selection index is ``XTK_NAV_SETTINGS`` (``-2``):

.. code-block:: c

   // Inside update():
   case MSG_NAV_SELECT:
       if (msg.i == XTK_NAV_SETTINGS) {
           m->show_settings = true;
       } else {
           m->page        = msg.i;
           m->show_settings = false;
       }
       break;

Search Box, Page Header, and Custom Slots (``xtk_nav_slot``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Unwrapped children passed to ``xtk_nav`` populate the main content area. Wrap auxiliary elements with ``xtk_nav_slot`` (or ``xtk_nav_header_template``) to place them into dedicated chrome regions:

.. code-block:: c

   static XtkEl *render_page_header(XtkUi *ui, void const *header) {
       return xtk_text(ui, (char const *)header, (XtkTextDesc){.size = 28, .weight = XTK_FONT_SEMI_BOLD});
   }

   XtkEl *nav = xtk_nav(
       ui,
       nav_desc,
       xtk_kids(
           xtk_nav_slot(ui, XTK_NAV_SLOT_SEARCH, search_suggest_box),
           xtk_nav_header_template(ui, "Overview", render_page_header),
           xtk_nav_slot(ui, XTK_NAV_SLOT_FOOTER, account_badge),
           page_body
       )
   );

Available ``XtkNavSlot`` targets: ``XTK_NAV_SLOT_CONTENT``, ``XTK_NAV_SLOT_HEADER``, ``XTK_NAV_SLOT_CUSTOM``, ``XTK_NAV_SLOT_FOOTER``, ``XTK_NAV_SLOT_SEARCH``, ``XTK_NAV_SLOT_PAGE_HEADER``, and ``XTK_NAV_SLOT_CONTENT_OVERLAY``.

Descriptor Fields
-----------------

.. list-table::
   :header-rows: 1
   :widths: 22 26 52

   * - Field
     - Type
     - Description
   * - ``items``, ``nitem``
     - ``XtkNavItemDesc const *``, ``int``
     - Array of ``{.kind, .icon, .label}`` entries (``XTK_NAV_ITEM``, ``XTK_NAV_HEADER``, ``XTK_NAV_SEPARATOR``, ``XTK_NAV_FOOTER``, ``XTK_NAV_CHILD``, ``XTK_NAV_FOOTER_HEADER``).
   * - ``sel``
     - ``int``
     - Selected ``items`` index, ``XTK_NAV_SETTINGS`` (``-2``), or ``-1`` for none.
   * - ``pane_mode``
     - ``XtkNavPaneMode``
     - ``XTK_NAV_PANE_AUTO`` (default), ``XTK_NAV_PANE_LEFT``, ``XTK_NAV_PANE_TOP``, ``XTK_NAV_PANE_LEFT_COMPACT``, or ``XTK_NAV_PANE_LEFT_MINIMAL``.
   * - ``window_title_bar``
     - ``uint8_t`` (``XtkNavTitleBar``)
     - ``XTK_NAV_TITLE_BAR_NONE`` (default), ``XTK_NAV_TITLE_BAR_COMPACT``, or ``XTK_NAV_TITLE_BAR_TALL``.
   * - ``app_title``, ``pane_title``
     - ``char const *``
     - Window title-bar caption and pane header title.
   * - ``hide_settings``, ``hide_header``
     - ``bool``
     - Hides the built-in Settings item or hides the page header outside Minimal mode.
   * - ``back_button``, ``back_enabled``
     - ``XtkNavBackButton``, ``bool``
     - ``XTK_NAV_BACK_AUTO`` (default), ``XTK_NAV_BACK_VISIBLE``, or ``XTK_NAV_BACK_COLLAPSED``, plus enabled state.
   * - ``select``
     - ``XtkMsg``
     - Posted when an item is selected; ``msg.i`` is the ``items`` index or ``XTK_NAV_SETTINGS``.
   * - ``back_requested``
     - ``XtkMsg``
     - Posted when the Back button is clicked.
   * - ``version``
     - ``XtkModelVer``
     - Optional ``{ptr, revision}`` token for static ``items`` arrays.
