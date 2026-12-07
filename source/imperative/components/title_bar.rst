========
TitleBar
========

``xtk_titlebar_create`` renders a custom window caption bar with optional Back and pane-toggle buttons, app icon, title/subtitle text, custom header slots, and native Win32 caption dragging and snap-layout integration. Register ``flux_controls_use(&flux_ctrl_titlebar)`` and ``flux_controls_use(&flux_ctrl_navslot)`` when adding slot controls.

Basic Usage
-----------

Set ``integrate = true`` on a top-level title bar to extend into the native window title bar and reserve space for the system Minimize, Maximize, and Close buttons:

.. code-block:: c

   XtkLocalId bar = xtk_titlebar_create(txn, xtk_ref_existing(root), &(XtkTitleBarProps){
       .set = XTK_TITLEBAR_TEXT_MASK | XTK_TITLEBAR_SUBTITLE_MASK |
              XTK_TITLEBAR_ICON_MASK | XTK_TITLEBAR_SHOWBACK_MASK |
              XTK_TITLEBAR_INTEGRATE_MASK,
       .text = "Fluxent Studio",
       .subtitle = "Preview",
       .icon = "AppIconDefault",
       .showback = true,
       .integrate = true,
   });
   xtk_titlebar_oninvoke(txn, xtk_ref_local(bar), on_back_clicked, ctx);

Common Patterns
---------------

Embedding a centered search box or trailing actions
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Create ``xtk_navslot_create`` children under ``bar`` with ``(XtkNavSlot)XTK_TITLE_BAR_SLOT_LEFT_HEADER``, ``(XtkNavSlot)XTK_TITLE_BAR_SLOT_CONTENT``, or ``(XtkNavSlot)XTK_TITLE_BAR_SLOT_RIGHT_HEADER`` — interactive controls placed inside slots automatically opt out of window caption dragging:

.. code-block:: c

   // Centered search box
   XtkLocalId center = xtk_navslot_create(txn, xtk_ref_local(bar), &(XtkNavSlotProps){
       .set = XTK_NAVSLOT_SLOT_MASK,
       .slot = (XtkNavSlot)XTK_TITLE_BAR_SLOT_CONTENT,
   });
   xtk_suggest_create(txn, xtk_ref_local(center), &(XtkSuggestProps){
       .set = XTK_SUGGEST_PLACEHOLDER_MASK | XTK_SUGGEST_ICON_MASK | XTK_SUGGEST_W_MASK,
       .placeholder = "Search commands (Ctrl+K)",
       .icon = "Search",
       .w = 280.0f,
   });

   // Trailing avatar button before system caption buttons
   XtkLocalId right = xtk_navslot_create(txn, xtk_ref_local(bar), &(XtkNavSlotProps){
       .set = XTK_NAVSLOT_SLOT_MASK,
       .slot = (XtkNavSlot)XTK_TITLE_BAR_SLOT_RIGHT_HEADER,
   });
   xtk_avatar_create(txn, xtk_ref_local(right), &(XtkAvatarProps){
       .set = XTK_AVATAR_TEXT_MASK | XTK_AVATAR_W_MASK | XTK_AVATAR_H_MASK,
       .text = "Ada Lovelace",
       .w = 28.0f, .h = 28.0f,
   });

Pairing with SplitView pane toggle
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Set ``showtoggle = true`` and subscribe to ``xtk_titlebar_ontoggle`` to open or collapse a companion :doc:`split_view`.

Props & Events
--------------

``xtk_titlebar_create`` accepts ``XtkTitleBarProps`` (``XTK_TITLEBAR_*_MASK``). For shared layout and accessibility fields, see :doc:`/imperative/transactions_and_events`.

.. list-table::
   :header-rows: 1
   :widths: 34 20 46

   * - Field / Setter
     - Type
     - Description
   * - ``text`` / ``xtk_titlebar_settext``
     - ``char const *``
     - Primary window title.
   * - ``subtitle`` / ``xtk_titlebar_setsubtitle``
     - ``char const *``
     - Secondary badge/subtitle displayed after ``text``.
   * - ``icon`` / ``xtk_titlebar_seticon``
     - ``char const *``
     - Leading application icon glyph name.
   * - ``showback`` / ``xtk_titlebar_setshowback``
     - ``bool``
     - Shows or hides the leading Back button.
   * - ``backdisabled`` / ``xtk_titlebar_setbackdisabled``
     - ``bool``
     - Disables the Back button while keeping it visible when ``true``.
   * - ``showtoggle`` / ``xtk_titlebar_setshowtoggle``
     - ``bool``
     - Shows or hides the hamburger pane-toggle button.
   * - ``integrate`` / ``xtk_titlebar_setintegrate``
     - ``bool``
     - Integrates with native Win32 caption hit-testing and caption buttons (leave ``false`` for inline preview bars).

.. list-table::
   :header-rows: 1
   :widths: 34 22 44

   * - Event Hook
     - Payload
     - Description
   * - ``xtk_titlebar_oninvoke``
     - ``NONE``
     - Fires when the Back button is clicked.
   * - ``xtk_titlebar_ontoggle``
     - ``BOOL`` (``u.b``)
     - Fires when the pane-toggle button is clicked.
