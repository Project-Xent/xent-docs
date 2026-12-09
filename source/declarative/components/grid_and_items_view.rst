GridView & ItemsView
====================

Display virtualized 2D tile collections with ``xtk_gridview`` (register ``flux_controls_use(&flux_ctrl_gridview)``) or configurable stack, uniform-grid, and wrapping flow collections with ``xtk_itemsview`` (register ``flux_controls_use(&flux_ctrl_itemsview)``).

Basic Usage
-----------

.. code-block:: c

   static XtkEl *render_tile(XtkUi *ui, void *env, int index) {
       (void)env;
       return xtk_column(
           ui,
           (XtkStackDesc){.align = XENT_FLEX_ALIGN_CENTER, .justify = XENT_FLEX_JUSTIFY_CENTER},
           xtk_kids(
               xtk_text(ui, xtk_fmt(ui, "%d", index), (XtkTextDesc){.size = 20, .weight = XTK_FONT_SEMI_BOLD}),
               xtk_text(ui, xtk_fmt(ui, "Tile %d", index), (XtkTextDesc){.size = 12})
           )
       );
   }

   XtkEl *grid = xtk_sized(
       xtk_gridview(
           ui,
           (XtkListDesc){
               .nitem  = 10000,
               .itemw  = 152.0f,
               .itemh  = 104.0f,
               .item   = render_tile,
               .sel    = m->selected_tile,
               .select = xtk_msg(MSG_TILE_SELECT),
           }
       ),
       NAN,
       420.0f
   );

Common Patterns
---------------

Grouped GridView with Sticky Section Headers
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Like :doc:`list_view`, ``xtk_gridview`` accepts ``.groups``, ``.ngroup``, and ``.group_header``. Each group starts on a new row beneath its sticky header, and 2D arrow keys step across rows and columns:

.. code-block:: c

   static int32_t const kAlbumCounts[] = {8, 14, 6};

   XtkEl *albums = xtk_sized(
       xtk_gridview(
           ui,
           (XtkListDesc){
               .itemw        = 152.0f,
               .itemh        = 104.0f,
               .item         = render_tile,
               .sel          = m->album_tile,
               .groups       = kAlbumCounts,
               .ngroup       = 3,
               .group_header = render_album_header,
               .select       = xtk_msg(MSG_ALBUM_TILE),
           }
       ),
       NAN,
       420.0f
   );

ItemsView with Flow Layout and Item Invoke
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

``xtk_itemsview`` pairs ``XtkItemsViewLayout`` with ``ItemContainer`` chrome and optional single-tap invocation (``.item_invoked_enabled = true``). Both ``xtk_gridview`` and ``xtk_itemsview`` also share ``.sel_ranges`` / ``.nsel_range`` / ``.select_ranges`` multi-selection with :doc:`list_view`:

.. code-block:: c

   XtkEl *cards = xtk_sized(
       xtk_itemsview(
           ui,
           (XtkItemsViewDesc){
               .nitem                = 24,
               .itemw                = 140.0f,
               .itemh                = 96.0f,
               .gap                  = 8.0f,
               .layout               = XTK_ITEMS_LAYOUT_FLOW,
               .item                 = render_card_cell,
               .selection_mode       = XTK_LIST_SELECT_NONE,
               .item_invoked_enabled = true,
               .invoke               = xtk_msg(MSG_CARD_INVOKED),
           }
       ),
       NAN,
       360.0f
   );

Descriptor Fields
-----------------

``xtk_gridview`` uses ``XtkListDesc`` (with ``itemw`` and ``ncol`` controlling column sizing; ``ncol = 0`` auto-fits columns to the viewport width — see :doc:`list_view`). ``xtk_itemsview`` takes ``XtkItemsViewDesc``:

.. list-table::
   :header-rows: 1
   :widths: 24 28 48

   * - Field
     - Type
     - Description
   * - ``nitem``
     - ``int``
     - Total number of items.
   * - ``itemw``, ``itemh``
     - ``float``
     - Cell width and height in DIPs.
   * - ``ncol``
     - ``int``
     - Explicit column count, or ``0`` to auto-fit columns by ``itemw``.
   * - ``gap``
     - ``float``
     - Spacing in DIPs between cells.
   * - ``item``, ``env``
     - callback, ``void *``
     - Cell builder ``XtkEl *(*)(XtkUi *, void *, int)`` and user pointer.
   * - ``layout``
     - ``XtkItemsViewLayout``
     - ``XTK_ITEMS_LAYOUT_STACK_V`` (default), ``XTK_ITEMS_LAYOUT_STACK_H``, ``XTK_ITEMS_LAYOUT_UNIFORM_GRID``, or ``XTK_ITEMS_LAYOUT_FLOW``.
   * - ``selection_mode``, ``sel``
     - ``XtkListSelMode``, ``int``
     - Selection mode and zero-based selected index (``-1`` for none).
   * - ``item_invoked_enabled``
     - ``bool``
     - Fires ``invoke`` on click/tap or ``Enter``.
   * - ``select``, ``invoke``
     - ``XtkMsg``
     - Posted on selection change or invocation; ``msg.i`` is the zero-based item index.
   * - ``sel_ranges``, ``nsel_range``, ``select_ranges``
     - ``XtkSelRange const *``, ``int``, ``XtkMsg``
     - Controlled sorted ``[first, last]`` multi-selection intervals and interval change notification (see :doc:`list_view`).
   * - ``contentw``, ``scroll_x``, ``scroll_y``, ``scroll``
     - ``float``, ``XtkMsg``
     - Horizontal content width, controlled scroll offsets (``NAN`` leaves an axis uncontrolled), and ``XtkScrollPos`` scroll notification.
