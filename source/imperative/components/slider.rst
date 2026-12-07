======
Slider
======

``xtk_slider_create`` selects a single ``float`` value or a two-thumb ``[rangestart, rangeend]`` interval along a horizontal or vertical track. Register ``flux_controls_use(&flux_ctrl_slider)``.

Basic Usage
-----------

.. code-block:: c

   static uint32_t on_volume_changed(void *user, XtkEvent const *e) {
       (void)user;
       float volume = e->payload.u.f32;
       (void)volume;
       return XTK_EVENT_HANDLED;
   }

   XtkLocalId sl = xtk_slider_create(txn, parent, &(XtkSliderProps){
       .set = XTK_SLIDER_MIN_MASK | XTK_SLIDER_MAX_MASK |
              XTK_SLIDER_VALUE_MASK | XTK_SLIDER_STEP_MASK | XTK_SLIDER_W_MASK,
       .min = 0.0f,
       .max = 100.0f,
       .value = 65.0f,
       .step = 1.0f,
       .w = 240.0f,
   });
   xtk_slider_onchange(txn, xtk_ref_local(sl), on_volume_changed, NULL);

Common Patterns
---------------

Tick marks and snapping
~~~~~~~~~~~~~~~~~~~~~~~

Configure ``tick``, ``tickplace``, and ``snapsto = XTK_SLIDER_SNAP_TICKS`` to draw visual graduation marks and snap the thumb directly to them:

.. code-block:: c

   XtkLocalId eq = xtk_slider_create(txn, parent, &(XtkSliderProps){
       .set = XTK_SLIDER_MIN_MASK | XTK_SLIDER_MAX_MASK | XTK_SLIDER_VALUE_MASK |
              XTK_SLIDER_TICK_MASK | XTK_SLIDER_TICKPLACE_MASK |
              XTK_SLIDER_SNAPSTO_MASK | XTK_SLIDER_DIR_MASK | XTK_SLIDER_H_MASK,
       .min = -12.0f,
       .max = 12.0f,
       .value = 0.0f,
       .tick = 3.0f,
       .tickplace = XTK_TICK_OUTSIDE,
       .snapsto = XTK_SLIDER_SNAP_TICKS,
       .dir = XTK_STACK_COLUMN,
       .h = 160.0f,
   });

Two-thumb range slider
~~~~~~~~~~~~~~~~~~~~~~

Set ``range = true`` with ``rangestart`` and ``rangeend``, and subscribe to ``xtk_slider_onrange``:

.. code-block:: c

   static uint32_t on_price_range(void *user, XtkEvent const *e) {
       (void)user;
       float lo = e->payload.u.range.start;
       float hi = e->payload.u.range.end;
       (void)lo;
       (void)hi;
       return XTK_EVENT_HANDLED;
   }

   XtkLocalId span = xtk_slider_create(txn, parent, &(XtkSliderProps){
       .set = XTK_SLIDER_MIN_MASK | XTK_SLIDER_MAX_MASK |
              XTK_SLIDER_RANGE_MASK | XTK_SLIDER_RANGESTART_MASK |
              XTK_SLIDER_RANGEEND_MASK | XTK_SLIDER_W_MASK,
       .min = 0.0f,
       .max = 500.0f,
       .range = true,
       .rangestart = 50.0f,
       .rangeend = 300.0f,
       .w = 260.0f,
   });
   xtk_slider_onrange(txn, xtk_ref_local(span), on_price_range, NULL);

Props & Events
--------------

``xtk_slider_create`` accepts ``XtkSliderProps`` (``XTK_SLIDER_*_MASK``). For shared layout and accessibility fields, see :doc:`/imperative/transactions_and_events`.

.. list-table::
   :header-rows: 1
   :widths: 30 24 46

   * - Field / Setter
     - Type
     - Description
   * - ``min``, ``max``, ``value``
     - ``float``
     - Track bounds and single-thumb position.
   * - ``step`` / ``xtk_slider_setstep``
     - ``float``
     - Quantization step size when ``snapsto == XTK_SLIDER_SNAP_STEP``.
   * - ``tick`` / ``xtk_slider_settick``
     - ``float``
     - Interval between tick marks along the track.
   * - ``tickplace`` / ``xtk_slider_settickplace``
     - ``XtkTickPlacement``
     - ``XTK_TICK_INLINE``, ``TOP_LEFT``, ``BOTTOM_RIGHT``, ``OUTSIDE``, or ``NONE``.
   * - ``snapsto`` / ``xtk_slider_setsnapsto``
     - ``XtkSliderSnap``
     - ``XTK_SLIDER_SNAP_STEP`` or ``XTK_SLIDER_SNAP_TICKS``.
   * - ``smallchange``, ``largechange``
     - ``float``
     - Keyboard arrow and PageUp/PageDown increments.
   * - ``dir`` / ``xtk_slider_setdir``
     - ``XtkStackDirection``
     - ``XTK_STACK_ROW`` (horizontal) or ``XTK_STACK_COLUMN`` (vertical).
   * - ``range``, ``rangestart``, ``rangeend``
     - ``bool`` / ``float``
     - Enables dual-thumb range mode and sets the lower and upper thumb positions.
   * - ``enabled`` / ``xtk_slider_setenabled``
     - ``bool``
     - Enables or disables thumb dragging and keyboard adjustment.

.. list-table::
   :header-rows: 1
   :widths: 34 24 42

   * - Event Hook
     - Payload
     - Description
   * - ``xtk_slider_onchange``
     - ``F32`` (``u.f32``)
     - Fires continuously as a single-thumb slider moves.
   * - ``xtk_slider_onrange``
     - ``RANGE`` (``u.range``)
     - Fires with ``start`` and ``end`` floats when either thumb of a range slider moves.
