=======
TextBox
=======

``xtk_textbox_create`` edits single-line or multi-line plain UTF-8 text, while ``xtk_password_create`` masks typed characters for secrets. Register ``flux_controls_use(&flux_ctrl_textbox)`` and, if needed, ``flux_controls_use(&flux_ctrl_password)``.

Basic Usage
-----------

Copy ``e->payload.u.string.data`` up to ``e->payload.u.string.len`` inside ``onchange`` — the slice is borrowed only for the duration of the callback:

.. code-block:: c

   static uint32_t on_name_changed(void *user, XtkEvent const *e) {
       (void)user;
       char const *s = e->payload.u.string.data;
       uint32_t len = e->payload.u.string.len;
       (void)s;
       (void)len;
       return XTK_EVENT_HANDLED;
   }

   XtkLocalId tb = xtk_textbox_create(txn, parent, &(XtkTextBoxProps){
       .set = XTK_TEXTBOX_PLACEHOLDER_MASK | XTK_TEXTBOX_W_MASK,
       .placeholder = "Enter project name",
       .w = 280.0f,
   });
   xtk_textbox_onchange(txn, xtk_ref_local(tb), on_name_changed, NULL);

Common Patterns
---------------

Multi-line and read-only text boxes
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Enable ``multiline = true`` with an explicit height for notes or log output, and set ``readonly = true`` when users should be able to select and copy text without editing:

.. code-block:: c

   XtkLocalId notes = xtk_textbox_create(txn, parent, &(XtkTextBoxProps){
       .set = XTK_TEXTBOX_MULTILINE_MASK | XTK_TEXTBOX_READONLY_MASK |
              XTK_TEXTBOX_H_MASK | XTK_TEXTBOX_TEXT_MASK,
       .multiline = true,
       .readonly = true,
       .h = 140.0f,
       .text = "Build succeeded in 0.42s\n0 warnings",
   });

PasswordBox
~~~~~~~~~~~

``xtk_password_create`` accepts ``XtkInputProps`` (``XTK_INPUT_*_MASK``) and includes a built-in reveal button while held:

.. code-block:: c

   XtkLocalId pw = xtk_password_create(txn, parent, &(XtkInputProps){
       .set = XTK_INPUT_PLACEHOLDER_MASK | XTK_INPUT_W_MASK,
       .placeholder = "API token",
       .w = 280.0f,
   });
   xtk_password_onchange(txn, xtk_ref_local(pw), on_token_changed, ctx);

Normalizing text inside onchange
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Pass ``e->change`` back to ``xtk_textbox_settext`` whenever rewriting the box's value in response to user input:

.. code-block:: c

   xtk_textbox_settext(scene, tb_ctrl, trimmed, trimmed_len, e->change);

Props & Events
--------------

``xtk_textbox_create`` accepts ``XtkTextBoxProps`` (``XTK_TEXTBOX_*_MASK``). ``xtk_password_create`` accepts ``XtkInputProps`` (``XTK_INPUT_*_MASK``). For shared layout and accessibility fields, see :doc:`/imperative/transactions_and_events`.

.. list-table::
   :header-rows: 1
   :widths: 30 22 48

   * - Field / Setter
     - Type
     - Description
   * - ``text`` / ``settext``
     - ``char const *``
     - Current UTF-8 text content on ``TextBox`` or ``PasswordBox``.
   * - ``placeholder`` / ``setplaceholder``
     - ``char const *``
     - Hint string shown when ``text`` is empty.
   * - ``multiline`` / ``xtk_textbox_setmultiline``
     - ``bool``
     - Allows newline entry and vertical wrapping on ``TextBox``.
   * - ``readonly`` / ``xtk_textbox_setreadonly``
     - ``bool``
     - Prevents editing while preserving selection and clipboard copy on ``TextBox``.
   * - ``enabled`` / ``setenabled``
     - ``bool``
     - Enables or disables input focus and editing.

.. list-table::
   :header-rows: 1
   :widths: 34 24 42

   * - Event Hook
     - Payload
     - Description
   * - ``xtk_textbox_onchange``
     - ``STRING`` (``u.string``)
     - Fires on every edit with ``data`` and ``len``.
   * - ``xtk_password_onchange``
     - ``STRING`` (``u.string``)
     - Fires on every edit of a ``PasswordBox`` with ``data`` and ``len``.
