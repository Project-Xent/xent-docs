Details Header
==============

``xtk_colheader`` and ``xtk_colitem`` build a File Explorer–style table header bar with click-to-sort, drag-to-resize dividers, double-click auto-fit, and drag-to-reorder columns — register ``flux_controls_use(&flux_ctrl_colheader)`` (and ``flux_controls_use(&flux_ctrl_list)`` when attached to ``xtk_list``).

Basic Usage
-----------

.. code-block:: c

   static XtkEl *table_header(XtkUi *ui, Model const *m) {
       XtkEl **cols = xtk_children_alloc(ui, COL_COUNT);
       for (int i = 0; i < COL_COUNT; i++) {
           int col = m->col_order[i];
           XtkSortDirection sort = (m->sort_col != col) ? XTK_SORT_NONE
               : m->sort_desc ? XTK_SORT_DESCENDING : XTK_SORT_ASCENDING;
           cols[i] = xtk_colitem(
               ui,
               kHeaders[col],
               (XtkColItemDesc){
                   .width   = m->col_width[col],
                   .sort    = sort,
                   .click   = xtk_msg_i(MSG_COL_SORT, col),
                   .resize  = xtk_msg_i(MSG_COL_RESIZE, col),
                   .fit     = xtk_msg_i(MSG_COL_FIT, col),
                   .reorder = (XtkMsg){.tag = MSG_COL_REORDER, .d = col},
               }
           );
       }
       return xtk_colheader(ui, cols);
   }

Common Patterns
---------------

Attaching to ``xtk_list`` and Handling Resize / Reorder
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Pass the header bar to ``XtkListDesc.header`` so it stays pinned above the virtualized rows, and size each cell in your row callback using ``m->col_width[col]``:

.. code-block:: c

   // Inside view():
   XtkEl *table = xtk_sized(
       xtk_list(
           ui,
           (XtkListDesc){
               .nitem  = m->row_count,
               .itemh  = 36.0f,
               .item   = render_table_row,
               .env    = (void *)m,
               .header = xtk_row(ui, (XtkStackDesc){.padding = {16, 0, 12, 0}}, xtk_kids(table_header(ui, m))),
           }
       ),
       NAN,
       420.0f
   );

   // Inside update():
   case MSG_COL_SORT:
       m->sort_desc = (m->sort_col == msg.i) ? !m->sort_desc : false;
       m->sort_col  = msg.i;
       break;
   case MSG_COL_RESIZE:
       // msg.i keeps the pre-filled col ID; msg.f receives the new width
       m->col_width[msg.i] = msg.f;
       break;
   case MSG_COL_REORDER:
       // msg.d keeps the pre-filled col ID; msg.i receives the destination visual index
       move_column(m->col_order, COL_COUNT, (int)msg.d, msg.i);
       break;

Notice why ``.reorder`` pre-fills ``.d = col`` instead of ``.i``: ``resize`` writes ``msg.f`` (leaving ``msg.i`` intact), whereas ``reorder`` writes the target slot index into ``msg.i`` (leaving ``msg.d`` intact).

Horizontal Scroll Synchronization with Virtualized Lists
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When total column width exceeds the viewport, place ``xtk_colheader_scroll(xtk_colheader(ui, cols), m->scroll_x, xtk_msg(MSG_SCROLL))`` above a virtualized ``xtk_list`` inside a vertical ``xtk_column``. Match the ``16px`` left and ``12px`` right padding of realized list rows by giving ``colheader`` ``ml = 16, mr = 12`` and setting ``XtkListDesc.contentw = total_col_width + 28.0f``, ``scroll_x = m->scroll_x``, and ``scroll_y = NAN`` (so vertical scroll remains uncontrolled):

.. code-block:: c

   XtkEl *hdr = xtk_colheader_scroll(xtk_colheader(ui, cols), m->scroll_x, xtk_msg(MSG_SCROLL));
   hdr = xtk_margin(hdr, (XentInsets){16, 0, 12, 0});

   XtkEl *list = xtk_list(
       ui,
       (XtkListDesc){
           .nitem    = m->row_count,
           .itemh    = 36.0f,
           .item     = render_table_row,
           .env      = (void *)m,
           .contentw = total_w + 28.0f,
           .scroll_x = m->scroll_x,
           .scroll_y = NAN,
           .scroll   = xtk_msg(MSG_SCROLL),
       }
   );

   // Inside update():
   case MSG_SCROLL:
       m->scroll_x = xtk_msg_scrollpos(msg).x;
       break;

Dragging the header, dragging column dividers or headers near edges, and holding ``Shift + Wheel`` keep ``colheader`` and ``list`` synchronized in both directions.

Descriptor Fields
-----------------

The ``label`` argument to ``xtk_colitem(ui, label, desc)`` sets the column title. For synchronized scrolling, wrap ``xtk_colheader(ui, cols)`` with ``xtk_colheader_scroll(colheader, x, scroll)`` and unpack scroll events with ``xtk_msg_scrollpos(msg)`` (``XtkScrollPos { x, y, max_x, max_y }``).

.. list-table::
   :header-rows: 1
   :widths: 20 24 56

   * - Field
     - Type
     - Description
   * - ``width``
     - ``float``
     - Column width in DIPs (defaults to ``200.0f`` when ``<= 0.0f``).
   * - ``min_width``, ``max_width``
     - ``float``
     - Drag-resize bounds in DIPs (defaults to ``50.0f`` and ``800.0f`` when ``<= 0.0f``).
   * - ``align``
     - ``XtkTextAlign``
     - Header label alignment: ``XTK_TEXT_LEFT`` (default), ``XTK_TEXT_CENTER``, ``XTK_TEXT_RIGHT``.
   * - ``sort``
     - ``XtkSortDirection``
     - Sort chevron indicator: ``XTK_SORT_NONE`` (default), ``XTK_SORT_ASCENDING``, or ``XTK_SORT_DESCENDING``.
   * - ``unsortable``
     - ``bool``
     - Disables header click sorting when ``true``.
   * - ``fixed``
     - ``bool``
     - Disables divider drag resizing when ``true``.
   * - ``click``
     - ``XtkMsg``
     - Posted when the column header is clicked to sort.
   * - ``resize``
     - ``XtkMsg``
     - Posted while dragging the column's trailing divider; ``msg.f`` is the new width in DIPs.
   * - ``fit``
     - ``XtkMsg``
     - Posted when double-clicking the trailing divider to auto-fit width.
   * - ``reorder``
     - ``XtkMsg``
     - Posted when dropping a dragged column; ``msg.i`` is the new zero-based visual slot index.
