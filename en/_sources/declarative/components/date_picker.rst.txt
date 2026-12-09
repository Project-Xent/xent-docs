DatePicker
==========

``xtk_date_picker`` displays a date button in the system locale's column order and opens a flyout of looping wheels when activated — register ``flux_controls_use(&flux_ctrl_datepicker)``.

Basic Usage
-----------

.. code-block:: c

   // Pack year, month (1..12), and day (1..31) with xtk_date():
   // m->birth_date = xtk_date(2026, 10, 12);

   XtkEl *picker = xtk_date_picker(
       ui,
       (XtkDatePickerDesc){
           .header = "Start date",
           .date   = m->start_date,
           .change = xtk_msg(MSG_START_DATE),
       }
   );

Common Patterns
---------------

Unset Placeholder State and Decoding ``YYYYMMDD``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Dates are represented as packed ``YYYYMMDD`` integers (``year * 10000 + month * 100 + day``). Leave ``.date = 0`` to show placeholder column names (month/day/year) until the user accepts a date in the flyout:

.. code-block:: c

   // Inside update():
   case MSG_START_DATE:
       m->start_date = msg.i;
       break;

   // Formatting a non-zero date in view():
   int d = m->start_date;
   char const *label = d
       ? xtk_fmt(ui, "%04d-%02d-%02d", d / 10000, (d / 100) % 100, d % 100)
       : "No date selected";

Restricting the Year Range
~~~~~~~~~~~~~~~~~~~~~~~~~~

Set ``.minyear`` and ``.maxyear`` to clamp the year wheel:

.. code-block:: c

   XtkEl *expiry = xtk_date_picker(
       ui,
       (XtkDatePickerDesc){
           .header  = "Expiration",
           .date    = xtk_date(2027, 6, 15),
           .minyear = 2025,
           .maxyear = 2035,
           .change  = xtk_msg(MSG_EXPIRY_DATE),
       }
   );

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
   * - ``date``
     - ``int32_t``
     - Packed ``YYYYMMDD`` date (via ``xtk_date(y, m, d)``), or ``0`` for unset placeholders.
   * - ``minyear``, ``maxyear``
     - ``int``
     - Minimum and maximum selectable years (``0`` uses the default ``±100`` year span).
   * - ``disabled``
     - ``bool``
     - Disables opening the flyout when ``true``.
   * - ``change``
     - ``XtkMsg``
     - Posted when the user accepts the flyout; ``msg.i`` holds the packed ``YYYYMMDD`` ``int32_t``.

See :doc:`calendar_view` for an inline month grid and :doc:`/declarative/basics` for shared wrappers.
