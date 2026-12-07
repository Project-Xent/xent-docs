==============
NavigationView
==============

``xtk_nav_create`` provides an adaptive application shell with left, compact, minimal, or top navigation panes, built-in Settings and Back buttons, and named content slots. Register ``flux_controls_use(&flux_ctrl_nav)`` (which automatically registers ``navitem``, ``scroll``, ``titlebar``, and ``flyout``) and ``flux_controls_use(&flux_ctrl_navslot)`` when populating named slots.

Basic Usage
-----------

Populate the menu model and optional integrated window title bar with ``xtk_txn_setnav``, and parent your page container (or ``xtk_frame_create``) directly under ``xtk_ref_local(nav)``:

.. code-block:: c

   static XtkNavItemDesc const kNavItems[] = {
       {.kind = XTK_NAV_HEADER, .label = "Workspace"},
       {.kind = XTK_NAV_ITEM, .icon = "Home", .label = "Overview"},
       {.kind = XTK_NAV_ITEM, .icon = "Folder", .label = "Projects"},
       {.kind = XTK_NAV_SEPARATOR},
       {.kind = XTK_NAV_FOOTER, .icon = "Help", .label = "Documentation"},
   };

   static uint32_t on_nav_selected(void *user, XtkEvent const *e) {
       (void)user;
       int32_t sel = e->payload.u.i32;
       if (sel == XTK_NAV_SETTINGS) {
           // Built-in gear item (-2) selected
       }
       return XTK_EVENT_HANDLED;
   }

   XtkLocalId nav = xtk_nav_create(txn, xtk_ref_existing(root), &(XtkNavProps){
       .set = XTK_NAV_DISPLAY_MASK | XTK_NAV_SETTINGS_VISIBLE_MASK |
              XTK_NAV_BACK_BUTTON_MASK | XTK_NAV_BACK_ENABLED_MASK |
              XTK_NAV_GROW_MASK,
       .display = XTK_NAV_PANE_AUTO,
       .settings_visible = true,
       .back_button = XTK_NAV_BACK_VISIBLE,
       .back_enabled = false,
       .grow = 1.0f,
   });
   xtk_txn_setnav(txn, xtk_ref_local(nav), &(XtkNavDesc){
       .items = kNavItems,
       .nitem = 5,
       .sel = 1,
       .window_title_bar = XTK_NAV_TITLE_BAR_TALL,
       .app_title = "Studio",
   });
   xtk_nav_onselect(txn, xtk_ref_local(nav), on_nav_selected, ctx);
   xtk_nav_onbackrequested(txn, xtk_ref_local(nav), on_back, ctx);

   // Non-slot children of `nav` go into the main content pane
   XtkLocalId frame = xtk_frame_create(txn, xtk_ref_local(nav), &(XtkFrameProps){
       .set = XTK_FRAME_GROW_MASK,
       .grow = 1.0f,
   });

Common Patterns
---------------

Search box and header slots with ``xtk_navslot_create``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Attach controls to named pane or content regions by creating ``xtk_navslot_create`` children under ``nav`` with ``XTK_NAV_SLOT_SEARCH``, ``XTK_NAV_SLOT_PAGE_HEADER``, ``XTK_NAV_SLOT_CUSTOM``, ``XTK_NAV_SLOT_FOOTER``, or ``XTK_NAV_SLOT_CONTENT_OVERLAY``:

.. code-block:: c

   XtkLocalId search_slot = xtk_navslot_create(txn, xtk_ref_local(nav), &(XtkNavSlotProps){
       .set = XTK_NAVSLOT_SLOT_MASK,
       .slot = XTK_NAV_SLOT_SEARCH,
   });
   xtk_suggest_create(txn, xtk_ref_local(search_slot), &(XtkSuggestProps){
       .set = XTK_SUGGEST_PLACEHOLDER_MASK | XTK_SUGGEST_ICON_MASK,
       .placeholder = "Search",
       .icon = "Search",
   });

Hierarchical child items and built-in Settings
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Place ``XTK_NAV_CHILD`` items immediately after a parent ``XTK_NAV_ITEM`` in ``XtkNavItemDesc[]`` to create collapsible sub-items (rendered as inline indented rows in Left mode and flyout menus in Compact / Top modes). Selecting the built-in Settings gear fires ``xtk_nav_onselect`` with ``e->payload.u.i32 == XTK_NAV_SETTINGS`` (``-2``).

Props & Events
--------------

``xtk_nav_create`` accepts ``XtkNavProps`` (``XTK_NAV_*_MASK``); ``xtk_navslot_create`` accepts ``XtkNavSlotProps`` (``XTK_NAVSLOT_*_MASK``). Menu items and window title bar integration are configured with ``xtk_txn_setnav`` (``XtkNavDesc``); ``xtk_navitem_create`` (``XtkItemProps``) is also available. For shared layout and accessibility fields, see :doc:`/imperative/transactions_and_events`.

.. list-table::
   :header-rows: 1
   :widths: 34 22 44

   * - Field / Setter
     - Type
     - Description
   * - ``sel`` / ``xtk_nav_setsel``
     - ``int32_t``
     - Active item index in ``items[]``, ``-1`` for none, or ``XTK_NAV_SETTINGS`` (``-2``).
   * - ``display`` / ``xtk_nav_setdisplay``
     - ``XtkNavPaneMode``
     - ``XTK_NAV_PANE_AUTO``, ``LEFT``, ``TOP``, ``LEFT_COMPACT``, or ``LEFT_MINIMAL``.
   * - ``settings_visible`` / ``xtk_nav_setsettings_visible``
     - ``bool``
     - Shows or hides the built-in Settings gear item.
   * - ``pane_title`` / ``xtk_nav_setpane_title``
     - ``char const *``
     - Title text shown next to the pane toggle button.
   * - ``always_show_header`` / ``xtk_nav_setalways_show_header``
     - ``bool``
     - Keeps the page header slot visible in minimal/compact modes.
   * - ``back_button`` / ``xtk_nav_setback_button``
     - ``XtkNavBackButton``
     - ``XTK_NAV_BACK_AUTO``, ``VISIBLE``, or ``COLLAPSED``.
   * - ``back_enabled`` / ``xtk_nav_setback_enabled``
     - ``bool``
     - Enables or disables the shell Back button.
   * - ``slot`` / ``xtk_navslot_setslot``
     - ``XtkNavSlot``
     - Target region on ``xtk_navslot_create`` (``CONTENT``, ``HEADER``, ``CUSTOM``, ``FOOTER``, ``SEARCH``, ``PAGE_HEADER``, ``CONTENT_OVERLAY``).

.. list-table::
   :header-rows: 1
   :widths: 34 22 44

   * - Event Hook
     - Payload
     - Description
   * - ``xtk_nav_onselect``
     - ``I32`` (``u.i32``)
     - Fires with the selected item index or ``XTK_NAV_SETTINGS`` (``-2``).
   * - ``xtk_nav_onbackrequested``
     - ``NONE``
     - Fires when the shell Back button is clicked.
   * - ``xtk_nav_oninvoke``
     - ``I32`` (``u.i32``)
     - Fires whenever a navigation item is invoked (even if already selected).
