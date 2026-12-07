=====
Radio
=====

``xtk_radiogroup_create`` manages mutually exclusive ``xtk_radio_create`` options in one or more columns with built-in arrow-key navigation. Register ``flux_controls_use(&flux_ctrl_radiogroup)`` and ``flux_controls_use(&flux_ctrl_radio)``.

Basic Usage
-----------

Add an optional ``xtk_text_create`` header child followed by ``xtk_radio_create`` children inside ``xtk_radiogroup_create``:

.. code-block:: c

   static uint32_t on_theme_picked(void *user, XtkEvent const *e) {
       (void)user;
       int32_t idx = e->payload.u.i32; // 0, 1, or 2
       (void)idx;
       return XTK_EVENT_HANDLED;
   }

   XtkLocalId group = xtk_radiogroup_create(txn, parent, &(XtkRadioGroupProps){
       .set = XTK_RADIOGROUP_SEL_MASK | XTK_RADIOGROUP_NCOL_MASK,
       .sel = 0,
       .ncol = 1,
   });
   xtk_radiogroup_onselect(txn, xtk_ref_local(group), on_theme_picked, NULL);

   xtk_text_create(txn, xtk_ref_local(group), &(XtkTextProps){
       .set = XTK_TEXT_TEXT_MASK,
       .text = "App theme",
   });
   xtk_radio_create(txn, xtk_ref_local(group), &(XtkToggleProps){
       .set = XTK_TOGGLE_TEXT_MASK, .text = "Light",
   });
   xtk_radio_create(txn, xtk_ref_local(group), &(XtkToggleProps){
       .set = XTK_TOGGLE_TEXT_MASK, .text = "Dark",
   });
   xtk_radio_create(txn, xtk_ref_local(group), &(XtkToggleProps){
       .set = XTK_TOGGLE_TEXT_MASK, .text = "Use system setting",
   });

Common Patterns
---------------

Multi-column RadioButtons grid
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Set ``ncol`` on ``XtkRadioGroupProps`` to arrange options across multiple balanced columns:

.. code-block:: c

   XtkLocalId palette = xtk_radiogroup_create(txn, parent, &(XtkRadioGroupProps){
       .set = XTK_RADIOGROUP_SEL_MASK | XTK_RADIOGROUP_NCOL_MASK,
       .sel = 0,
       .ncol = 3,
   });

Standalone radio buttons in custom layouts
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When ``xtk_radio_create`` controls live inside separate cards or table rows outside a ``radiogroup``, subscribe to ``xtk_radio_onchange`` and uncheck siblings explicitly with ``xtk_radio_setchecked``:

.. code-block:: c

   for (int i = 0; i < count; i++) {
       xtk_radio_setchecked(scene, radios[i], i == active_idx, (XtkChangeStamp){0});
   }

Props & Events
--------------

``xtk_radiogroup_create`` accepts ``XtkRadioGroupProps`` (``XTK_RADIOGROUP_*_MASK``). ``xtk_radio_create`` accepts ``XtkToggleProps`` (``XTK_TOGGLE_*_MASK``). For shared layout and accessibility fields, see :doc:`/imperative/transactions_and_events`.

.. list-table::
   :header-rows: 1
   :widths: 32 20 48

   * - Field / Setter
     - Type
     - Description
   * - ``sel`` / ``xtk_radiogroup_setsel``
     - ``int32_t``
     - Zero-based selected radio index (``-1`` for no selection).
   * - ``ncol`` / ``xtk_radiogroup_setncol``
     - ``int32_t``
     - Number of columns used to lay out child radio buttons.
   * - ``nitem`` / ``xtk_radiogroup_setnitem``
     - ``int32_t``
     - Explicit item count when managed dynamically.
   * - ``text`` / ``xtk_radio_settext``
     - ``char const *``
     - Option caption on an individual ``Radio``.
   * - ``checked`` / ``xtk_radio_setchecked``
     - ``bool``
     - Checked state on a standalone ``Radio``.
   * - ``enabled`` / ``setenabled``
     - ``bool``
     - Enables or disables the group or an individual option.

.. list-table::
   :header-rows: 1
   :widths: 34 22 44

   * - Event Hook
     - Payload
     - Description
   * - ``xtk_radiogroup_onselect``
     - ``I32`` (``u.i32``)
     - Fires with the zero-based index of the newly selected radio option.
   * - ``xtk_radiogroup_oninvoke``
     - ``NONE``
     - Fires when an option in the group is invoked.
   * - ``xtk_radio_onchange``
     - ``BOOL`` (``u.b``)
     - Fires on a standalone ``Radio`` when its checked state changes.
