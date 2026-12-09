==============
Details Header
==============

``xtk_colheader_create`` and ``xtk_colitem_create`` render a table column header bar with click-to-sort arrows, drag-to-resize dividers, double-click auto-fit, and drag-to-reorder columns. Register ``flux_controls_use(&flux_ctrl_colheader)`` (which automatically registers ``colitem``).

Basic Usage
-----------

.. code-block:: c

   XtkLocalId hdr = xtk_colheader_create(txn, parent, NULL);

   XtkLocalId col_name = xtk_colitem_create(txn, xtk_ref_local(hdr), &(XtkColumnProps){
       .set = XTK_COLUMN_TEXT_MASK | XTK_COLUMN_W_MASK | XTK_COLUMN_MINW_MASK |
              XTK_COLUMN_RESIZABLE_MASK | XTK_COLUMN_SORT_MASK,
       .text = "Name",
       .w = 220.0f,
       .minw = 100.0f,
       .resizable = true,
       .sort = XTK_SORT_ASCENDING,
   });
   xtk_colitem_oninvoke(txn, xtk_ref_local(col_name), on_sort_name, ctx);
   xtk_colitem_onresize(txn, xtk_ref_local(col_name), on_resize_name, ctx);

   XtkLocalId col_size = xtk_colitem_create(txn, xtk_ref_local(hdr), &(XtkColumnProps){
       .set = XTK_COLUMN_TEXT_MASK | XTK_COLUMN_W_MASK |
              XTK_COLUMN_ALIGN_MASK | XTK_COLUMN_RESIZABLE_MASK,
       .text = "Size",
       .w = 100.0f,
       .align = XTK_TEXT_RIGHT,
       .resizable = true,
   });
   xtk_colitem_oninvoke(txn, xtk_ref_local(col_size), on_sort_size, ctx);

Common Patterns
---------------

Sticky table header inside a ListView
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Parent ``xtk_colheader_create`` (wrapped in a row container) as the first child of ``xtk_list_create`` before any ``xtk_listitem_create`` rows so the header pins to the top of the list viewport while rows scroll underneath:

.. code-block:: c

   XtkLocalId list = xtk_list_create(txn, parent, &(XtkListProps){
       .set = XTK_LIST_NITEM_MASK | XTK_LIST_ITEMH_MASK | XTK_LIST_GROW_MASK,
       .nitem = row_count,
       .itemh = 36.0f,
       .grow = 1.0f,
   });
   XtkLocalId hdr_wrap = xtk_container_create(txn, xtk_ref_local(list), &(XtkContainerProps){
       .set = XTK_CONTAINER_DIR_MASK,
       .dir = XTK_STACK_ROW,
   });
   XtkLocalId hdr = xtk_colheader_create(txn, xtk_ref_local(hdr_wrap), NULL);

Handling resize, auto-fit, and column reorder
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Update matching cell widths inside realized rows when ``onresize`` or ``onfit`` fires, and permute your column order array on ``onreorder``:

.. code-block:: c

   static uint32_t on_col_resized(void *user, XtkEvent const *e) {
       ColCtx *col = user;
       col->width = e->payload.u.f32; // New width in DIPs
       // Resize cells in realized rows to col->width
       return XTK_EVENT_HANDLED;
   }

   static uint32_t on_col_reordered(void *user, XtkEvent const *e) {
       ColCtx *col = user;
       int32_t target_idx = e->payload.u.i32;
       (void)col;
       (void)target_idx;
       return XTK_EVENT_HANDLED;
   }

Horizontal Scroll Sync with ListView
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Place ``xtk_colheader_create`` above ``xtk_list_create`` when columns overflow horizontally, subscribe to ``xtk_colheader_onscroll`` and ``xtk_list_onscroll``, and push ``e->payload.u.scroll.x`` back via ``xtk_colheader_setx`` and ``xtk_list_setx``. Set ``contentw`` on ``xtk_list_create`` (total column widths plus row horizontal padding) so the list's horizontal scrollbar spans the full table width.

Props & Events
--------------

``xtk_colheader_create`` accepts ``XtkColHeaderProps`` (``XTK_COLHEADER_*_MASK``). ``xtk_colitem_create`` accepts ``XtkColumnProps`` (``XTK_COLUMN_*_MASK``). For shared layout and accessibility fields, see :doc:`/imperative/transactions_and_events`.

.. list-table::
   :header-rows: 1
   :widths: 30 22 48

   * - Field / Setter
     - Type
     - Description
   * - ``text`` / ``xtk_colitem_settext``
     - ``char const *``
     - Column header title.
   * - ``w``, ``minw``, ``maxw``
     - ``float``
     - Current, minimum, and maximum column widths in DIPs.
   * - ``align`` / ``xtk_colitem_setalign``
     - ``XtkTextAlign``
     - ``XTK_TEXT_LEFT``, ``CENTER``, ``RIGHT``, or ``JUSTIFY``.
   * - ``sort`` / ``xtk_colitem_setsort``
     - ``XtkSortDirection``
     - ``XTK_SORT_NONE``, ``XTK_SORT_ASCENDING``, or ``XTK_SORT_DESCENDING``.
   * - ``resizable`` / ``xtk_colitem_setresizable``
     - ``bool``
     - Allows dragging the trailing column divider when ``true``.
   * - ``enabled`` / ``xtk_colitem_setenabled``
     - ``bool``
     - Controls whether clicking the column header triggers sorting (``false`` makes it unsortable).
   * - ``x`` / ``xtk_colheader_setx``
     - ``float``
     - Controlled horizontal scroll offset on ``colheader`` in DIPs.

.. list-table::
   :header-rows: 1
   :widths: 34 22 44

   * - Event Hook
     - Payload
     - Description
   * - ``xtk_colheader_onscroll``
     - ``SCROLL`` (``u.scroll``)
     - Fires when the column header scrolls horizontally (e.g., via ``Shift + Wheel`` or edge auto-scroll).
   * - ``xtk_colitem_oninvoke``
     - ``NONE``
     - Fires when the column header button is clicked to toggle sort order.
   * - ``xtk_colitem_onresize``
     - ``F32`` (``u.f32``)
     - Fires with the new width in DIPs as the divider is dragged.
   * - ``xtk_colitem_onfit``
     - ``NONE``
     - Fires when the user double-clicks the trailing divider to auto-fit content.
   * - ``xtk_colitem_onreorder``
     - ``I32`` (``u.i32``)
     - Fires with the destination column index when dragged to a new position.
