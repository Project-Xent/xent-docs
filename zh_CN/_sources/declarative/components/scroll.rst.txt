ScrollView & ScrollBar
======================

Wrap overflowing layouts in a scrollable viewport with ``xtk_scroll`` (register ``flux_controls_use(&flux_ctrl_scroll)``), or place a standalone range scroll bar with ``xtk_scroll_bar`` (register ``flux_controls_use(&flux_ctrl_scrollbar)``).

Basic Usage
-----------

.. code-block:: c

   XtkEl *page = xtk_grow(
       xtk_scroll(
           ui,
           (XtkScrollDesc){0},
           xtk_kids(
               xtk_column(
                   ui,
                   (XtkStackDesc){.gap = 16, .padding = {24, 20, 24, 20}, .align = XENT_FLEX_ALIGN_STRETCH},
                   xtk_kids(section_a, section_b, section_c)
               )
           )
       ),
       1.0f
   );

Common Patterns
---------------

Observing and Driving Scroll Offset
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Bind ``.scroll`` on ``XtkScrollDesc`` to receive scroll updates and drive ``.x`` / ``.y`` from your model. The posted ``XtkMsg`` sets ``msg.f`` to the current vertical offset ``y``, ``msg.d`` to ``max_y``, and ``msg.b`` to ``true`` when scrolled to the bottom:

.. code-block:: c

   XtkEl *feed = xtk_scroll(
       ui,
       (XtkScrollDesc){
           .y      = m->scroll_y,
           .scroll = xtk_msg(MSG_FEED_SCROLL),
       },
       xtk_kids(feed_content)
   );

Standalone ScrollBar
~~~~~~~~~~~~~~~~~~~~

``xtk_scroll_bar`` reports user scroll requests over a numeric range without moving any content on its own — use it for custom canvases, hex viewers, or timeline scrubbers:

.. code-block:: c

   XtkEl *hbar = xtk_sized(
       xtk_scroll_bar(
           ui,
           (XtkScrollBarDesc){
               .horizontal   = true,
               .max          = 1000.0,
               .value        = m->offset,
               .viewport     = 200.0,
               .small_change = 10.0,
               .large_change = 200.0,
               .change       = xtk_msg(MSG_TIMELINE_SCROLL),
           }
       ),
       360.0f,
       NAN
   );

Descriptor Fields
-----------------

``XtkScrollDesc`` (``xtk_scroll``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 20 20 60

   * - Field
     - Type
     - Description
   * - ``x``, ``y``
     - ``float``
     - Requested horizontal and vertical scroll offsets in DIPs (applied when ``scroll`` is bound).
   * - ``scroll``
     - ``XtkMsg``
     - Posted on scroll: ``msg.f`` = ``y``, ``msg.d`` = ``max_y``, ``msg.b`` = at bottom.

``XtkScrollBarDesc`` (``xtk_scroll_bar``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 20 20 60

   * - Field
     - Type
     - Description
   * - ``horizontal``
     - ``bool``
     - ``false`` for vertical (default), ``true`` for horizontal.
   * - ``min``, ``max``
     - ``double``
     - Scrollable range bounds (defaults to ``0.0``..``100.0`` when both are ``0.0``).
   * - ``value``
     - ``double``
     - Current thumb position within ``[min, max]``.
   * - ``viewport``
     - ``double``
     - Visible viewport extent in the same units as ``min``..``max`` (controls thumb length).
   * - ``small_change``, ``large_change``
     - ``double``
     - Line-button step (default ``1.0``) and track page step (default ``10.0``).
   * - ``disabled``
     - ``bool``
     - Disables interaction when ``true``.
   * - ``change``
     - ``XtkMsg``
     - Posted when the user drags or steps the bar; ``msg.d`` holds the new ``double`` value.

See :doc:`/declarative/basics` for shared element wrappers.
