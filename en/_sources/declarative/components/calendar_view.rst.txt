CalendarView
============

``xtk_calendar_view`` renders an interactive month, year, and decade calendar grid with single or multiple date selection — register ``flux_controls_use(&flux_ctrl_calendar)`` (and ``flux_controls_use(&flux_ctrl_calday)`` for UI Automation day items).

Basic Usage
-----------

.. code-block:: c

   XtkEl *cal = xtk_calendar_view(
       ui,
       (XtkCalendarDesc){
           .date   = m->selected_date,
           .mode   = XTK_CALENDAR_SINGLE,
           .select = xtk_msg(MSG_CAL_SELECT),
       }
   );

Common Patterns
---------------

Handling Single vs. Multiple Date Selection
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Clicking a day toggles it and posts ``.select`` with the packed ``YYYYMMDD`` date in ``msg.i`` and whether the date is now selected in ``msg.b``:

.. code-block:: c

   // Single-selection update():
   case MSG_CAL_SELECT:
       if (msg.b) m->selected_date = msg.i;
       else if (m->selected_date == msg.i) m->selected_date = 0;
       break;

   // Multi-selection view():
   XtkEl *multi_cal = xtk_calendar_view(
       ui,
       (XtkCalendarDesc){
           .mode   = XTK_CALENDAR_MULTIPLE,
           .select = xtk_msg(MSG_CAL_MULTI),
       }
   );

Clamping Selectable Dates and First Day of Week
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Use ``xtk_date(year, month, day)`` to bound ``.mindate`` and ``.maxdate``. Navigation arrows disable automatically at the range boundaries:

.. code-block:: c

   XtkEl *booking = xtk_calendar_view(
       ui,
       (XtkCalendarDesc){
           .date     = xtk_date(2026, 4, 15),
           .mindate  = xtk_date(2026, 4, 1),
           .maxdate  = xtk_date(2026, 9, 30),
           .firstday = 1, // Monday (0 = Sunday .. 6 = Saturday)
           .select   = xtk_msg(MSG_BOOK_DATE),
       }
   );

Descriptor Fields
-----------------

.. list-table::
   :header-rows: 1
   :widths: 20 24 56

   * - Field
     - Type
     - Description
   * - ``date``
     - ``int32_t``
     - Selected ``YYYYMMDD`` date in ``XTK_CALENDAR_SINGLE`` mode (``0`` for none).
   * - ``mode``
     - ``XtkCalendarMode``
     - ``XTK_CALENDAR_SINGLE`` (default), ``XTK_CALENDAR_NONE``, or ``XTK_CALENDAR_MULTIPLE``.
   * - ``mindate``, ``maxdate``
     - ``int32_t``
     - Optional earliest and latest selectable ``YYYYMMDD`` dates (``0`` uses default span).
   * - ``firstday``
     - ``int``
     - First day of week (``0`` = Sunday through ``6`` = Saturday).
   * - ``disabled``
     - ``bool``
     - Disables navigation and day selection when ``true``.
   * - ``select``
     - ``XtkMsg``
     - Posted when a day is clicked; ``msg.i`` is ``YYYYMMDD`` and ``msg.b`` is ``true`` if selected or ``false`` if deselected.

See :doc:`date_picker` for a compact flyout button picker.
