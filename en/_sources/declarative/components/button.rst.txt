Button & RepeatButton
=====================

Trigger immediate actions with ``xtk_button`` (register ``flux_controls_use(&flux_ctrl_button)``) or fire repeated ticks while held down with ``xtk_repeat`` (register ``flux_controls_use(&flux_ctrl_repeat)``).

Basic Usage
-----------

.. code-block:: c

   XtkEl *save_btn = xtk_button(
       ui,
       "Save changes",
       (XtkButtonDesc){
           .style    = XTK_BUTTON_ACCENT,
           .disabled = !m->is_dirty,
           .click    = xtk_msg(MSG_SAVE),
       }
   );

Common Patterns
---------------

Button Styles
~~~~~~~~~~~~~

``XtkButtonDesc.style`` selects one of the four WinUI button appearances:

.. code-block:: c

   XtkEl *styles = xtk_row(
       ui,
       (XtkStackDesc){.gap = 8, .wrap = XENT_FLEX_WRAP},
       xtk_kids(
           xtk_button(ui, "Standard", (XtkButtonDesc){.style = XTK_BUTTON_STANDARD}),
           xtk_button(ui, "Accent",   (XtkButtonDesc){.style = XTK_BUTTON_ACCENT}),
           xtk_button(ui, "Subtle",   (XtkButtonDesc){.style = XTK_BUTTON_SUBTLE}),
           xtk_button(ui, "Text",     (XtkButtonDesc){.style = XTK_BUTTON_TEXT})
       )
   );

Buttons with Icons and Icon-Only Buttons
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Pass a Fluent icon name (or UTF-8 glyph codepoint) in ``.icon``. For an icon-only button, pass ``NULL`` as ``label`` and attach an accessible name with ``xtk_automation``:

.. code-block:: c

   XtkEl *with_icon = xtk_button(ui, "Share", (XtkButtonDesc){.icon = "Share", .click = xtk_msg(MSG_SHARE)});

   XtkEl *icon_only = xtk_automation(
       ui,
       xtk_button(ui, NULL, (XtkButtonDesc){.icon = "Mail", .click = xtk_msg(MSG_MAIL)}),
       &(XtkAutomation){.name = "Mail"}
   );

Hold-to-Repeat (``xtk_repeat``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

``xtk_repeat`` uses the same ``XtkButtonDesc`` and posts ``.click`` on initial press and repeatedly on the system auto-repeat interval while held:

.. code-block:: c

   XtkEl *step_up = xtk_repeat(ui, "Hold to increment", (XtkButtonDesc){.click = xtk_msg(MSG_STEP_UP)});

Descriptor Fields
-----------------

Both ``xtk_button(ui, label, desc)`` and ``xtk_repeat(ui, label, desc)`` accept ``XtkButtonDesc``:

.. list-table::
   :header-rows: 1
   :widths: 20 22 58

   * - Field
     - Type
     - Description
   * - ``style``
     - ``XtkButtonStyle``
     - ``XTK_BUTTON_STANDARD`` (default), ``XTK_BUTTON_SUBTLE``, ``XTK_BUTTON_TEXT``, or ``XTK_BUTTON_ACCENT``.
   * - ``disabled``
     - ``bool``
     - Disables pointer and keyboard invocation when ``true``.
   * - ``icon``
     - ``char const *``
     - Optional leading Fluent icon name (such as ``"Save"``) or UTF-8 glyph string.
   * - ``click``
     - ``XtkMsg``
     - Posted when clicked (or on each repeat tick for ``xtk_repeat``). Pre-filled payload fields are preserved.

For toggleable buttons, see :doc:`split_button` (``xtk_togglesplit``), :doc:`command_bar` (``xtk_appbartoggle``), and :doc:`toggle_switch`. See :doc:`/declarative/basics` for shared wrappers.
