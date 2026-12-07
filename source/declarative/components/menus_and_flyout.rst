MenuBar & DropDownButton
========================

Build top-level menu bars with ``xtk_menubar`` (register ``flux_controls_use(&flux_ctrl_menubar)`` and ``flux_controls_use(&flux_ctrl_menufly)``) and button-anchored menu flyouts with ``xtk_dropdown`` (register ``flux_controls_use(&flux_ctrl_dropdown)``, ``&flux_ctrl_menufly``, and ``&flux_ctrl_menuitem``).

Basic Usage
-----------

.. code-block:: c

   XtkEl *menubar = xtk_menubar(
       ui,
       (XtkMenuBarDesc){
           .menus = (XtkMenuDesc[]){
               {
                   .title = "File",
                   .items = (XtkMenuItemDesc[]){
                       {.label = "New",     .click = xtk_msg_i(MSG_MENU, 1)},
                       {.label = "Open...", .click = xtk_msg_i(MSG_MENU, 2)},
                       {.label = NULL},
                       {.label = "Exit",    .click = xtk_msg_i(MSG_MENU, 3)},
                   },
                   .nitem = 4,
               },
               {
                   .title = "Edit",
                   .items = (XtkMenuItemDesc[]){
                       {.label = "Undo", .icon = "Undo", .click = xtk_msg_i(MSG_MENU, 4)},
                       {.label = "Redo", .icon = "Redo", .click = xtk_msg_i(MSG_MENU, 5)},
                   },
                   .nitem = 2,
               },
           },
           .nmenu = 2,
       }
   );

Common Patterns
---------------

DropDownButton with Icons and Separators
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

``xtk_dropdown`` renders a button with a trailing chevron that opens a ``MenuFlyout`` when clicked or activated from the keyboard. Set ``.label = NULL`` on an ``XtkMenuItemDesc`` to insert a divider line:

.. code-block:: c

   XtkEl *actions = xtk_dropdown(
       ui,
       "Actions",
       (XtkDropdownDesc){
           .icon  = "More",
           .style = XTK_BUTTON_STANDARD,
           .items = (XtkMenuItemDesc[]){
               {.label = "Send email", .icon = "Mail",  .click = xtk_msg_i(MSG_ACTION, 1)},
               {.label = NULL},
               {.label = "Print",      .icon = "Print", .click = xtk_msg_i(MSG_ACTION, 2)},
           },
           .nitem = 3,
       }
   );

Descriptor Fields
-----------------

``XtkMenuBarDesc`` & ``XtkMenuDesc`` (``xtk_menubar``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 24 26 50

   * - Field
     - Type
     - Description
   * - ``XtkMenuBarDesc.menus``
     - ``XtkMenuDesc const *``
     - Array of ``nmenu`` top-level menus.
   * - ``XtkMenuBarDesc.nmenu``
     - ``int``
     - Number of top-level menus.
   * - ``XtkMenuDesc.title``
     - ``char const *``
     - Top-level menu bar item label (such as ``"File"``).
   * - ``XtkMenuDesc.items``
     - ``XtkMenuItemDesc const *``
     - Array of ``nitem`` flyout entries.
   * - ``XtkMenuDesc.nitem``
     - ``int``
     - Number of items in ``items``.

``XtkDropdownDesc`` & ``XtkMenuItemDesc`` (``xtk_dropdown``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 26 26 48

   * - Field
     - Type
     - Description
   * - ``XtkDropdownDesc.style``
     - ``XtkButtonStyle``
     - ``XTK_BUTTON_STANDARD`` (default), ``XTK_BUTTON_SUBTLE``, ``XTK_BUTTON_TEXT``, or ``XTK_BUTTON_ACCENT``.
   * - ``XtkDropdownDesc.disabled``
     - ``bool``
     - Disables the dropdown button when ``true``.
   * - ``XtkDropdownDesc.icon``
     - ``char const *``
     - Optional leading Fluent icon name or glyph on the button.
   * - ``XtkDropdownDesc.items``, ``nitem``
     - ``XtkMenuItemDesc const *``, ``int``
     - Flyout menu items and count.
   * - ``XtkMenuItemDesc.label``
     - ``char const *``
     - Menu row text, or ``NULL`` to draw a separator line.
   * - ``XtkMenuItemDesc.icon``
     - ``char const *``
     - Optional leading Fluent icon name or glyph on the menu row.
   * - ``XtkMenuItemDesc.disabled``
     - ``bool``
     - Disables the menu row when ``true``.
   * - ``XtkMenuItemDesc.click``
     - ``XtkMsg``
     - Posted when the menu row is selected.
