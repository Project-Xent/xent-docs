===========
TeachingTip
===========

``xtk_teachtip_create`` displays a non-modal contextual callout anchored to a target control (or floating untargeted in the window) with title, subtitle, optional hero/body content, action button, and close button. Register ``flux_controls_use(&flux_ctrl_teachtip)``.

Basic Usage
-----------

When ``untargeted`` is ``false`` (the default), parent ``xtk_teachtip_create`` directly to the control its tail should point at:

.. code-block:: c

   XtkLocalId anchor = xtk_button_create(txn, parent, &(XtkButtonProps){
       .set = XTK_BUTTON_TEXT_MASK,
       .text = "Show tip",
   });

   XtkLocalId tip = xtk_teachtip_create(txn, xtk_ref_local(anchor), &(XtkTeachingTipProps){
       .set = XTK_TEACHTIP_TEXT_MASK | XTK_TEACHTIP_SUBTITLE_MASK |
              XTK_TEACHTIP_ICON_MASK | XTK_TEACHTIP_ACTION_MASK |
              XTK_TEACHTIP_CLOSE_MASK | XTK_TEACHTIP_PLACEMENT_MASK |
              XTK_TEACHTIP_LIGHTDISMISS_MASK | XTK_TEACHTIP_OPEN_MASK,
       .text = "Quick export",
       .subtitle = "Press Ctrl+Shift+E at any time to export the current slice.",
       .icon = "Lightbulb",
       .action = "Try it",
       .close = "Got it",
       .placement = XTK_TIP_PLACE_BOTTOM,
       .lightdismiss = true,
       .open = false,
   });
   xtk_teachtip_oninvoke(txn, xtk_ref_local(tip), on_tip_action, ctx);
   xtk_teachtip_onclose(txn, xtk_ref_local(tip), on_tip_closed, ctx);

Common Patterns
---------------

Untargeted window-edge callout
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Set ``untargeted = true`` to detach the callout from its parent control and pin it relative to the window bounds (for example ``XTK_TIP_PLACE_BOTTOM_RIGHT``) without a tail:

.. code-block:: c

   XtkLocalId toast = xtk_teachtip_create(txn, parent, &(XtkTeachingTipProps){
       .set = XTK_TEACHTIP_TEXT_MASK | XTK_TEACHTIP_SUBTITLE_MASK |
              XTK_TEACHTIP_UNTARGETED_MASK | XTK_TEACHTIP_PLACEMENT_MASK |
              XTK_TEACHTIP_PLACEMENTMARGIN_MASK | XTK_TEACHTIP_OPEN_MASK,
       .text = "Update ready",
       .subtitle = "Restart the app to apply the latest runtime patch.",
       .untargeted = true,
       .placement = XTK_TIP_PLACE_BOTTOM_RIGHT,
       .placementmargin = 16.0f,
       .open = true,
   });

Inspecting close reason
~~~~~~~~~~~~~~~~~~~~~~~

``xtk_teachtip_onclose`` reports ``XtkTeachingTipCloseReason`` in ``e->payload.u.i32`` (``XTK_TIP_CLOSE_BUTTON = 0``, ``XTK_TIP_CLOSE_LIGHT_DISMISS = 1``, ``XTK_TIP_CLOSE_PROGRAMMATIC = 2``). Sync ``open`` with ``xtk_teachtip_setopen(&scene, tip_ctrl, false, (XtkChangeStamp){0})``.

Props & Events
--------------

``xtk_teachtip_create`` accepts ``XtkTeachingTipProps`` (``XTK_TEACHTIP_*_MASK``). Note that bitmask macros use the ``XTK_TEACHTIP_*`` prefix while the struct typedef is ``XtkTeachingTipProps``. For shared layout and accessibility fields, see :doc:`/imperative/transactions_and_events`.

.. list-table::
   :header-rows: 1
   :widths: 36 22 42

   * - Field / Setter
     - Type
     - Description
   * - ``open`` / ``xtk_teachtip_setopen``
     - ``bool``
     - Shows or dismisses the teaching tip popup.
   * - ``text``, ``subtitle``
     - ``char const *``
     - Header title and descriptive body message.
   * - ``icon`` / ``xtk_teachtip_seticon``
     - ``char const *``
     - Leading icon glyph name.
   * - ``action``, ``close``
     - ``char const *``
     - Optional action button and footer close button captions.
   * - ``actionaccent`` / ``xtk_teachtip_setactionaccent``
     - ``bool``
     - Renders the action button with ``XTK_BUTTON_ACCENT`` styling.
   * - ``placement`` / ``xtk_teachtip_setplacement``
     - ``XtkTeachingTipPlacement``
     - ``XTK_TIP_PLACE_AUTO``, ``TOP``, ``BOTTOM``, ``LEFT``, ``RIGHT``, corner variants, or ``CENTER``.
   * - ``untargeted`` / ``xtk_teachtip_setuntargeted``
     - ``bool``
     - Positions relative to the window rather than the parent target control.
   * - ``lightdismiss`` / ``xtk_teachtip_setlightdismiss``
     - ``bool``
     - Dismisses when clicking outside or pressing Escape.
   * - ``tail`` / ``xtk_teachtip_settail``
     - ``XtkTeachingTipTail``
     - ``XTK_TIP_TAIL_AUTO``, ``VISIBLE``, or ``COLLAPSED``.
   * - ``placementmargin`` / ``xtk_teachtip_setplacementmargin``
     - ``float``
     - Extra offset from the target or window edge in DIPs.

.. list-table::
   :header-rows: 1
   :widths: 34 22 44

   * - Event Hook
     - Payload
     - Description
   * - ``xtk_teachtip_oninvoke``
     - ``NONE``
     - Fires when the ``action`` button is clicked.
   * - ``xtk_teachtip_onclose``
     - ``I32`` (``u.i32``)
     - Fires ``XtkTeachingTipCloseReason`` when dismissed.
