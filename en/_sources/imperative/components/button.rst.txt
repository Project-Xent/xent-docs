======
Button
======

``xtk_button_create`` triggers an immediate action, ``xtk_toggle_create`` maintains an on/off pressed state, and ``xtk_repeat_create`` fires repeatedly while held down. Register ``flux_controls_use(&flux_ctrl_button)``, ``&flux_ctrl_toggle``, or ``&flux_ctrl_repeat`` for the variants you use.

Basic Usage
-----------

.. code-block:: c

   static uint32_t on_save(void *user, XtkEvent const *e) {
       (void)e;
       (void)user;
       return XTK_EVENT_HANDLED;
   }

   XtkLocalId btn = xtk_button_create(txn, parent, &(XtkButtonProps){
       .set = XTK_BUTTON_TEXT_MASK | XTK_BUTTON_STYLE_MASK,
       .text = "Save changes",
       .style = XTK_BUTTON_ACCENT,
   });
   xtk_button_oninvoke(txn, xtk_ref_local(btn), on_save, NULL);

Common Patterns
---------------

Button styles and icons
~~~~~~~~~~~~~~~~~~~~~~~

Choose ``XTK_BUTTON_STANDARD``, ``XTK_BUTTON_ACCENT``, ``XTK_BUTTON_SUBTLE``, or ``XTK_BUTTON_TEXT``. Always set ``aname`` on icon-only buttons so screen readers announce a label:

.. code-block:: c

   // Icon + label button
   xtk_button_create(txn, parent, &(XtkButtonProps){
       .set = XTK_BUTTON_TEXT_MASK | XTK_BUTTON_ICON_MASK,
       .text = "Refresh",
       .icon = "Refresh",
   });

   // Subtle icon-only button
   xtk_button_create(txn, parent, &(XtkButtonProps){
       .set = XTK_BUTTON_ICON_MASK | XTK_BUTTON_STYLE_MASK |
              XTK_BUTTON_TIP_MASK | XTK_BUTTON_ANAME_MASK,
       .icon = "Settings",
       .style = XTK_BUTTON_SUBTLE,
       .tip = "Open settings",
       .aname = "Open settings",
   });

ToggleButton
~~~~~~~~~~~~

``xtk_toggle_create`` flips ``checked`` on each click and delivers the new boolean in ``e->payload.u.b``:

.. code-block:: c

   XtkLocalId pin = xtk_toggle_create(txn, parent, &(XtkToggleProps){
       .set = XTK_TOGGLE_TEXT_MASK | XTK_TOGGLE_CHECKED_MASK,
       .text = "Pin window",
       .checked = false,
   });
   xtk_toggle_onchange(txn, xtk_ref_local(pin), on_pin_toggled, ctx);

RepeatButton
~~~~~~~~~~~~

``xtk_repeat_create`` accepts ``XtkButtonProps`` and fires ``xtk_repeat_oninvoke`` on press and continuously after the system repeat delay while held:

.. code-block:: c

   XtkLocalId step_up = xtk_repeat_create(txn, parent, &(XtkButtonProps){
       .set = XTK_BUTTON_TEXT_MASK,
       .text = "+1",
   });
   xtk_repeat_oninvoke(txn, xtk_ref_local(step_up), on_increment, ctx);

Props & Events
--------------

``xtk_button_create`` and ``xtk_repeat_create`` accept ``XtkButtonProps`` (``XTK_BUTTON_*_MASK``). ``xtk_toggle_create`` accepts ``XtkToggleProps`` (``XTK_TOGGLE_*_MASK``; set an icon on a toggle button via ``xtk_txn_set`` with ``XTK_PROP_ICON``). For shared layout and accessibility fields, see :doc:`/imperative/transactions_and_events`.

.. list-table::
   :header-rows: 1
   :widths: 28 24 48

   * - Field / Setter
     - Type
     - Description
   * - ``text`` / ``settext``
     - ``char const *``
     - Button caption text.
   * - ``icon`` / ``xtk_button_seticon``
     - ``char const *``
     - Named Segoe Fluent glyph (for example ``"Add"``, ``"Delete"``) or UTF-8 codepoint.
   * - ``style`` / ``xtk_button_setstyle``
     - ``XtkButtonStyle``
     - ``XTK_BUTTON_STANDARD``, ``SUBTLE``, ``TEXT``, or ``ACCENT``.
   * - ``checked`` / ``xtk_toggle_setchecked``
     - ``bool``
     - Pressed state on ``ToggleButton``.
   * - ``enabled`` / ``setenabled``
     - ``bool``
     - Enables or disables pointer and keyboard interaction.

.. list-table::
   :header-rows: 1
   :widths: 34 22 44

   * - Event Hook
     - Payload
     - Description
   * - ``xtk_button_oninvoke`` / ``xtk_repeat_oninvoke``
     - ``NONE``
     - Fires when clicked or activated via Space / Enter.
   * - ``xtk_toggle_onchange``
     - ``BOOL`` (``u.b``)
     - Fires with the updated ``checked`` state when a ``ToggleButton`` flips.
