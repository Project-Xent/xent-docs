===================
Grid and Items View
===================

``xtk_gridview_create`` arranges selectable tiles in a 2D wrapping grid, ``xtk_itemsview_create`` adds gap spacing and explicit item-invocation toggles, and ``xtk_repeater_create`` virtualizes items without selection chrome. Register ``&flux_ctrl_gridview``, ``&flux_ctrl_itemsview``, or ``&flux_ctrl_repeater``.

Basic Usage
-----------

.. code-block:: c

   XtkLocalId grid = xtk_gridview_create(txn, parent, &(XtkListProps){
       .set = XTK_LIST_NITEM_MASK | XTK_LIST_ITEMW_MASK |
              XTK_LIST_ITEMH_MASK | XTK_LIST_MODE_MASK | XTK_LIST_GROW_MASK,
       .nitem = 24,
       .itemw = 140.0f,
       .itemh = 110.0f,
       .mode = XTK_LIST_SELECT_SINGLE,
       .grow = 1.0f,
   });
   xtk_gridview_onselect(txn, xtk_ref_local(grid), on_tile_selected, ctx);
   xtk_gridview_onrealize(txn, xtk_ref_local(grid), on_grid_realize, ctx);

Common Patterns
---------------

ItemsView with tile gap and item invocation
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Use ``xtk_itemsview_create`` when you want uniform cell ``gap`` spacing and separate selection vs. Enter / double-click ``oninvoke`` behavior (``invoked = true``):

.. code-block:: c

   XtkLocalId iv = xtk_itemsview_create(txn, parent, &(XtkItemsViewProps){
       .set = XTK_ITEMSVIEW_NITEM_MASK | XTK_ITEMSVIEW_ITEMW_MASK |
              XTK_ITEMSVIEW_ITEMH_MASK | XTK_ITEMSVIEW_GAP_MASK |
              XTK_ITEMSVIEW_MODE_MASK | XTK_ITEMSVIEW_INVOKED_MASK |
              XTK_ITEMSVIEW_GROW_MASK,
       .nitem = 1000,
       .itemw = 160.0f,
       .itemh = 120.0f,
       .gap = 8.0f,
       .mode = XTK_LIST_SELECT_MULTIPLE,
       .invoked = true,
       .grow = 1.0f,
   });
   xtk_itemsview_onselect(txn, xtk_ref_local(iv), on_item_selected, ctx);
   xtk_itemsview_onselectranges(txn, xtk_ref_local(iv), on_item_ranges, ctx);
   xtk_itemsview_oninvoke(txn, xtk_ref_local(iv), on_item_invoked, ctx);
   xtk_itemsview_onrealize(txn, xtk_ref_local(iv), on_items_realize, ctx);

Both ``GridView`` and ``ItemsView`` share ``xtk_ctrl_selranges``, ``xtk_ctrl_selected``, and ``xtk_ctrl_setselranges`` with :doc:`list_view`.

Chrome-free ItemsRepeater
~~~~~~~~~~~~~~~~~~~~~~~~~

``xtk_repeater_create`` uses the same ``onrealize`` window callback as :doc:`list_view` without selection borders, focus rings, or list-item padding:

.. code-block:: c

   XtkLocalId rep = xtk_repeater_create(txn, parent, &(XtkListProps){
       .set = XTK_LIST_NITEM_MASK | XTK_LIST_ITEMH_MASK | XTK_LIST_GROW_MASK,
       .nitem = 5000,
       .itemh = 32.0f,
       .grow = 1.0f,
   });
   xtk_repeater_onrealize(txn, xtk_ref_local(rep), on_repeater_realize, ctx);

Props & Events
--------------

``xtk_gridview_create`` and ``xtk_repeater_create`` accept ``XtkListProps`` (``XTK_LIST_*_MASK``). ``xtk_itemsview_create`` accepts ``XtkItemsViewProps`` (``XTK_ITEMSVIEW_*_MASK``). Realized slot children use ``xtk_listitem_create`` (and ``xtk_groupheader_create`` when ``XTK_PROP_GROUPS`` is set on ``GridView``). For shared layout and accessibility fields, see :doc:`/imperative/transactions_and_events`.

.. list-table::
   :header-rows: 1
   :widths: 30 22 48

   * - Field / Setter
     - Type
     - Description
   * - ``nitem`` / ``setnitem``
     - ``int32_t``
     - Total logical item count.
   * - ``itemw``, ``itemh``
     - ``float``
     - Cell width and height in DIPs.
   * - ``ncol`` / ``setncol``
     - ``int32_t``
     - Fixed column count (``0`` auto-fits columns from viewport width and ``itemw``).
   * - ``gap`` / ``xtk_itemsview_setgap``
     - ``float``
     - Spacing between cells in DIPs on ``ItemsView``.
   * - ``sel`` / ``setsel``
     - ``int32_t``
     - Selected item index (``-1`` for none).
   * - ``mode`` / ``setmode``
     - ``XtkListSelMode``
     - ``XTK_LIST_SELECT_SINGLE``, ``NONE``, ``MULTIPLE``, or ``EXTENDED``.
   * - ``invoked`` / ``xtk_itemsview_setinvoked``
     - ``bool``
     - Enables ``xtk_itemsview_oninvoke`` on click / Enter.
   * - ``first`` / ``setfirst``
     - ``int32_t``
     - Index of the first realized slot child (``XTK_PROP_REALIZED_FIRST``).
   * - ``rectsel`` / ``xtk_gridview_setrectsel``
     - ``bool``
     - Enables drag-rectangle selection on ``GridView``.

.. list-table::
   :header-rows: 1
   :widths: 36 24 40

   * - Event Hook
     - Payload
     - Description
   * - ``xtk_gridview_onrealize`` / ``xtk_itemsview_onrealize`` / ``xtk_repeater_onrealize``
     - ``WINDOW`` (``u.window``)
     - Fires with ``first`` and ``last`` visible cell indices.
   * - ``xtk_gridview_onselect`` / ``xtk_itemsview_onselect``
     - ``I32`` (``u.i32``)
     - Fires with the newly selected lead cell index.
   * - ``xtk_gridview_onselectranges`` / ``xtk_itemsview_onselectranges``
     - ``RANGES`` (``u.ranges``)
     - Fires with sorted ``[first, last]`` selection intervals ``data``, ``count``, and ``lead`` in multi-select modes.
   * - ``xtk_gridview_oninvoke`` / ``xtk_itemsview_oninvoke``
     - ``I32`` (``u.i32``)
     - Fires when an item is invoked.
   * - ``xtk_gridview_onscroll`` / ``xtk_itemsview_onscroll``
     - ``SCROLL`` (``u.scroll``)
     - Fires with ``{x, y, max_x, max_y}`` when the viewport scrolls.
