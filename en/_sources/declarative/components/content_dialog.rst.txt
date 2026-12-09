ContentDialog
=============

``xtk_dialog`` presents a modal dialog overlay with up to three action buttons (primary, secondary, close) and a focus-trapped body container — register ``flux_controls_use(&flux_ctrl_dialog)``.

Basic Usage
-----------

.. code-block:: c

   XtkEl *confirm = xtk_dialog(
       ui,
       "Delete project?",
       (XtkDialogDesc){
           .open           = m->confirm_delete,
           .primary        = "Delete",
           .close          = "Cancel",
           .default_button = XTK_DIALOG_BUTTON_CLOSE,
           .w              = 400.0f,
           .contenth       = 56.0f,
           .result         = xtk_msg(MSG_DELETE_RESULT),
       },
       xtk_kids(
           xtk_text(
               ui,
               "All local snapshots will be removed permanently.",
               (XtkTextDesc){.size = 14}
           )
       )
   );

Common Patterns
---------------

Handling Dialog Results
~~~~~~~~~~~~~~~~~~~~~~~

Place ``xtk_dialog`` anywhere in your ``view()`` tree and drive its visibility from a boolean flag in ``Model``. Clicking a button or pressing ``Escape`` posts ``.result`` with an ``XtkDialogResult`` in ``msg.i`` (``XTK_DIALOG_NONE``, ``XTK_DIALOG_PRIMARY``, or ``XTK_DIALOG_SECONDARY``):

.. code-block:: c

   case MSG_DELETE_OPEN:
       m->confirm_delete = true;
       break;
   case MSG_DELETE_RESULT:
       m->confirm_delete = false;
       if (msg.i == XTK_DIALOG_PRIMARY) {
           delete_project(m);
       }
       break;

Three-Button Dialog with Interactive Form Content
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Supply ``.secondary`` alongside ``.primary`` and ``.close``, and place inputs directly inside the dialog's ``children``:

.. code-block:: c

   XtkEl *unsaved = xtk_dialog(
       ui,
       "Save changes before closing?",
       (XtkDialogDesc){
           .open           = m->unsaved_open,
           .primary        = "Save",
           .secondary      = "Don't save",
           .close          = "Cancel",
           .default_button = XTK_DIALOG_BUTTON_PRIMARY,
           .w              = 440.0f,
           .contenth       = 96.0f,
           .result         = xtk_msg(MSG_UNSAVED_RESULT),
       },
       xtk_kids(
           xtk_text(ui, "Your draft has unsaved edits.", (XtkTextDesc){0}),
           xtk_checkbox(ui, "Always save automatically", (XtkToggleDesc){
               .checked = m->autosave,
               .change  = xtk_msg(MSG_AUTOSAVE),
           })
       )
   );

Descriptor Fields
-----------------

The ``title`` argument to ``xtk_dialog(ui, title, desc, children)`` sets the dialog heading.

.. list-table::
   :header-rows: 1
   :widths: 22 24 54

   * - Field
     - Type
     - Description
   * - ``open``
     - ``bool``
     - Shows the modal overlay and traps keyboard focus while ``true``.
   * - ``primary``
     - ``char const *``
     - Primary button label (omitted when ``NULL``).
   * - ``secondary``
     - ``char const *``
     - Optional secondary button label (omitted when ``NULL``).
   * - ``close``
     - ``char const *``
     - Close/cancel button label (omitted when ``NULL``).
   * - ``w``, ``contenth``
     - ``float``
     - Dialog width (default ``400.0f``) and body content height (default ``120.0f``) in DIPs.
   * - ``default_button``
     - ``XtkDialogButton``
     - Accent/Enter default button: ``XTK_DIALOG_BUTTON_NONE``, ``XTK_DIALOG_BUTTON_PRIMARY``, ``XTK_DIALOG_BUTTON_SECONDARY``, or ``XTK_DIALOG_BUTTON_CLOSE``.
   * - ``result``
     - ``XtkMsg``
     - Posted when dismissed; ``msg.i`` is ``XTK_DIALOG_NONE`` (``0``), ``XTK_DIALOG_PRIMARY`` (``1``), or ``XTK_DIALOG_SECONDARY`` (``2``).
