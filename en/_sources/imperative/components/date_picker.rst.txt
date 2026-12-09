==========
DatePicker
==========

``xtk_datepicker_create`` displays a three-part month/day/year button that opens a looping wheel picker flyout. Register ``flux_controls_use(&flux_ctrl_datepicker)``.

Basic Usage
-----------

Dates are packed as decimal ``YYYYMMDD`` integers (for example ``20270615`` or ``xtk_date(2027, 6, 15)`` from ``<xtk/xtk.h>``); ``0`` leaves the picker unset:

.. code-block:: c

   static uint32_t on_date_changed(void *user, XtkEvent const *e) {
       (void)user;
       int32_t ymd = e->payload.u.i32;
       int year = ymd / 10000;
       int month = (ymd / 100) % 100;
       int day = ymd % 100;
       (void)year; (void)month; (void)day;
       return XTK_EVENT_HANDLED;
   }

   XtkLocalId dp = xtk_datepicker_create(txn, parent, &(XtkDatePickerProps){
       .set = XTK_DATEPICKER_HEADER_MASK | XTK_DATEPICKER_DATE_MASK,
       .header = "Departure date",
       .date = xtk_date(2027, 6, 15),
   });
   xtk_datepicker_onvalue(txn, xtk_ref_local(dp), on_date_changed, NULL);

Common Patterns
---------------

Bounding selectable years
~~~~~~~~~~~~~~~~~~~~~~~~~

Set ``minyear`` and ``maxyear`` to restrict the year wheel range (for example, birth years or upcoming booking windows):

.. code-block:: c

   XtkLocalId dob = xtk_datepicker_create(txn, parent, &(XtkDatePickerProps){
       .set = XTK_DATEPICKER_HEADER_MASK | XTK_DATEPICKER_MINYEAR_MASK |
              XTK_DATEPICKER_MAXYEAR_MASK,
       .header = "Date of birth",
       .minyear = 1920,
       .maxyear = 2026,
   });

Resetting or updating date from code
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Pass ``0`` to ``xtk_datepicker_setdate`` to return the button face to its unset placeholder segments, or pass a ``YYYYMMDD`` integer to select a specific day:

.. code-block:: c

   xtk_datepicker_setdate(scene, dp_ctrl, 0, (XtkChangeStamp){0});

Props & Events
--------------

``xtk_datepicker_create`` accepts ``XtkDatePickerProps`` (``XTK_DATEPICKER_*_MASK``). For shared layout and accessibility fields, see :doc:`/imperative/transactions_and_events`.

.. list-table::
   :header-rows: 1
   :widths: 32 20 48

   * - Field / Setter
     - Type
     - Description
   * - ``date`` / ``xtk_datepicker_setdate``
     - ``int32_t``
     - Packed ``YYYYMMDD`` date (via ``xtk_date(y, m, d)``), or ``0`` when unset.
   * - ``header`` / ``xtk_datepicker_setheader``
     - ``char const *``
     - Caption text rendered above the picker button.
   * - ``minyear`` / ``xtk_datepicker_setminyear``
     - ``int32_t``
     - Earliest selectable year in the flyout wheel.
   * - ``maxyear`` / ``xtk_datepicker_setmaxyear``
     - ``int32_t``
     - Latest selectable year in the flyout wheel.
   * - ``enabled`` / ``xtk_datepicker_setenabled``
     - ``bool``
     - Enables or disables opening the date picker flyout.

.. list-table::
   :header-rows: 1
   :widths: 34 22 44

   * - Event Hook
     - Payload
     - Description
   * - ``xtk_datepicker_onvalue``
     - ``I32`` (``u.i32``)
     - Fires with the committed ``YYYYMMDD`` integer when the user confirms a date.
