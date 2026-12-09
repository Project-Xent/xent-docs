SplitButton & ToggleSplitButton
===============================

Combine a primary action with a chevron flyout menu of related commands using ``xtk_split`` or ``xtk_togglesplit`` — register ``flux_controls_use(&flux_ctrl_split)`` (or ``&flux_ctrl_togglesplit``) along with ``flux_controls_use(&flux_ctrl_menufly)`` and ``flux_controls_use(&flux_ctrl_menuitem)``.

Basic Usage
-----------

.. code-block:: c

   XtkEl *save_split = xtk_split(
       ui,
       "Save",
       (XtkSplitDesc){
           .icon  = "Save",
           .click = xtk_msg(MSG_SAVE),
           .items = (XtkMenuItemDesc[]){
               {.label = "Save as...", .click = xtk_msg_i(MSG_SAVE_ALT, 0)},
               {.label = "Save all",   .click = xtk_msg_i(MSG_SAVE_ALT, 1)},
           },
           .nitem = 2,
       }
   );

Common Patterns
---------------

ToggleSplitButton for Stateful Formatting
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

``xtk_togglesplit`` turns the left button zone into a checked toggle (posting ``msg.b`` via ``.toggle``) while keeping the right chevron zone as a flyout menu:

.. code-block:: c

   XtkEl *list_style = xtk_togglesplit(
       ui,
       "Bullets",
       (XtkSplitDesc){
           .icon    = "List",
           .checked = m->list_enabled,
           .toggle  = xtk_msg(MSG_LIST_TOGGLE),
           .click   = xtk_msg(MSG_LIST_PRIMARY),
           .items   = (XtkMenuItemDesc[]){
               {.label = "Bulleted list", .click = xtk_msg_i(MSG_LIST_KIND, 0)},
               {.label = "Numbered list", .click = xtk_msg_i(MSG_LIST_KIND, 1)},
               {.label = NULL},
               {.label = "Clear list",    .click = xtk_msg_i(MSG_LIST_KIND, 2)},
           },
           .nitem = 4,
       }
   );

An ``XtkMenuItemDesc`` entry with ``.label = NULL`` renders a horizontal menu separator inside the flyout.

Descriptor Fields
-----------------

Both ``xtk_split(ui, label, desc)`` and ``xtk_togglesplit(ui, label, desc)`` take ``XtkSplitDesc``:

.. list-table::
   :header-rows: 1
   :widths: 20 26 54

   * - Field
     - Type
     - Description
   * - ``disabled``
     - ``bool``
     - Disables both the primary zone and the menu chevron when ``true``.
   * - ``icon``
     - ``char const *``
     - Optional leading Fluent icon name or UTF-8 glyph.
   * - ``click``
     - ``XtkMsg``
     - Posted when the primary left zone is activated.
   * - ``items``
     - ``XtkMenuItemDesc const *``
     - Array of ``nitem`` menu items (``.label``, ``.icon``, ``.disabled``, ``.click``; ``.label = NULL`` for separator).
   * - ``nitem``
     - ``int``
     - Number of entries in ``items``.
   * - ``checked``
     - ``bool``
     - Checked state for ``xtk_togglesplit`` (ignored by ``xtk_split``).
   * - ``toggle``
     - ``XtkMsg``
     - Posted by ``xtk_togglesplit`` when checked state changes; ``msg.b`` holds the new ``bool`` state.

See :doc:`menus_and_flyout` for ``xtk_dropdown`` and ``xtk_menubar``, and :doc:`/declarative/basics` for shared wrappers.
