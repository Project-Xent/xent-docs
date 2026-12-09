================
Menus and Flyout
================

``xtk_menubar_create`` renders a horizontal application menu strip populated with ``xtk_menufly_create`` menus and ``xtk_menuitem_create`` commands, while ``xtk_flyout_create`` provides a light-dismiss popup surface. Register ``&flux_ctrl_menubar``, ``&flux_ctrl_menufly``, ``&flux_ctrl_menuitem``, and, when using custom popups, ``&flux_ctrl_flyout``.

Basic Usage
-----------

Create each top-level ``MenuBar`` heading with ``xtk_menufly_create`` (setting ``.text`` on ``XtkOverlayProps``), then add ``xtk_menuitem_create`` commands beneath it:

.. code-block:: c

   XtkLocalId bar = xtk_menubar_create(txn, parent, NULL);

   XtkLocalId file_menu = xtk_menufly_create(txn, xtk_ref_local(bar), &(XtkOverlayProps){
       .set = XTK_OVERLAY_TEXT_MASK,
       .text = "File",
   });

   XtkLocalId open_item = xtk_menuitem_create(txn, xtk_ref_local(file_menu), &(XtkItemProps){
       .set = XTK_ITEM_TEXT_MASK | XTK_ITEM_ICON_MASK,
       .text = "Open...",
       .icon = "OpenFile",
   });
   xtk_menuitem_oninvoke(txn, xtk_ref_local(open_item), on_file_open, ctx);

   // Separator row: omit `.text`
   xtk_menuitem_create(txn, xtk_ref_local(file_menu), &(XtkItemProps){0});

   XtkLocalId exit_item = xtk_menuitem_create(txn, xtk_ref_local(file_menu), &(XtkItemProps){
       .set = XTK_ITEM_TEXT_MASK,
       .text = "Exit",
   });
   xtk_menuitem_oninvoke(txn, xtk_ref_local(exit_item), on_exit, ctx);

Common Patterns
---------------

Disabling menu commands dynamically
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Resolve a menu item's ``XtkLocalId`` into an ``XtkCtrl`` after commit and toggle ``xtk_menuitem_setenabled`` whenever document state changes:

.. code-block:: c

   xtk_menuitem_setenabled(scene, undo_item_ctrl, can_undo, (XtkChangeStamp){0});

Attaching MenuFlyout to Buttons and Context Targets
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Parent ``xtk_menufly_create(txn, xtk_ref_local(target), NULL)`` directly to a ``dropdown``, ``split``, or ``togglesplit`` button to open on press (see :doc:`split_button`), or directly to any container, card, or ``listitem`` row to bind a right-click and keyboard (``Shift+F10`` / Apps key) ``ContextFlyout``. When mounted on a non-``MenuBar`` parent, ``MenuFlyout`` remains collapsed in layout until triggered:

.. code-block:: c

   XtkLocalId ctx_menu = xtk_menufly_create(txn, xtk_ref_local(row_or_card), NULL);
   XtkLocalId open_item = xtk_menuitem_create(txn, xtk_ref_local(ctx_menu), &(XtkItemProps){
       .set = XTK_ITEM_TEXT_MASK | XTK_ITEM_ICON_MASK,
       .text = "Open item",
       .icon = "OpenInNewWindow",
   });
   xtk_menuitem_oninvoke(txn, xtk_ref_local(open_item), on_open_item, ctx);

Custom Flyout surface
~~~~~~~~~~~~~~~~~~~~~

Create a ``xtk_flyout_create`` container and toggle its visibility with ``xtk_flyout_setopen``:

.. code-block:: c

   XtkLocalId fly = xtk_flyout_create(txn, xtk_ref_local(anchor_btn), &(XtkOverlayProps){
       .set = XTK_OVERLAY_OPEN_MASK,
       .open = false,
   });
   xtk_text_create(txn, xtk_ref_local(fly), &(XtkTextProps){
       .set = XTK_TEXT_TEXT_MASK,
       .text = "Are you sure you want to clear history?",
   });

Props & Events
--------------

``xtk_menubar_create`` accepts ``XtkLayoutProps`` (``XTK_LAYOUT_*_MASK``). ``xtk_menufly_create`` and ``xtk_flyout_create`` accept ``XtkOverlayProps`` (``XTK_OVERLAY_*_MASK``). ``xtk_menuitem_create`` accepts ``XtkItemProps`` (``XTK_ITEM_*_MASK``). For shared layout and accessibility fields, see :doc:`/imperative/transactions_and_events`.

.. list-table::
   :header-rows: 1
   :widths: 30 22 48

   * - Field / Setter
     - Type
     - Description
   * - ``text`` / ``xtk_menufly_settext``
     - ``char const *``
     - Top-level ``MenuBar`` category title on ``MenuFlyout``.
   * - ``open`` / ``xtk_flyout_setopen``
     - ``bool``
     - Opens or closes a ``Flyout`` or ``MenuFlyout``.
   * - ``text`` / ``xtk_menuitem_settext``
     - ``char const *``
     - Command caption on ``MenuItem`` (omit on creation to render a separator line).
   * - ``icon`` / ``xtk_menuitem_seticon``
     - ``char const *``
     - Leading glyph name on ``MenuItem``.
   * - ``enabled`` / ``xtk_menuitem_setenabled``
     - ``bool``
     - Enables or disables a ``MenuItem``.

.. list-table::
   :header-rows: 1
   :widths: 34 22 44

   * - Event Hook
     - Payload
     - Description
   * - ``xtk_menuitem_oninvoke``
     - ``NONE``
     - Fires when the user clicks or activates the menu item.
