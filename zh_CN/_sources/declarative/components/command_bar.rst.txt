CommandBar
==========

``xtk_commandbar`` displays primary toolbar actions alongside an overflow menu (``...``) for secondary or excess commands — register ``flux_controls_use(&flux_ctrl_commandbar)`` plus ``&flux_ctrl_appbarbutton``, ``&flux_ctrl_appbartoggle``, and ``&flux_ctrl_appbarsep`` for the child items you include.

Basic Usage
-----------

.. code-block:: c

   XtkEl *bar = xtk_commandbar(
       ui,
       (XtkCommandBarDesc){
           .open   = m->bar_open,
           .change = xtk_msg(MSG_BAR_OPEN),
       },
       xtk_kids(
           xtk_appbarbutton(ui, "Add",   (XtkAppBarDesc){.icon = "Add",   .click = xtk_msg(MSG_ADD)}),
           xtk_appbarbutton(ui, "Share", (XtkAppBarDesc){.icon = "Share", .click = xtk_msg(MSG_SHARE)}),
           xtk_appbarsep(ui, (XtkAppBarDesc){0}),
           xtk_appbartoggle(ui, "Pin",   (XtkAppBarDesc){
               .icon    = "Pin",
               .checked = m->pinned,
               .change  = xtk_msg(MSG_PIN),
           }),
           xtk_appbarbutton(ui, "Print", (XtkAppBarDesc){
               .icon      = "Print",
               .accel     = "Ctrl+P",
               .secondary = true,
               .click     = xtk_msg(MSG_PRINT),
           })
       )
   );

Common Patterns
---------------

Right-Side Labels with Dynamic Overflow
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Set ``.labels = XTK_LABEL_RIGHT`` for always-visible inline labels and ``.dynamic = true`` so primary commands move automatically into the overflow menu as the bar narrows. Use ``XtkAppBarDesc.order`` to control which commands spill first:

.. code-block:: c

   XtkEl *toolbar = xtk_commandbar(
       ui,
       (XtkCommandBarDesc){.labels = XTK_LABEL_RIGHT, .dynamic = true},
       xtk_kids(cmd_new, cmd_edit, cmd_delete, cmd_settings)
   );

Minimal Closed Mode
~~~~~~~~~~~~~~~~~~~

Set ``.mode = XTK_APPBAR_MINIMAL`` to collapse the closed bar into a thin strip showing only the ``...`` button until opened:

.. code-block:: c

   XtkEl *minimal = xtk_commandbar(
       ui,
       (XtkCommandBarDesc){.mode = XTK_APPBAR_MINIMAL},
       xtk_kids(cmd_add, cmd_print)
   );

Descriptor Fields
-----------------

``XtkCommandBarDesc`` (``xtk_commandbar``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 20 24 56

   * - Field
     - Type
     - Description
   * - ``open``
     - ``bool``
     - Expands the command bar and opens the overflow menu when ``true``.
   * - ``sticky``
     - ``bool``
     - Disables light-dismiss while open when ``true``.
   * - ``dynamic``
     - ``bool``
     - Moves primary commands that do not fit into the overflow menu automatically.
   * - ``disabled``
     - ``bool``
     - Disables the entire bar when ``true``.
   * - ``mode``
     - ``XtkAppBarMode``
     - Closed display mode: ``XTK_APPBAR_COMPACT`` (default), ``XTK_APPBAR_MINIMAL``, or ``XTK_APPBAR_HIDDEN``.
   * - ``labels``
     - ``XtkLabelPosition``
     - ``XTK_LABEL_BOTTOM`` (default), ``XTK_LABEL_RIGHT``, or ``XTK_LABEL_COLLAPSED``.
   * - ``more``
     - ``XtkOverflowButton``
     - Overflow button visibility: ``XTK_OVERFLOW_BUTTON_AUTO`` (default), ``XTK_OVERFLOW_BUTTON_VISIBLE``, or ``XTK_OVERFLOW_BUTTON_COLLAPSED``.
   * - ``change``
     - ``XtkMsg``
     - Posted when ``open`` changes; ``msg.b`` holds the new open state.

``XtkAppBarDesc`` (``xtk_appbarbutton``, ``xtk_appbartoggle``, ``xtk_appbarsep``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 22 20 58

   * - Field
     - Type
     - Description
   * - ``icon``
     - ``char const *``
     - Fluent icon name or UTF-8 glyph (buttons and toggles).
   * - ``accel``
     - ``char const *``
     - Keyboard accelerator hint shown in the overflow menu (for example ``"Ctrl+S"``).
   * - ``disabled``
     - ``bool``
     - Disables the command when ``true``.
   * - ``checked``
     - ``bool``
     - Checked state for ``xtk_appbartoggle``.
   * - ``secondary``
     - ``bool``
     - Places the item directly in the overflow menu when ``true``.
   * - ``label_collapsed``
     - ``bool``
     - Hides this button's text label on the primary bar.
   * - ``order``
     - ``int32_t``
     - Dynamic overflow priority order (higher non-zero orders overflow in order).
   * - ``click``
     - ``XtkMsg``
     - Posted when ``xtk_appbarbutton`` is invoked.
   * - ``change``
     - ``XtkMsg``
     - Posted when ``xtk_appbartoggle`` toggles; ``msg.b`` holds the new checked state.
