==========
TimePicker
==========

``xtk_timepicker_create`` displays an hour/minute/period button that opens a looping wheel flyout in 12-hour or 24-hour format. Register ``flux_controls_use(&flux_ctrl_timepicker)``.

Basic Usage
-----------

Time is represented as minutes since midnight (``0`` to ``1439``, or ``-1`` when unset):

.. code-block:: c

   static uint32_t on_time_changed(void *user, XtkEvent const *e) {
       (void)user;
       int32_t total_min = e->payload.u.i32;
       int hour = total_min / 60;
       int minute = total_min % 60;
       (void)hour;
       (void)minute;
       return XTK_EVENT_HANDLED;
   }

   XtkLocalId tp = xtk_timepicker_create(txn, parent, &(XtkTimePickerProps){
       .set = XTK_TIMEPICKER_HEADER_MASK | XTK_TIMEPICKER_TIME_MASK,
       .header = "Reminder time",
       .time = 9 * 60 + 30, // 09:30
   });
   xtk_timepicker_onvalue(txn, xtk_ref_local(tp), on_time_changed, NULL);

Common Patterns
---------------

24-hour clock and 15-minute increments
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Set ``clock = XTK_CLOCK_24H`` to hide the AM/PM wheel and ``step = 15`` to snap the minute wheel to quarter-hour slots:

.. code-block:: c

   XtkLocalId slot = xtk_timepicker_create(txn, parent, &(XtkTimePickerProps){
       .set = XTK_TIMEPICKER_HEADER_MASK | XTK_TIMEPICKER_CLOCK_MASK |
              XTK_TIMEPICKER_STEP_MASK | XTK_TIMEPICKER_TIME_MASK,
       .header = "Meeting start",
       .clock = XTK_CLOCK_24H,
       .step = 15,
       .time = -1, // Unset placeholder
   });

Updating or clearing time at runtime
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Pass ``-1`` to ``xtk_timepicker_settime`` to clear the selected time, or ``hour * 60 + min`` to select a new time:

.. code-block:: c

   xtk_timepicker_settime(scene, tp_ctrl, 14 * 60, (XtkChangeStamp){0});

Props & Events
--------------

``xtk_timepicker_create`` accepts ``XtkTimePickerProps`` (``XTK_TIMEPICKER_*_MASK``). For shared layout and accessibility fields, see :doc:`/imperative/transactions_and_events`.

.. list-table::
   :header-rows: 1
   :widths: 32 20 48

   * - Field / Setter
     - Type
     - Description
   * - ``time`` / ``xtk_timepicker_settime``
     - ``int32_t``
     - Minutes since midnight (``0..1439``), or ``-1`` when unset.
   * - ``header`` / ``xtk_timepicker_setheader``
     - ``char const *``
     - Caption text rendered above the picker button.
   * - ``clock`` / ``xtk_timepicker_setclock``
     - ``XtkClock``
     - ``XTK_CLOCK_SYSTEM``, ``XTK_CLOCK_12H``, or ``XTK_CLOCK_24H``.
   * - ``step`` / ``xtk_timepicker_setstep``
     - ``int32_t``
     - Minute wheel step interval (for example ``1``, ``5``, ``15``, ``30``).
   * - ``enabled`` / ``xtk_timepicker_setenabled``
     - ``bool``
     - Enables or disables opening the time picker flyout.

.. list-table::
   :header-rows: 1
   :widths: 34 22 44

   * - Event Hook
     - Payload
     - Description
   * - ``xtk_timepicker_onvalue``
     - ``I32`` (``u.i32``)
     - Fires with the committed minutes since midnight (``0..1439``).
