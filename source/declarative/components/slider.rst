Slider
======

``xtk_slider`` selects a single ``float`` value or a ``[range_start, range_end]`` interval along a horizontal or vertical track — register ``flux_controls_use(&flux_ctrl_slider)``.

Basic Usage
-----------

.. code-block:: c

   XtkEl *volume = xtk_sized(
       xtk_slider(
           ui,
           (XtkSliderDesc){
               .min    = 0.0f,
               .max    = 100.0f,
               .value  = m->volume,
               .change = xtk_msg(MSG_VOLUME),
           }
       ),
       280.0f,
       NAN
   );

Common Patterns
---------------

Tick Marks and Vertical Orientation
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Enable tick marks by setting ``.tick`` to a positive interval and choosing ``.tick_placement``. Set ``.snap_to_ticks = true`` to snap the thumb to tick multiples, or ``.vertical = true`` for a vertical track (minimum at bottom):

.. code-block:: c

   XtkEl *eq_band = xtk_sized(
       xtk_slider(
           ui,
           (XtkSliderDesc){
               .min            = -12.0f,
               .max            = 12.0f,
               .value          = m->gain_db,
               .vertical       = true,
               .tick           = 3.0f,
               .tick_placement = XTK_TICK_OUTSIDE,
               .snap_to_ticks  = true,
               .change         = xtk_msg(MSG_GAIN),
           }
       ),
       NAN,
       180.0f
   );

Dual-Thumb Range Slider
~~~~~~~~~~~~~~~~~~~~~~~

Set ``.range = true`` to render two independently focusable thumbs that cannot cross. Bind ``.change_range`` to receive ``range_start`` in ``msg.f`` and ``range_end`` in ``msg.d``:

.. code-block:: c

   // Inside update():
   case MSG_PRICE_RANGE:
       m->min_price = msg.f;
       m->max_price = (float)msg.d;
       break;

   // Inside view():
   XtkEl *price = xtk_sized(
       xtk_slider(
           ui,
           (XtkSliderDesc){
               .min          = 0.0f,
               .max          = 500.0f,
               .range        = true,
               .range_start  = m->min_price,
               .range_end    = m->max_price,
               .step         = 10.0f,
               .change_range = xtk_msg(MSG_PRICE_RANGE),
           }
       ),
       300.0f,
       NAN
   );

Descriptor Fields
-----------------

.. list-table::
   :header-rows: 1
   :widths: 22 24 54

   * - Field
     - Type
     - Description
   * - ``min``, ``max``
     - ``float``
     - Track bounds (defaults to ``0.0f``..``100.0f`` when both are ``0.0f``).
   * - ``value``
     - ``float``
     - Current thumb value in single-value mode.
   * - ``step``
     - ``float``
     - Quantization step (defaults to ``1.0f`` when ``0.0f``).
   * - ``tick``
     - ``float``
     - Distance between tick marks (``0.0f`` draws no ticks).
   * - ``tick_placement``
     - ``XtkTickPlacement``
     - ``XTK_TICK_INLINE`` (default), ``XTK_TICK_TOP_LEFT``, ``XTK_TICK_BOTTOM_RIGHT``, ``XTK_TICK_OUTSIDE``, or ``XTK_TICK_NONE``.
   * - ``snap_to_ticks``
     - ``bool``
     - Snaps to ``tick`` multiples instead of ``step`` when ``true``.
   * - ``small_change``, ``large_change``
     - ``float``
     - Arrow-key step (default ``1.0f``) and PageUp/PageDown step (default ``10.0f``).
   * - ``disabled``
     - ``bool``
     - Disables pointer and keyboard input when ``true``.
   * - ``vertical``
     - ``bool``
     - Orient track vertically when ``true``.
   * - ``range``, ``range_start``, ``range_end``
     - ``bool``, ``float``, ``float``
     - Enables dual-thumb mode and sets lower/upper thumb positions.
   * - ``change``
     - ``XtkMsg``
     - Posted in single-thumb mode; ``msg.f`` holds the new ``float`` value.
   * - ``change_range``
     - ``XtkMsg``
     - Posted in ``range`` mode; ``msg.f`` = ``range_start`` and ``msg.d`` = ``range_end``.
