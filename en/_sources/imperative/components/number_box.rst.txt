=========
NumberBox
=========

``xtk_number_create`` provides a numeric text input with range clamping, keyboard stepping, and optional up/down spin buttons. Register ``flux_controls_use(&flux_ctrl_number)``.

Basic Usage
-----------

.. code-block:: c

   static uint32_t on_port_changed(void *user, XtkEvent const *e) {
       (void)user;
       double val = e->payload.u.f64;
       (void)val;
       return XTK_EVENT_HANDLED;
   }

   XtkLocalId num = xtk_number_create(txn, parent, &(XtkNumberProps){
       .set = XTK_NUMBER_VALUE_MASK | XTK_NUMBER_MIN_MASK |
              XTK_NUMBER_MAX_MASK | XTK_NUMBER_STEP_MASK | XTK_NUMBER_W_MASK,
       .value = 8080.0,
       .min = 1.0,
       .max = 65535.0,
       .step = 1.0,
       .w = 180.0f,
   });
   xtk_number_onchange(txn, xtk_ref_local(num), on_port_changed, NULL);

Common Patterns
---------------

Compact input without spin buttons
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Set ``hidespin = true`` when embedding ``NumberBox`` in tight forms or property inspectors; Up/Down arrow keys and mouse wheel stepping remain active:

.. code-block:: c

   XtkLocalId opacity = xtk_number_create(txn, parent, &(XtkNumberProps){
       .set = XTK_NUMBER_VALUE_MASK | XTK_NUMBER_MIN_MASK |
              XTK_NUMBER_MAX_MASK | XTK_NUMBER_STEP_MASK |
              XTK_NUMBER_HIDESPIN_MASK | XTK_NUMBER_W_MASK,
       .value = 0.75,
       .min = 0.0,
       .max = 1.0,
       .step = 0.05,
       .hidespin = true,
       .w = 120.0f,
   });

Updating value from external state
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Call ``xtk_number_setvalue`` on a committed ``XtkCtrl`` handle:

.. code-block:: c

   xtk_number_setvalue(scene, num_ctrl, 3000.0, (XtkChangeStamp){0});

Props & Events
--------------

``xtk_number_create`` accepts ``XtkNumberProps`` (``XTK_NUMBER_*_MASK``). For shared layout and accessibility fields, see :doc:`/imperative/transactions_and_events`.

.. list-table::
   :header-rows: 1
   :widths: 30 22 48

   * - Field / Setter
     - Type
     - Description
   * - ``value`` / ``xtk_number_setvalue``
     - ``double``
     - Current numeric value.
   * - ``min`` / ``xtk_number_setmin``
     - ``double``
     - Minimum allowed value.
   * - ``max`` / ``xtk_number_setmax``
     - ``double``
     - Maximum allowed value.
   * - ``step`` / ``xtk_number_setstep``
     - ``double``
     - Increment applied by spin buttons and Up/Down keys.
   * - ``hidespin`` / ``xtk_number_sethidespin``
     - ``bool``
     - Hides the inline increment and decrement spin buttons when ``true``.
   * - ``enabled`` / ``xtk_number_setenabled``
     - ``bool``
     - Enables or disables editing and stepping.

.. list-table::
   :header-rows: 1
   :widths: 34 22 44

   * - Event Hook
     - Payload
     - Description
   * - ``xtk_number_onchange``
     - ``F64`` (``u.f64``)
     - Fires with the committed ``double`` value after typing or stepping.
