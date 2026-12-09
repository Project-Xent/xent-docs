============
Split Button
============

``xtk_dropdown_create`` opens an attached menu on click, ``xtk_split_create`` pairs a primary action button with a menu chevron, and ``xtk_togglesplit_create`` combines a toggleable primary button with a menu chevron. Register ``&flux_ctrl_menufly`` and ``&flux_ctrl_menuitem`` alongside ``&flux_ctrl_dropdown``, ``&flux_ctrl_split``, or ``&flux_ctrl_togglesplit``.

Basic Usage
-----------

Attach the flyout menu by creating ``xtk_menufly_create`` as a child of the button and adding ``xtk_menuitem_create`` children inside it:

.. code-block:: c

   XtkLocalId sb = xtk_split_create(txn, parent, &(XtkButtonProps){
       .set = XTK_BUTTON_TEXT_MASK | XTK_BUTTON_ICON_MASK,
       .text = "Send",
       .icon = "Send",
   });
   xtk_split_oninvoke(txn, xtk_ref_local(sb), on_send_now, ctx);

   XtkLocalId menu = xtk_menufly_create(txn, xtk_ref_local(sb), NULL);

   XtkLocalId m_now = xtk_menuitem_create(txn, xtk_ref_local(menu), &(XtkItemProps){
       .set = XTK_ITEM_TEXT_MASK | XTK_ITEM_ICON_MASK,
       .text = "Send now",
       .icon = "Send",
   });
   xtk_menuitem_oninvoke(txn, xtk_ref_local(m_now), on_send_now, ctx);

   // Empty menuitem without `.text` renders a horizontal separator line
   xtk_menuitem_create(txn, xtk_ref_local(menu), &(XtkItemProps){0});

   XtkLocalId m_later = xtk_menuitem_create(txn, xtk_ref_local(menu), &(XtkItemProps){
       .set = XTK_ITEM_TEXT_MASK | XTK_ITEM_ICON_MASK,
       .text = "Schedule send",
       .icon = "Calendar",
   });
   xtk_menuitem_oninvoke(txn, xtk_ref_local(m_later), on_schedule_send, ctx);

Common Patterns
---------------

DropDownButton
~~~~~~~~~~~~~~

Use ``xtk_dropdown_create`` when every click on the button should open the attached ``menufly`` instead of running a separate primary command:

.. code-block:: c

   XtkLocalId dd = xtk_dropdown_create(txn, parent, &(XtkButtonProps){
       .set = XTK_BUTTON_TEXT_MASK,
       .text = "Export as",
   });
   XtkLocalId menu = xtk_menufly_create(txn, xtk_ref_local(dd), NULL);
   XtkLocalId pdf = xtk_menuitem_create(txn, xtk_ref_local(menu), &(XtkItemProps){
       .set = XTK_ITEM_TEXT_MASK,
       .text = "PDF document",
   });
   xtk_menuitem_oninvoke(txn, xtk_ref_local(pdf), on_export_pdf, ctx);

ToggleSplitButton
~~~~~~~~~~~~~~~~~

``xtk_togglesplit_create`` toggles ``checked`` when its leading half is clicked while its trailing chevron lets the user switch which tool or mode the toggle controls:

.. code-block:: c

   XtkLocalId ts = xtk_togglesplit_create(txn, parent, &(XtkToggleProps){
       .set = XTK_TOGGLE_TEXT_MASK | XTK_TOGGLE_CHECKED_MASK,
       .text = "Bullet list",
       .checked = true,
   });
   xtk_togglesplit_onchange(txn, xtk_ref_local(ts), on_list_toggled, ctx);

   XtkLocalId menu = xtk_menufly_create(txn, xtk_ref_local(ts), NULL);
   xtk_menuitem_create(txn, xtk_ref_local(menu), &(XtkItemProps){
       .set = XTK_ITEM_TEXT_MASK,
       .text = "Bullet list",
   });
   xtk_menuitem_create(txn, xtk_ref_local(menu), &(XtkItemProps){
       .set = XTK_ITEM_TEXT_MASK,
       .text = "Numbered list",
   });

Props & Events
--------------

``xtk_dropdown_create`` and ``xtk_split_create`` accept ``XtkButtonProps`` (``XTK_BUTTON_*_MASK``). ``xtk_togglesplit_create`` accepts ``XtkToggleProps`` (``XTK_TOGGLE_*_MASK``, plus ``XTK_PROP_ICON`` via ``xtk_txn_set``). For shared layout and accessibility fields, see :doc:`/imperative/transactions_and_events`.

.. list-table::
   :header-rows: 1
   :widths: 30 24 46

   * - Field / Setter
     - Type
     - Description
   * - ``text`` / ``settext``
     - ``char const *``
     - Primary button label.
   * - ``icon`` / ``seticon``
     - ``char const *``
     - Named glyph on ``DropDownButton`` or ``SplitButton``.
   * - ``style`` / ``setstyle``
     - ``XtkButtonStyle``
     - ``XTK_BUTTON_STANDARD``, ``SUBTLE``, ``TEXT``, or ``ACCENT``.
   * - ``checked`` / ``xtk_togglesplit_setchecked``
     - ``bool``
     - Active toggle state on ``ToggleSplitButton``.
   * - ``enabled`` / ``setenabled``
     - ``bool``
     - Enables or disables both button halves.

.. list-table::
   :header-rows: 1
   :widths: 34 22 44

   * - Event Hook
     - Payload
     - Description
   * - ``xtk_split_oninvoke``
     - ``NONE``
     - Fires when the primary (left) half of ``SplitButton`` is activated.
   * - ``xtk_dropdown_oninvoke``
     - ``NONE``
     - Fires when ``DropDownButton`` is activated.
   * - ``xtk_togglesplit_onchange``
     - ``BOOL`` (``u.b``)
     - Fires with the updated ``checked`` boolean when ``ToggleSplitButton`` flips.
   * - ``xtk_togglesplit_oninvoke``
     - ``NONE``
     - Fires when the primary half of ``ToggleSplitButton`` is activated.
