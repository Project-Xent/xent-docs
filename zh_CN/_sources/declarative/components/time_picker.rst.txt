TimePicker
==========

``xtk_time_picker`` displays a time button that opens a looping-wheel flyout for hour, minute, and optional AM/PM selection — register ``flux_controls_use(&flux_ctrl_timepicker)``.

Basic Usage
-----------

.. code-block:: c

   // Minutes since midnight: 14 * 60 + 30 == 14:30 (2:30 PM)
   XtkEl *alarm = xtk_time_picker(
       ui,
       (XtkTimePickerDesc){
           .header   = "Alarm",
           .has_time = true,
           .minutes  = m->alarm_minutes,
           .clock    = XTK_CLOCK_12H,
           .change   = xtk_msg(MSG_ALARM_TIME),
       }
   );

Common Patterns
---------------

24-Hour Clock with 15-Minute Increments
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Set ``.clock = XTK_CLOCK_24H`` to hide the AM/PM wheel and ``.step = 15`` to snap the minute wheel to quarter-hour intervals:

.. code-block:: c

   // Inside update():
   case MSG_DEPARTURE_TIME:
       m->departure_minutes = msg.i;
       m->has_departure     = true;
       break;

   // Inside view():
   XtkEl *departure = xtk_time_picker(
       ui,
       (XtkTimePickerDesc){
           .header   = "Departure",
           .has_time = m->has_departure,
           .minutes  = m->departure_minutes,
           .clock    = XTK_CLOCK_24H,
           .step     = 15,
           .change   = xtk_msg(MSG_DEPARTURE_TIME),
       }
   );

When ``.has_time`` is ``false``, the button displays placeholder column labels instead of ``00:00``. Format ``minutes`` as ``%02d:%02d`` using ``minutes / 60`` and ``minutes % 60``.

Descriptor Fields
-----------------

.. list-table::
   :header-rows: 1
   :widths: 20 20 60

   * - Field
     - Type
     - Description
   * - ``header``
     - ``char const *``
     - Optional label rendered above the picker button.
   * - ``has_time``
     - ``bool``
     - ``true`` to display ``minutes``, ``false`` to show unset placeholder text.
   * - ``minutes``
     - ``int32_t``
     - Time of day in minutes since midnight (``0``..``1439``).
   * - ``clock``
     - ``XtkClock``
     - ``XTK_CLOCK_SYSTEM`` (default), ``XTK_CLOCK_12H``, or ``XTK_CLOCK_24H``.
   * - ``step``
     - ``int``
     - Minute wheel increment in minutes (defaults to ``1`` when ``<= 0``).
   * - ``disabled``
     - ``bool``
     - Disables opening the flyout when ``true``.
   * - ``change``
     - ``XtkMsg``
     - Posted when the user accepts a time; ``msg.i`` holds minutes since midnight (``0``..``1439``).

See :doc:`date_picker` and :doc:`looping_selector` for related pickers.
