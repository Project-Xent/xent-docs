=============
ContentDialog
=============

``xtk_dialog_create`` presents a modal overlay dialog with a smoke backdrop, focus trap, title, custom body controls, and up to three command buttons (Primary, Secondary, Close). Register ``flux_controls_use(&flux_ctrl_dialog)`` (which automatically registers ``dialogbody``, ``card``, ``button``, and ``text``).

Basic Usage
-----------

Create the dialog once with ``open = false``, parent any body controls directly under ``xtk_ref_local(dlg)``, and open it later via ``xtk_dialog_setopen``:

.. code-block:: c

   static uint32_t on_dialog_closed(void *user, XtkEvent const *e) {
       DialogCtx *ctx = user;
       XtkDialogResult res = (XtkDialogResult)e->payload.u.i32;
       xtk_dialog_setopen(&ctx->scene, ctx->dialog_ctrl, false, (XtkChangeStamp){0});
       if (res == XTK_DIALOG_PRIMARY) {
           // User clicked "Save"
       } else if (res == XTK_DIALOG_SECONDARY) {
           // User clicked "Don't Save"
       }
       return XTK_EVENT_HANDLED;
   }

   XtkLocalId dlg = xtk_dialog_create(txn, parent, &(XtkDialogProps){
       .set = XTK_DIALOG_TEXT_MASK | XTK_DIALOG_PRIMARY_MASK |
              XTK_DIALOG_SECONDARY_MASK | XTK_DIALOG_CLOSE_MASK |
              XTK_DIALOG_DEFAULT_BUTTON_MASK | XTK_DIALOG_OPEN_MASK,
       .text = "Save changes before closing?",
       .primary = "Save",
       .secondary = "Don't Save",
       .close = "Cancel",
       .default_button = XTK_DIALOG_BUTTON_PRIMARY,
       .open = false,
   });
   xtk_dialog_onclose(txn, xtk_ref_local(dlg), on_dialog_closed, ctx);

   xtk_text_create(txn, xtk_ref_local(dlg), &(XtkTextProps){
       .set = XTK_TEXT_TEXT_MASK | XTK_TEXT_TEXTWRAP_MASK,
       .text = "Unsaved edits in untitled.c will be lost if you close without saving.",
       .textwrap = true,
   });

Common Patterns
---------------

Opening the dialog on button click
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Resolve the dialog's ``XtkLocalId`` into a persistent ``XtkCtrl`` handle after commit, then call ``xtk_dialog_setopen`` from any button handler:

.. code-block:: c

   xtk_dialog_setopen(&ctx->scene, ctx->dialog_ctrl, true, (XtkChangeStamp){0});

Rich form body inside a dialog
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Children parented to ``xtk_ref_local(dlg)`` are routed directly into the dialog's body container (``xtk_dialogbody_create`` is also available). Add inputs such as ``xtk_textbox_create`` or ``xtk_checkbox_create`` just as you would inside a ``container``:

.. code-block:: c

   XtkLocalId body = xtk_container_create(txn, xtk_ref_local(dlg), &(XtkContainerProps){
       .set = XTK_CONTAINER_DIR_MASK | XTK_CONTAINER_GAP_MASK,
       .dir = XTK_STACK_COLUMN,
       .gap = 10.0f,
   });
   xtk_textbox_create(txn, xtk_ref_local(body), &(XtkTextBoxProps){
       .set = XTK_TEXTBOX_PLACEHOLDER_MASK,
       .placeholder = "Branch name",
   });

Props & Events
--------------

``xtk_dialog_create`` accepts ``XtkDialogProps`` (``XTK_DIALOG_*_MASK``). Omit ``primary``, ``secondary``, or ``close`` to hide that button in the footer. For shared layout and accessibility fields, see :doc:`/imperative/transactions_and_events`.

.. list-table::
   :header-rows: 1
   :widths: 36 20 44

   * - Field / Setter
     - Type
     - Description
   * - ``open`` / ``xtk_dialog_setopen``
     - ``bool``
     - Shows or dismisses the modal overlay and smoke backdrop.
   * - ``text`` / ``xtk_dialog_settext``
     - ``char const *``
     - Dialog header title.
   * - ``primary``, ``secondary``, ``close``
     - ``char const *``
     - Footer button labels; leave unset or empty to hide a button.
   * - ``default_button`` / ``xtk_dialog_setdefault_button``
     - ``XtkDialogButton``
     - Accent-styled Enter-key button: ``XTK_DIALOG_BUTTON_NONE``, ``PRIMARY``, ``SECONDARY``, or ``CLOSE``.
   * - ``w``, ``contenth``
     - ``float``
     - Optional dialog width and body height overrides in DIPs.

.. list-table::
   :header-rows: 1
   :widths: 34 22 44

   * - Event Hook
     - Payload
     - Description
   * - ``xtk_dialog_onclose``
     - ``I32`` (``u.i32``)
     - Fires ``XtkDialogResult``: ``XTK_DIALOG_NONE = 0`` (Close / Escape), ``XTK_DIALOG_PRIMARY = 1``, or ``XTK_DIALOG_SECONDARY = 2``.
   * - ``xtk_dialog_oninvoke``
     - ``NONE``
     - Fires when the primary dialog action is invoked.
