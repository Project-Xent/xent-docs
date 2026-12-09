LoopingSelector
===============

``xtk_looping_selector`` is a vertical wheel picker that snaps to whole items and optionally wraps continuously from end to start — register ``flux_controls_use(&flux_ctrl_looping)``.

Basic Usage
-----------

.. code-block:: c

   static char const *const kMonths[] = {
       "January", "February", "March", "April", "May", "June",
       "July", "August", "September", "October", "November", "December",
   };

   XtkEl *wheel = xtk_sized(
       xtk_looping_selector(
           ui,
           (XtkLoopingDesc){
               .items  = kMonths,
               .nitem  = 12,
               .sel    = m->month_index,
               .loop   = true,
               .select = xtk_msg(MSG_MONTH),
           }
       ),
       140.0f,
       200.0f
   );

Common Patterns
---------------

Bounded Non-Looping Wheel
~~~~~~~~~~~~~~~~~~~~~~~~~

Leave ``.loop = false`` when values have natural endpoints so scrolling stops cleanly at the first and last items:

.. code-block:: c

   static char const *const kSpeeds[] = {"0.5x", "1.0x", "1.25x", "1.5x", "2.0x"};

   XtkEl *speed = xtk_sized(
       xtk_looping_selector(
           ui,
           (XtkLoopingDesc){
               .items  = kSpeeds,
               .nitem  = 5,
               .sel    = m->speed_index,
               .itemh  = 40.0f,
               .select = xtk_msg(MSG_SPEED),
           }
       ),
       120.0f,
       180.0f
   );

Always give ``xtk_looping_selector`` an explicit width and height via ``xtk_sized`` so its center selection band and surrounding items have a defined viewport.

Descriptor Fields
-----------------

.. list-table::
   :header-rows: 1
   :widths: 20 26 54

   * - Field
     - Type
     - Description
   * - ``items``
     - ``char const *const *``
     - Array of ``nitem`` UTF-8 item labels.
   * - ``nitem``
     - ``int``
     - Number of entries in ``items``.
   * - ``sel``
     - ``int``
     - Zero-based index currently resting in the center slot.
   * - ``itemh``, ``itemw``
     - ``float``
     - Optional custom row height and width in DIPs (``0.0f`` uses theme defaults).
   * - ``loop``
     - ``bool``
     - Wraps past the first and last items continuously when ``true``.
   * - ``disabled``
     - ``bool``
     - Disables wheel, drag, and keyboard selection when ``true``.
   * - ``select``
     - ``XtkMsg``
     - Posted when a new item snaps into the center slot; ``msg.i`` is the zero-based index.
   * - ``version``
     - ``XtkModelVer``
     - Optional ``{ptr, revision}`` token for persistent ``items`` arrays.

See :doc:`date_picker` and :doc:`time_picker` for flyout pickers built on ``LoopingSelector``.
