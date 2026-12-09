SelectorBar
===========

``xtk_selector`` renders a horizontal strip of mutually exclusive pill items with an animated selection indicator for switching views or filters — register ``flux_controls_use(&flux_ctrl_selector)``.

Basic Usage
-----------

.. code-block:: c

   static XtkSelectorItem const kFilters[] = {
       {.text = "All",    .icon = "List"},
       {.text = "Music",  .icon = "MusicNote"},
       {.text = "Video",  .icon = "Video"},
       {.text = "Photos", .icon = "Pictures"},
   };

   XtkEl *filter_bar = xtk_selector(
       ui,
       (XtkSelectorBarDesc){
           .items  = kFilters,
           .nitem  = 4,
           .sel    = m->active_filter,
           .select = xtk_msg(MSG_FILTER_SELECT),
       }
   );

Common Patterns
---------------

Text-Only Items and Disabled Segments
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Leave ``XtkSelectorItem.icon = NULL`` for text-only pills, and set ``.disabled = true`` on individual items that are currently unavailable:

.. code-block:: c

   static XtkSelectorItem const kIntervals[] = {
       {.text = "24h"},
       {.text = "7d"},
       {.text = "30d"},
       {.text = "1y", .disabled = true},
   };

   XtkEl *range_bar = xtk_selector(
       ui,
       (XtkSelectorBarDesc){
           .items   = kIntervals,
           .nitem   = 4,
           .sel     = m->interval_sel,
           .select  = xtk_msg(MSG_INTERVAL),
           .version = {.ptr = kIntervals, .revision = 1},
       }
   );

Descriptor Fields
-----------------

.. list-table::
   :header-rows: 1
   :widths: 26 26 48

   * - Field
     - Type
     - Description
   * - ``XtkSelectorBarDesc.items``
     - ``XtkSelectorItem const *``
     - Array of ``nitem`` items.
   * - ``XtkSelectorBarDesc.nitem``
     - ``int``
     - Number of items in ``items``.
   * - ``XtkSelectorBarDesc.sel``
     - ``int``
     - Zero-based selected item index (``-1`` for none).
   * - ``XtkSelectorBarDesc.select``
     - ``XtkMsg``
     - Posted when selection changes; ``msg.i`` is the zero-based item index.
   * - ``XtkSelectorBarDesc.version``
     - ``XtkModelVer``
     - Optional ``{ptr, revision}`` token for static ``items`` arrays.
   * - ``XtkSelectorItem.text``
     - ``char const *``
     - Item label text.
   * - ``XtkSelectorItem.icon``
     - ``char const *``
     - Optional leading Fluent icon name or UTF-8 glyph.
   * - ``XtkSelectorItem.disabled``
     - ``bool``
     - Disables selecting this item when ``true``.

See :doc:`tab_view` for document tabs with close, add, and drag-reorder support.
