ListView, ListBox & ItemsRepeater
=================================

Render virtualized vertical lists of any size with ``xtk_list`` (``flux_controls_use(&flux_ctrl_list)``), bordered selection lists with ``xtk_listbox`` (``flux_controls_use(&flux_ctrl_listbox)``), or selection-free virtualized item stacks with ``xtk_repeater`` (``flux_controls_use(&flux_ctrl_repeater)``).

Basic Usage
-----------

.. code-block:: c

   static XtkEl *render_row(XtkUi *ui, void *env, int index) {
       Model const *m = env;
       return xtk_row(
           ui,
           (XtkStackDesc){.gap = 12, .align = XENT_FLEX_ALIGN_CENTER},
           xtk_kids(
               xtk_text(ui, xtk_fmt(ui, "#%d", index), (XtkTextDesc){.size = 12}),
               xtk_text(ui, m->entries[index].title, (XtkTextDesc){0})
           )
       );
   }

   XtkEl *list = xtk_sized(
       xtk_list(
           ui,
           (XtkListDesc){
               .nitem  = 100000,
               .itemh  = 40.0f,
               .item   = render_row,
               .env    = (void *)m,
               .sel    = m->selected_row,
               .select = xtk_msg(MSG_ROW_SELECT),
           }
       ),
       NAN,
       420.0f
   );

Common Patterns
---------------

Sticky Group Headers, ``xtk_list_row``, and ``XtkModelVer``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Pass ``.groups`` (an array of ``ngroup`` item counts per group) and ``.group_header`` to pin sticky section headers while scrolling. ``xtk_list`` computes ``nitem`` as the sum of ``groups``. Use ``xtk_list_row(groups, ngroup, flat_row)`` to map a combined row index to ``{group, item}`` (``item == -1`` indicates a group header row), and set ``.version`` so ``groups`` and ``names`` are not re-copied when unchanged:

.. code-block:: c

   static XtkEl *section_header(XtkUi *ui, void *env, int group) {
       (void)env;
       return xtk_text(ui, xtk_fmt(ui, "%c", 'A' + group), (XtkTextDesc){0});
   }

   XtkEl *contacts = xtk_sized(
       xtk_list(
           ui,
           (XtkListDesc){
               .item         = contact_row,
               .env          = (void *)m,
               .sel          = m->contact_sel,
               .groups       = m->group_counts,
               .ngroup       = 26,
               .group_header = section_header,
               .names        = m->contact_names,
               .nname        = m->contact_count,
               .version      = {.ptr = m->contact_names, .revision = m->contacts_rev},
               .select       = xtk_msg(MSG_CONTACT_SELECT),
           }
       ),
       NAN,
       360.0f
   );

Extended Multi-Selection and Reading ``XtkSelRange`` Intervals
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

For multi-selection with ``Ctrl+click``, ``Shift+click``, ``Ctrl+A``, and rubber-band drag selection, set ``.sel_mode = XTK_LIST_SELECT_EXTENDED`` (or ``MULTIPLE``), ``.rect_select = true``, and bind ``.select_ranges`` to receive an array of sorted, disjoint closed ``XtkSelRange { int32_t first; int32_t last; }`` intervals (avoiding :math:`O(N)` index copies on 100,000-row lists). Pass ``.sel_ranges`` / ``.nsel_range`` when resetting or preselecting ranges from your model:

.. code-block:: c

   // Inside view():
   XtkEl *multi = xtk_sized(
       xtk_list(
           ui,
           (XtkListDesc){
               .nitem         = m->note_count,
               .itemh         = 40.0f,
               .item          = note_row,
               .env           = (void *)m,
               .sel_mode      = XTK_LIST_SELECT_EXTENDED,
               .rect_select   = true,
               .sel_ranges    = m->sel_nrange > 0 ? m->sel_ranges : NULL,
               .nsel_range    = m->sel_nrange,
               .select        = xtk_msg(MSG_LEAD_ROW),
               .select_ranges = xtk_msg(MSG_SEL_RANGES),
           }
       ),
       NAN,
       400.0f
   );

   // Inside update():
   case MSG_SEL_RANGES: {
       // `msg.ptr` borrows the host slice for the duration of update().
       XtkSelRange const *ranges = (XtkSelRange const *)msg.ptr;
       uint32_t           nrange = msg.i > 0 ? (uint32_t)msg.i : 0u;
       uint32_t           total  = xtk_selranges_count(ranges, nrange);
       bool               has_row2 = xtk_selranges_has(ranges, nrange, 2);
       int                lead   = (int)msg.d;
       m->sel_nrange = nrange > 16u ? 16 : (int)nrange;
       if (m->sel_nrange > 0) memcpy(m->sel_ranges, ranges, (size_t)m->sel_nrange * sizeof(*ranges));
       break;
   }

Use ``xtk_selranges_count`` to total selected items across intervals and ``xtk_selranges_has`` for :math:`O(\log R)` binary-search membership checks.

Variable-Height Rows
~~~~~~~~~~~~~~~~~~~~

Leave ``.itemh = 0.0f`` when rows wrap multiline text — realized rows are measured dynamically as you scroll:

.. code-block:: c

   XtkEl *notes = xtk_sized(
       xtk_list(ui, (XtkListDesc){.nitem = m->note_count, .item = note_row, .sel = -1}),
       NAN,
       360.0f
   );

Descriptor Fields
-----------------

``xtk_list``, ``xtk_listbox``, and ``xtk_repeater`` all take ``XtkListDesc``:

.. list-table::
   :header-rows: 1
   :widths: 22 28 50

   * - Field
     - Type
     - Description
   * - ``nitem``
     - ``int``
     - Total item count (computed automatically from ``groups`` when ``ngroup > 0``).
   * - ``itemh``
     - ``float``
     - Fixed row height in DIPs, or ``0.0f`` to measure variable-height rows on demand.
   * - ``item``
     - ``XtkEl *(*)(XtkUi *, void *, int)``
     - Callback invoked only for visible rows in the viewport.
   * - ``env``
     - ``void *``
     - User context pointer forwarded to ``item`` and ``group_header``.
   * - ``sel_mode``
     - ``XtkListSelMode``
     - ``XTK_LIST_SELECT_SINGLE`` (default), ``XTK_LIST_SELECT_NONE``, ``XTK_LIST_SELECT_MULTIPLE``, or ``XTK_LIST_SELECT_EXTENDED``.
   * - ``sel``
     - ``int``
     - Zero-based selected item index (``-1`` for none).
   * - ``select``, ``invoke``
     - ``XtkMsg``
     - Posted on selection change or item activation; ``msg.i`` is the zero-based item index.
   * - ``sel_ranges``, ``nsel_range``
     - ``XtkSelRange const *``, ``int``
     - Controlled sorted closed ``[first, last]`` selection intervals in ``MULTIPLE`` / ``EXTENDED`` modes.
   * - ``select_ranges``
     - ``XtkMsg``
     - Posted on multi-selection or marquee changes; ``msg.ptr`` borrows ``XtkSelRange const *``, ``msg.i`` is interval count, and ``(int)msg.d`` is the lead index.
   * - ``header``
     - ``XtkEl *``
     - Optional pinned header element above the rows (see :doc:`details_header`).
   * - ``groups``, ``ngroup``, ``group_header``
     - ``int32_t const *``, ``int``, callback
     - Per-group item counts and sticky group header builder (``xtk_list``).
   * - ``rect_select``
     - ``bool``
     - Enables drag-rectangle selection in ``MULTIPLE`` and ``EXTENDED`` modes.
   * - ``contentw``, ``scroll_x``, ``scroll_y``, ``scroll``
     - ``float``, ``XtkMsg``
     - Horizontal content width, controlled scroll offsets (``NAN`` leaves an axis uncontrolled), and ``XtkScrollPos`` scroll notification (see :doc:`details_header`).
   * - ``names``, ``nname``
     - ``char const *const *``, ``int``
     - Optional accessible names for unrealized rows and keyboard type-ahead.
   * - ``version``
     - ``XtkModelVer``
     - Optional ``{ptr, revision}`` token skipping ``groups`` and ``names`` copies when unchanged.
