============
ToggleSwitch
============

``xtk_switch_create`` renders a sliding on/off switch for instant boolean settings. Register ``flux_controls_use(&flux_ctrl_switch)``.

Basic Usage
-----------

.. code-block:: c

   static uint32_t on_wifi_toggled(void *user, XtkEvent const *e) {
       (void)user;
       bool on = e->payload.u.b;
       (void)on;
       return XTK_EVENT_HANDLED;
   }

   XtkLocalId sw = xtk_switch_create(txn, parent, &(XtkToggleProps){
       .set = XTK_TOGGLE_TEXT_MASK | XTK_TOGGLE_CHECKED_MASK,
       .text = "Wi-Fi",
       .checked = true,
   });
   xtk_switch_onchange(txn, xtk_ref_local(sw), on_wifi_toggled, NULL);

Common Patterns
---------------

Settings card row with dynamic state text
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Place a descriptive label on the left with ``grow = 1.0f`` and a ``ToggleSwitch`` on the right inside a horizontal ``card``:

.. code-block:: c

   XtkLocalId row = xtk_card_create(txn, parent, &(XtkContainerProps){
       .set = XTK_CONTAINER_DIR_MASK | XTK_CONTAINER_ITEMS_MASK |
              XTK_CONTAINER_GAP_MASK | XTK_CONTAINER_PL_MASK | XTK_CONTAINER_PR_MASK,
       .dir = XTK_STACK_ROW,
       .items = XENT_FLEX_ALIGN_CENTER,
       .gap = 12.0f,
       .pl = 16.0f, .pr = 16.0f,
   });
   xtk_text_create(txn, xtk_ref_local(row), &(XtkTextProps){
       .set = XTK_TEXT_TEXT_MASK | XTK_TEXT_GROW_MASK,
       .text = "Hardware acceleration",
       .grow = 1.0f,
   });
   XtkLocalId sw = xtk_switch_create(txn, xtk_ref_local(row), &(XtkToggleProps){
       .set = XTK_TOGGLE_CHECKED_MASK | XTK_TOGGLE_ANAME_MASK,
       .checked = true,
       .aname = "Hardware acceleration",
   });
   xtk_switch_onchange(txn, xtk_ref_local(sw), on_hw_accel, ctx);

Updating switch state from code
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Call ``xtk_switch_setchecked`` to flip an existing switch without recreating it:

.. code-block:: c

   xtk_switch_setchecked(scene, sw_ctrl, false, (XtkChangeStamp){0});

Props & Events
--------------

``xtk_switch_create`` accepts ``XtkToggleProps`` (``XTK_TOGGLE_*_MASK``). For shared layout and accessibility fields, see :doc:`/imperative/transactions_and_events`.

.. list-table::
   :header-rows: 1
   :widths: 30 22 48

   * - Field / Setter
     - Type
     - Description
   * - ``checked`` / ``xtk_switch_setchecked``
     - ``bool``
     - Switch position (``true`` for On, ``false`` for Off).
   * - ``text`` / ``xtk_switch_settext``
     - ``char const *``
     - Inline caption displayed next to the switch track.
   * - ``enabled`` / ``xtk_switch_setenabled``
     - ``bool``
     - Enables or disables pointer and keyboard toggling.

.. list-table::
   :header-rows: 1
   :widths: 34 22 44

   * - Event Hook
     - Payload
     - Description
   * - ``xtk_switch_onchange``
     - ``BOOL`` (``u.b``)
     - Fires with ``true`` or ``false`` when the user flips the switch.
