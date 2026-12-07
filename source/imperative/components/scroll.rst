======
Scroll
======

``xtk_scroll_create`` wraps child controls in a scrollable flex viewport, while ``xtk_scrollbar_create`` provides a standalone scroll bar track. Register ``flux_controls_use(&flux_ctrl_scroll)`` and, if needed, ``flux_controls_use(&flux_ctrl_scrollbar)``.

Basic Usage
-----------

.. code-block:: c

   static uint32_t on_scrolled(void *user, XtkEvent const *e) {
       (void)user;
       float y = e->payload.u.scroll.y;
       float max_y = e->payload.u.scroll.max_y;
       (void)y;
       (void)max_y;
       return XTK_EVENT_HANDLED;
   }

   XtkLocalId sc = xtk_scroll_create(txn, xtk_ref_existing(root), &(XtkScrollProps){
       .set = XTK_SCROLL_DIR_MASK | XTK_SCROLL_GAP_MASK | XTK_SCROLL_GROW_MASK |
              XTK_SCROLL_PL_MASK | XTK_SCROLL_PR_MASK,
       .dir = XTK_STACK_COLUMN,
       .gap = 8.0f,
       .grow = 1.0f,
       .pl = 16.0f,
       .pr = 16.0f,
   });
   xtk_scroll_onscroll(txn, xtk_ref_local(sc), on_scrolled, NULL);

Common Patterns
---------------

Programmatic scroll jump
~~~~~~~~~~~~~~~~~~~~~~~~

Update the scroll offset on a committed ``XtkCtrl`` handle with ``xtk_scroll_sety`` or ``xtk_scroll_setx``:

.. code-block:: c

   // Scroll back to the top
   xtk_scroll_sety(scene, scroll_ctrl, 0.0f, (XtkChangeStamp){0});

Horizontal strip
~~~~~~~~~~~~~~~~

Set ``dir = XTK_STACK_ROW`` to lay out items horizontally and scroll along the X axis:

.. code-block:: c

   XtkLocalId strip = xtk_scroll_create(txn, parent, &(XtkScrollProps){
       .set = XTK_SCROLL_DIR_MASK | XTK_SCROLL_GAP_MASK | XTK_SCROLL_H_MASK,
       .dir = XTK_STACK_ROW,
       .gap = 12.0f,
       .h = 140.0f,
   });

Standalone ScrollBar
~~~~~~~~~~~~~~~~~~~~

Use ``xtk_scrollbar_create`` when driving a custom canvas or timeline viewport directly:

.. code-block:: c

   XtkLocalId bar = xtk_scrollbar_create(txn, parent, &(XtkScrollBarProps){
       .set = XTK_SCROLLBAR_DIR_MASK | XTK_SCROLLBAR_MIN_MASK |
              XTK_SCROLLBAR_MAX_MASK | XTK_SCROLLBAR_VIEWPORT_MASK |
              XTK_SCROLLBAR_VALUE_MASK | XTK_SCROLLBAR_INDICATOR_MASK,
       .dir = XTK_STACK_ROW,
       .min = 0.0,
       .max = 1000.0,
       .viewport = 250.0,
       .value = 0.0,
       .indicator = XTK_SCROLLBAR_INDICATOR_MOUSE,
   });
   xtk_scrollbar_onchange(txn, xtk_ref_local(bar), on_bar_changed, ctx);

Props & Events
--------------

``xtk_scroll_create`` accepts ``XtkScrollProps`` (``XTK_SCROLL_*_MASK``) and includes the same flex layout fields as ``XtkContainerProps`` (``dir``, ``items``, ``justify``, ``gap``, ``pl/pt/pr/pb``, ``fill``, ``fitw``, ``fith``, ``wrap``). ``xtk_scrollbar_create`` accepts ``XtkScrollBarProps`` (``XTK_SCROLLBAR_*_MASK``). For shared layout and accessibility fields, see :doc:`/imperative/transactions_and_events`.

.. list-table::
   :header-rows: 1
   :widths: 28 24 48

   * - Field / Setter
     - Type
     - Description
   * - ``x``, ``y`` / ``xtk_scroll_setx``, ``sety``
     - ``float``
     - Horizontal and vertical scroll offsets in DIPs on ``Scroll``.
   * - ``dir`` / ``xtk_scrollbar_setdir``
     - ``XtkStackDirection``
     - ``XTK_STACK_COLUMN`` (vertical) or ``XTK_STACK_ROW`` (horizontal) on ``ScrollBar``.
   * - ``min``, ``max``, ``value``
     - ``double``
     - Scroll range bounds and current thumb position on ``ScrollBar``.
   * - ``viewport`` / ``xtk_scrollbar_setviewport``
     - ``double``
     - Visible page size used to scale the ``ScrollBar`` thumb.
   * - ``smallchange``, ``largechange``
     - ``float``
     - Arrow-button and track-page step sizes on ``ScrollBar``.
   * - ``indicator`` / ``xtk_scrollbar_setindicator``
     - ``XtkScrollBarIndicator``
     - ``XTK_SCROLLBAR_INDICATOR_NONE``, ``TOUCH``, or ``MOUSE``.

.. list-table::
   :header-rows: 1
   :widths: 32 28 40

   * - Event Hook
     - Payload
     - Description
   * - ``xtk_scroll_onscroll``
     - ``SCROLL`` (``u.scroll``)
     - Fires with ``x``, ``y``, ``max_x``, and ``max_y`` in DIPs when the viewport scrolls.
   * - ``xtk_scrollbar_onchange``
     - ``F64`` (``u.f64``)
     - Fires with the updated ``double`` thumb position on ``ScrollBar``.
