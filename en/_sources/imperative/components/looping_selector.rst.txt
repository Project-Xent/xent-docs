===============
LoopingSelector
===============

``xtk_looping_create`` renders a vertical drum-wheel selector that wraps around infinitely or clamps at its ends. Register ``flux_controls_use(&flux_ctrl_looping)``.

Basic Usage
-----------

Supply wheel labels via ``xtk_txn_setitems`` and set explicit ``w``, ``h``, and ``itemh`` dimensions:

.. code-block:: c

   static char const *const kIntervals[] = {"5 min", "10 min", "15 min", "30 min", "60 min"};

   static uint32_t on_interval_picked(void *user, XtkEvent const *e) {
       (void)user;
       int32_t idx = e->payload.u.i32;
       (void)idx;
       return XTK_EVENT_HANDLED;
   }

   XtkLocalId wheel = xtk_looping_create(txn, parent, &(XtkLoopingProps){
       .set = XTK_LOOPING_NITEM_MASK | XTK_LOOPING_SEL_MASK |
              XTK_LOOPING_ITEMH_MASK | XTK_LOOPING_LOOP_MASK |
              XTK_LOOPING_W_MASK | XTK_LOOPING_H_MASK,
       .nitem = 5,
       .sel = 2,
       .itemh = 40.0f,
       .loop = true,
       .w = 140.0f,
       .h = 200.0f,
   });
   xtk_txn_setitems(txn, xtk_ref_local(wheel), kIntervals, 5);
   xtk_looping_onselect(txn, xtk_ref_local(wheel), on_interval_picked, NULL);

Common Patterns
---------------

Non-wrapping finite wheel
~~~~~~~~~~~~~~~~~~~~~~~~~

Set ``loop = false`` when selecting from a bounded sequence (such as ``AM`` / ``PM`` or finite zoom levels) where wrapping around from last to first is undesirable:

.. code-block:: c

   xtk_looping_setloop(scene, wheel_ctrl, false, (XtkChangeStamp){0});

Updating items at runtime
~~~~~~~~~~~~~~~~~~~~~~~~~

Replace the string array with ``xtk_ctrl_setitems`` and update ``xtk_looping_setnitem`` and ``xtk_looping_setsel``:

.. code-block:: c

   xtk_ctrl_setitems(scene, wheel_ctrl, new_items, new_count);
   xtk_looping_setnitem(scene, wheel_ctrl, new_count, (XtkChangeStamp){0});
   xtk_looping_setsel(scene, wheel_ctrl, 0, (XtkChangeStamp){0});

Props & Events
--------------

``xtk_looping_create`` accepts ``XtkLoopingProps`` (``XTK_LOOPING_*_MASK``). Item labels are populated with ``xtk_txn_setitems`` or ``xtk_ctrl_setitems``. For shared layout and accessibility fields, see :doc:`/imperative/transactions_and_events`.

.. list-table::
   :header-rows: 1
   :widths: 32 20 48

   * - Field / Setter
     - Type
     - Description
   * - ``nitem`` / ``xtk_looping_setnitem``
     - ``int32_t``
     - Number of items in the wheel.
   * - ``sel`` / ``xtk_looping_setsel``
     - ``int32_t``
     - Zero-based centered selection index.
   * - ``itemh``, ``itemw``
     - ``float``
     - Height and optional width of each wheel slot in DIPs.
   * - ``loop`` / ``xtk_looping_setloop``
     - ``bool``
     - Wraps around continuously when ``true``, or stops at ``0`` and ``nitem - 1`` when ``false``.
   * - ``enabled`` / ``xtk_looping_setenabled``
     - ``bool``
     - Enables or disables scrolling and clicking items.

.. list-table::
   :header-rows: 1
   :widths: 34 22 44

   * - Event Hook
     - Payload
     - Description
   * - ``xtk_looping_onselect``
     - ``I32`` (``u.i32``)
     - Fires with the zero-based index of the newly centered item.
   * - ``xtk_looping_oninvoke``
     - ``NONE``
     - Fires when an item on the wheel is activated.
