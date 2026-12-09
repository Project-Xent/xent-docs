========
CheckBox
========

``xtk_checkbox_create`` toggles a boolean option or cycles through three states (unchecked, checked, indeterminate) for parent summary rows. Register ``flux_controls_use(&flux_ctrl_checkbox)``.

Basic Usage
-----------

.. code-block:: c

   static uint32_t on_telemetry_toggled(void *user, XtkEvent const *e) {
       (void)user;
       bool checked = e->payload.u.b;
       (void)checked;
       return XTK_EVENT_HANDLED;
   }

   XtkLocalId cb = xtk_checkbox_create(txn, parent, &(XtkCheckBoxProps){
       .set = XTK_CHECKBOX_TEXT_MASK | XTK_CHECKBOX_CHECKED_MASK,
       .text = "Start automatically at sign-in",
       .checked = true,
   });
   xtk_checkbox_onchange(txn, xtk_ref_local(cb), on_telemetry_toggled, NULL);

Common Patterns
---------------

Three-state parent "Select all" checkbox
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Set ``threestate = true`` and subscribe to ``xtk_checkbox_onstate`` when a parent checkbox summarizes multiple child checkboxes:

.. code-block:: c

   static uint32_t on_select_all_state(void *user, XtkEvent const *e) {
       FormCtx *ctx = user;
       XtkCheckState st = (XtkCheckState)e->payload.u.i32;
       bool all_on = (st == XTK_CHECK_CHECKED);
       for (int i = 0; i < 3; i++) {
           xtk_checkbox_setchecked(&ctx->scene, ctx->children[i], all_on, (XtkChangeStamp){0});
       }
       return XTK_EVENT_HANDLED;
   }

   XtkLocalId all = xtk_checkbox_create(txn, parent, &(XtkCheckBoxProps){
       .set = XTK_CHECKBOX_TEXT_MASK | XTK_CHECKBOX_THREESTATE_MASK |
              XTK_CHECKBOX_INDETERMINATE_MASK,
       .text = "Select all permissions",
       .threestate = true,
       .indeterminate = true,
   });
   xtk_checkbox_onstate(txn, xtk_ref_local(all), on_select_all_state, ctx);

Updating mixed state from children
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When some child checkboxes are checked and others are unchecked, set ``indeterminate = true`` on the parent checkbox; otherwise clear ``indeterminate`` and set ``checked``:

.. code-block:: c

   bool mixed = (checked_count > 0 && checked_count < total_count);
   xtk_checkbox_setindeterminate(scene, all_ctrl, mixed, (XtkChangeStamp){0});
   if (!mixed) {
       xtk_checkbox_setchecked(scene, all_ctrl, checked_count == total_count, (XtkChangeStamp){0});
   }

Props & Events
--------------

``xtk_checkbox_create`` accepts ``XtkCheckBoxProps`` (``XTK_CHECKBOX_*_MASK``). For shared layout and accessibility fields, see :doc:`/imperative/transactions_and_events`.

.. list-table::
   :header-rows: 1
   :widths: 34 20 46

   * - Field / Setter
     - Type
     - Description
   * - ``text`` / ``xtk_checkbox_settext``
     - ``char const *``
     - Label displayed beside the check indicator.
   * - ``checked`` / ``xtk_checkbox_setchecked``
     - ``bool``
     - Checked state when ``indeterminate`` is ``false``.
   * - ``indeterminate`` / ``xtk_checkbox_setindeterminate``
     - ``bool``
     - Displays the dash mixed-state indicator when ``true``.
   * - ``threestate`` / ``xtk_checkbox_setthreestate``
     - ``bool``
     - Lets user clicks cycle through unchecked, checked, and indeterminate.
   * - ``enabled`` / ``xtk_checkbox_setenabled``
     - ``bool``
     - Enables or disables user interaction.

.. list-table::
   :header-rows: 1
   :widths: 34 22 44

   * - Event Hook
     - Payload
     - Description
   * - ``xtk_checkbox_onchange``
     - ``BOOL`` (``u.b``)
     - Fires with ``true`` or ``false`` on two-state toggles.
   * - ``xtk_checkbox_onstate``
     - ``I32`` (``u.i32``)
     - Fires with ``XtkCheckState`` (``XTK_CHECK_UNCHECKED = 0``, ``CHECKED = 1``, ``INDETERMINATE = 2``).
