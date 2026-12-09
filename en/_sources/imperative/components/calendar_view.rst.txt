============
CalendarView
============

``xtk_calendar_create`` displays an inline month, year, and decade grid supporting single-date or multi-date selection. Register ``flux_controls_use(&flux_ctrl_calendar)``.

Basic Usage
-----------

Dates use packed ``YYYYMMDD`` integers (``xtk_date(year, month, day)``):

.. code-block:: c

   static uint32_t on_day_toggled(void *user, XtkEvent const *e) {
       (void)user;
       int32_t ymd = e->payload.u.index_bool.index;
       bool selected = e->payload.u.index_bool.value;
       (void)ymd;
       (void)selected;
       return XTK_EVENT_HANDLED;
   }

   XtkLocalId cal = xtk_calendar_create(txn, parent, &(XtkCalendarProps){
       .set = XTK_CALENDAR_DATE_MASK | XTK_CALENDAR_MODE_MASK,
       .date = xtk_date(2027, 6, 15),
       .mode = XTK_CALENDAR_SINGLE,
   });
   xtk_calendar_ondate(txn, xtk_ref_local(cal), on_day_toggled, NULL);

Common Patterns
---------------

Multi-date selection with bounded range and Monday start
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Set ``mode = XTK_CALENDAR_MULTIPLE`` so users can toggle multiple days, constrain selectable dates with ``mindate`` and ``maxdate``, and set ``firstday = 1`` to start weeks on Monday (``0 = Sunday`` through ``6 = Saturday``):

.. code-block:: c

   XtkLocalId sprint = xtk_calendar_create(txn, parent, &(XtkCalendarProps){
       .set = XTK_CALENDAR_MODE_MASK | XTK_CALENDAR_MINDATE_MASK |
              XTK_CALENDAR_MAXDATE_MASK | XTK_CALENDAR_FIRSTDAY_MASK,
       .mode = XTK_CALENDAR_MULTIPLE,
       .mindate = xtk_date(2027, 1, 1),
       .maxdate = xtk_date(2027, 12, 31),
       .firstday = 1, // Monday
   });
   xtk_calendar_ondate(txn, xtk_ref_local(sprint), on_day_toggled, ctx);

Read-only browsing calendar
~~~~~~~~~~~~~~~~~~~~~~~~~~~

Set ``mode = XTK_CALENDAR_NONE`` to allow month/year/decade navigation without selecting day cells:

.. code-block:: c

   xtk_calendar_setmode(scene, cal_ctrl, XTK_CALENDAR_NONE, (XtkChangeStamp){0});

Props & Events
--------------

``xtk_calendar_create`` accepts ``XtkCalendarProps`` (``XTK_CALENDAR_*_MASK``). For shared layout and accessibility fields, see :doc:`/imperative/transactions_and_events`.

.. list-table::
   :header-rows: 1
   :widths: 32 22 46

   * - Field / Setter
     - Type
     - Description
   * - ``date`` / ``xtk_calendar_setdate``
     - ``int32_t``
     - Focused or selected ``YYYYMMDD`` date (``0`` defaults to today).
   * - ``mode`` / ``xtk_calendar_setmode``
     - ``XtkCalendarMode``
     - ``XTK_CALENDAR_SINGLE``, ``XTK_CALENDAR_NONE``, or ``XTK_CALENDAR_MULTIPLE``.
   * - ``mindate``, ``maxdate``
     - ``int32_t``
     - Optional earliest and latest selectable ``YYYYMMDD`` dates.
   * - ``firstday`` / ``xtk_calendar_setfirstday``
     - ``int32_t``
     - First day of week (``0 = Sunday``, ``1 = Monday``, .. ``6 = Saturday``).
   * - ``enabled`` / ``xtk_calendar_setenabled``
     - ``bool``
     - Enables or disables navigation and day selection.

.. list-table::
   :header-rows: 1
   :widths: 32 26 42

   * - Event Hook
     - Payload
     - Description
   * - ``xtk_calendar_ondate``
     - ``INDEX_BOOL`` (``u.index_bool``)
     - ``index`` holds the ``YYYYMMDD`` date and ``value`` indicates whether it is now selected.
