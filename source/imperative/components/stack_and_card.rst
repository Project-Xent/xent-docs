==============
Stack and Card
==============

``xtk_container_create`` and ``xtk_card_create`` arrange child controls in a row or column, while ``xtk_divider_create`` and ``xtk_canvas_create`` provide visual rules and vector drawing surfaces (see :doc:`shapes_and_canvas` for ``XentDl`` drawing on ``Canvas``). Register ``flux_controls_use(&flux_ctrl_container)``, ``&flux_ctrl_card``, ``&flux_ctrl_divider``, or ``&flux_ctrl_canvas`` for the controls you use.

Basic Usage
-----------

.. code-block:: c

   XtkLocalId col = xtk_container_create(txn, xtk_ref_existing(root), &(XtkContainerProps){
       .set = XTK_CONTAINER_DIR_MASK | XTK_CONTAINER_GAP_MASK |
              XTK_CONTAINER_PL_MASK | XTK_CONTAINER_PT_MASK |
              XTK_CONTAINER_PR_MASK | XTK_CONTAINER_PB_MASK,
       .dir = XTK_STACK_COLUMN,
       .gap = 12.0f,
       .pl = 24.0f, .pt = 24.0f, .pr = 24.0f, .pb = 24.0f,
   });

   XtkLocalId card = xtk_card_create(txn, xtk_ref_local(col), &(XtkContainerProps){
       .set = XTK_CONTAINER_DIR_MASK | XTK_CONTAINER_ITEMS_MASK |
              XTK_CONTAINER_GAP_MASK | XTK_CONTAINER_PL_MASK | XTK_CONTAINER_PR_MASK,
       .dir = XTK_STACK_ROW,
       .items = XENT_FLEX_ALIGN_CENTER,
       .gap = 8.0f,
       .pl = 16.0f, .pr = 16.0f,
   });

Common Patterns
---------------

Horizontal row with spacer and divider
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Set ``grow = 1.0f`` on an inline child or an empty container to push trailing actions to the far edge, and insert ``xtk_divider_create`` between sections:

.. code-block:: c

   XtkLocalId row = xtk_container_create(txn, parent, &(XtkContainerProps){
       .set = XTK_CONTAINER_DIR_MASK | XTK_CONTAINER_ITEMS_MASK | XTK_CONTAINER_GAP_MASK,
       .dir = XTK_STACK_ROW,
       .items = XENT_FLEX_ALIGN_CENTER,
       .gap = 8.0f,
   });
   xtk_text_create(txn, xtk_ref_local(row), &(XtkTextProps){
       .set = XTK_TEXT_TEXT_MASK | XTK_TEXT_GROW_MASK,
       .text = "Storage",
       .grow = 1.0f,
   });
   xtk_button_create(txn, xtk_ref_local(row), &(XtkButtonProps){
       .set = XTK_BUTTON_TEXT_MASK,
       .text = "Manage",
   });

   xtk_divider_create(txn, parent, &(XtkLayoutProps){
       .set = XTK_LAYOUT_H_MASK,
       .h = 1.0f,
   });

Wrapping chip flow
~~~~~~~~~~~~~~~~~~

Enable ``XENT_FLEX_WRAP`` on a row container so children wrap onto new lines when width runs out:

.. code-block:: c

   XtkLocalId chips = xtk_container_create(txn, parent, &(XtkContainerProps){
       .set = XTK_CONTAINER_DIR_MASK | XTK_CONTAINER_WRAP_MASK | XTK_CONTAINER_GAP_MASK,
       .dir = XTK_STACK_ROW,
       .wrap = XENT_FLEX_WRAP,
       .gap = 8.0f,
   });

Drag source and drop target
~~~~~~~~~~~~~~~~~~~~~~~~~~~

Both ``container`` and ``card`` support OLE drag-and-drop:

.. code-block:: c

   XtkLocalId zone = xtk_card_create(txn, parent, &(XtkContainerProps){
       .set = XTK_CONTAINER_DROP_MASK | XTK_CONTAINER_H_MASK,
       .drop = XTK_DROP_COPY,
       .h = 96.0f,
   });
   xtk_card_ondropfiles(txn, xtk_ref_local(zone), on_drop_files, ctx);
   xtk_card_ondroptext(txn, xtk_ref_local(zone), on_drop_text, ctx);

Props & Events
--------------

``xtk_container_create`` and ``xtk_card_create`` accept ``XtkContainerProps`` (``XTK_CONTAINER_*_MASK``). ``xtk_divider_create`` and ``xtk_canvas_create`` accept ``XtkLayoutProps`` (``XTK_LAYOUT_*_MASK``; see :doc:`shapes_and_canvas` for ``Canvas`` display lists). For shared layout and accessibility fields, see :doc:`/imperative/transactions_and_events`.

.. list-table::
   :header-rows: 1
   :widths: 24 26 50

   * - Field / Setter
     - Type
     - Description
   * - ``dir`` / ``setdir``
     - ``XtkStackDirection``
     - ``XTK_STACK_COLUMN`` (vertical) or ``XTK_STACK_ROW`` (horizontal).
   * - ``items`` / ``setitems``
     - ``XentFlexAlign``
     - Cross-axis alignment (``START``, ``END``, ``CENTER``, ``STRETCH``, ``BASELINE``).
   * - ``justify`` / ``setjustify``
     - ``XentFlexJustify``
     - Main-axis distribution (``START``, ``END``, ``CENTER``, ``SPACE_BETWEEN``, ``SPACE_AROUND``, ``SPACE_EVENLY``).
   * - ``gap`` / ``setgap``
     - ``float``
     - Spacing between adjacent children in DIPs.
   * - ``pl``, ``pt``, ``pr``, ``pb``
     - ``float``
     - Inner padding on each side in DIPs.
   * - ``fill`` / ``setfill``
     - ``bool``
     - Expand along the parent's main axis and stretch across its cross axis.
   * - ``fitw``, ``fith``
     - ``bool``
     - Shrink-wrap width or height to content instead of stretching.
   * - ``wrap`` / ``setwrap``
     - ``XentFlexWrap``
     - ``XENT_FLEX_NO_WRAP`` or ``XENT_FLEX_WRAP``.
   * - ``drop``, ``dragtext``, ``dragfiles``
     - ``XtkDropOperation`` / ``char const *``
     - Accepted drop operation and outgoing UTF-8 text or newline-separated file paths.
   * - ``flow`` / ``setflow``
     - ``XentDirection``
     - Text and layout direction (``XENT_DIRECTION_INHERIT``, ``LTR``, ``RTL``).

.. list-table::
   :header-rows: 1
   :widths: 34 24 42

   * - Event Hook
     - Payload
     - Description
   * - ``xtk_container_ondraghover`` / ``xtk_card_ondraghover``
     - ``BOOL`` (``u.b``)
     - Pointer entered (``true``) or left (``false``) the drop target during a drag.
   * - ``xtk_container_ondropfiles`` / ``xtk_card_ondropfiles``
     - ``STRING`` (``u.string``)
     - Dropped file paths separated by ``'\n'``.
   * - ``xtk_container_ondroptext`` / ``xtk_card_ondroptext``
     - ``STRING`` (``u.string``)
     - Dropped UTF-8 plain text.
   * - ``xtk_container_ondragcompleted`` / ``xtk_card_ondragcompleted``
     - ``I32`` (``u.i32``)
     - Resulting ``XtkDropOperation`` after a drag finishes.
