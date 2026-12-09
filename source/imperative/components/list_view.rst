========
ListView
========

``xtk_list_create`` and ``xtk_listbox_create`` render single-selection or multi-selection scrollable lists with window virtualization and optional sticky group headers. Register ``flux_controls_use(&flux_ctrl_list)`` or ``flux_controls_use(&flux_ctrl_listbox)`` (both automatically register ``scroll``, ``listitem``, and ``groupheader``).

Basic Usage
-----------

For small static lists, create ``xtk_listitem_create`` children directly inside ``xtk_list_create``:

.. code-block:: c

   XtkLocalId list = xtk_list_create(txn, parent, &(XtkListProps){
       .set = XTK_LIST_NITEM_MASK | XTK_LIST_ITEMH_MASK |
              XTK_LIST_SEL_MASK | XTK_LIST_H_MASK,
       .nitem = 3,
       .itemh = 40.0f,
       .sel = 0,
       .h = 180.0f,
   });
   xtk_list_onselect(txn, xtk_ref_local(list), on_row_selected, ctx);

   char const *labels[] = {"Build", "Test", "Package"};
   for (int i = 0; i < 3; i++) {
       XtkLocalId row = xtk_listitem_create(txn, xtk_ref_local(list), NULL);
       xtk_text_create(txn, xtk_ref_local(row), &(XtkTextProps){
           .set = XTK_TEXT_TEXT_MASK,
           .text = labels[i],
       });
   }

Common Patterns
---------------

Virtualizing 100,000 rows with ``onrealize``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

For large datasets, set ``nitem`` and ``itemh``, subscribe to ``xtk_list_onrealize``, keep only child controls inside the visible ``[first..last]`` window, and set ``XTK_PROP_REALIZED_FIRST`` (``xtk_list_setfirst``) to ``first``:

.. code-block:: c

   static uint32_t on_list_realize(void *user, XtkEvent const *e) {
       VirtList *vl = user;
       int32_t first = e->payload.u.window.first;
       int32_t last = e->payload.u.window.last;

       XtkTxn txn;
       xtk_txn_begin(&vl->scene, &txn);

       // 1. Drop previously realized rows outside [first..last]
       for (int32_t i = vl->first; i <= vl->last; i++) {
           if (i < first || i > last) {
               xtk_txn_drop(&txn, xtk_ref_existing(vl->slots[i - vl->first]));
           }
       }

       // 2. Create missing rows at the leading or trailing edge and set REALIZED_FIRST
       XtkNodeRef anchor = (vl->first >= first && vl->first <= last)
           ? xtk_ref_existing(vl->slots[0])
           : (XtkNodeRef){0};
       for (int32_t i = first; i <= last; i++) {
           if (i >= vl->first && i <= vl->last) continue;
           XtkNodeRef before = (i < vl->first) ? anchor : (XtkNodeRef){0};
           XtkLocalId item = xtk_txn_create(&txn, XTK_CTRL_LISTITEM,
               xtk_ref_existing(vl->list), before, NULL, 0);
           char buf[32];
           int n = snprintf(buf, sizeof(buf), "Row #%d", (int)i);
           xtk_text_create(&txn, xtk_ref_local(item), &(XtkTextProps){
               .set = XTK_TEXT_TEXT_MASK, .text = buf, .text_len = (uint32_t)n,
           });
           // Record `item` token to resolve from XtkBatchResult after commit
       }
       xtk_txn_set(&txn, xtk_ref_existing(vl->list), XTK_PROP_REALIZED_FIRST,
           (XtkValue){.kind = XTK_VALUE_I32, .u.i32 = first}, (XtkChangeStamp){0});

       XtkBatchResult *res = xtk_txn_commit(&txn, NULL);
       // Resolve new XtkLocalId tokens into vl->slots[...] and update vl->first / vl->last
       xtk_batchresult_destroy(res);
       return XTK_EVENT_HANDLED;
   }

Multi-selection intervals and marquee selection
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Set ``.mode = XTK_LIST_SELECT_EXTENDED`` (or ``MULTIPLE``) and ``.rectsel = true``, then subscribe to ``xtk_list_onselectranges`` to receive the sorted disjoint closed ``XtkSelRange`` intervals on every click, keyboard shortcut (``Ctrl+A``), or drag-box selection. You can also query, test, or overwrite the selection intervals at any time via ``xtk_ctrl_selranges``, ``xtk_ctrl_selected``, and ``xtk_ctrl_setselranges`` (or ``xtk_txn_setselranges``):

.. code-block:: c

   static uint32_t on_ranges_changed(void *user, XtkEvent const *e) {
       // `e->payload.u.ranges.data` borrows host storage for this callback only.
       XtkSelRange const *ranges = e->payload.u.ranges.data;
       uint32_t           count  = e->payload.u.ranges.count;
       uint32_t           total  = xtk_selranges_count(ranges, count);
       int32_t            lead   = e->payload.u.ranges.lead;
       (void)user;
       (void)total;
       (void)lead;
       return XTK_EVENT_HANDLED;
   }

   // Query live intervals from the scene (borrows storage until the next selection mutation):
   XtkSelRange const *cur = NULL;
   uint32_t ncur = xtk_ctrl_selranges(scene, list_ctrl, &cur);
   bool has_row2 = xtk_ctrl_selected(scene, list_ctrl, 2);

   // Replace selection with [1..3, 6..7] programmatically (or pass NULL, 0 to clear):
   static XtkSelRange const kPreset[] = {{1, 3}, {6, 7}};
   xtk_ctrl_setselranges(scene, list_ctrl, kPreset, 2u, (XtkChangeStamp){0});

Sticky group headers
~~~~~~~~~~~~~~~~~~~~

Pass an ``int32_t`` array of group sizes via ``XTK_PROP_GROUPS`` (``XTK_VALUE_BYTES``) and set ``nitem`` to ``total_items + group_count``. Inside ``onrealize``, call ``xtk_list_row(group_sizes, group_count, row_idx)``: when ``at.item < 0``, create a ``XTK_CTRL_GROUPHEADER`` (``xtk_groupheader_create``) for ``at.group``; otherwise create a ``XTK_CTRL_LISTITEM`` for ``at.item``.

Props & Events
--------------

``xtk_list_create`` and ``xtk_listbox_create`` accept ``XtkListProps`` (``XTK_LIST_*_MASK``). Item wrappers use ``xtk_listitem_create`` (``XtkItemProps``) and ``xtk_groupheader_create`` (``XtkLayoutProps``). For shared layout and accessibility fields, see :doc:`/imperative/transactions_and_events`.

.. list-table::
   :header-rows: 1
   :widths: 30 22 48

   * - Field / Setter
     - Type
     - Description
   * - ``nitem`` / ``setnitem``
     - ``int32_t``
     - Total logical row count (including group headers when ``XTK_PROP_GROUPS`` is set).
   * - ``itemh`` / ``setitemh``
     - ``float``
     - Fixed row height in DIPs (omit or ``0`` for variable-height rows).
   * - ``sel`` / ``setsel``
     - ``int32_t``
     - Zero-based selected item index (``-1`` for none).
   * - ``mode`` / ``setmode``
     - ``XtkListSelMode``
     - ``XTK_LIST_SELECT_SINGLE``, ``NONE``, ``MULTIPLE``, or ``EXTENDED``.
   * - ``first`` / ``setfirst``
     - ``int32_t``
     - Flat index of the first realized row child (``XTK_PROP_REALIZED_FIRST``).
   * - ``rectsel`` / ``setrectsel``
     - ``bool``
     - Enables marquee drag-rectangle multi-selection.
   * - ``XTK_PROP_SELECTED_RANGES`` (``selranges`` / ``setselranges`` / ``selected``)
     - ``XtkSelRange[]``
     - Read via ``xtk_ctrl_selranges`` / ``xtk_ctrl_selected``; write via ``xtk_txn_setselranges`` / ``xtk_ctrl_setselranges``.
   * - ``contentw`` / ``setcontentw``
     - ``float``
     - Explicit horizontal content width in DIPs (e.g., to align scrolling with :doc:`details_header`).
   * - ``x``, ``y`` / ``setx``, ``sety``
     - ``float``
     - Horizontal and vertical scroll offsets in DIPs.
   * - ``enabled`` / ``setenabled``
     - ``bool``
     - Enables or disables selection and keyboard navigation.

.. list-table::
   :header-rows: 1
   :widths: 34 24 42

   * - Event Hook
     - Payload
     - Description
   * - ``xtk_list_onrealize`` / ``xtk_listbox_onrealize``
     - ``WINDOW`` (``u.window``)
     - Fires with ``first`` and ``last`` visible row indices as the viewport scrolls or resizes.
   * - ``xtk_list_onselect`` / ``xtk_listbox_onselect``
     - ``I32`` (``u.i32``)
     - Fires with the newly selected lead item index.
   * - ``xtk_list_onselectranges`` / ``xtk_listbox_onselectranges``
     - ``RANGES`` (``u.ranges``)
     - Fires with sorted ``[first, last]`` selection intervals ``data``, ``count``, and ``lead`` in multi-select modes.
   * - ``xtk_list_oninvoke`` / ``xtk_listbox_oninvoke``
     - ``I32`` / ``NONE``
     - Fires when an item is activated.
   * - ``xtk_list_onscroll`` / ``xtk_listbox_onscroll``
     - ``SCROLL`` (``u.scroll``)
     - Fires with ``{x, y, max_x, max_y}`` when the viewport scrolls.
