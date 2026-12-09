TextBox & PasswordBox
=====================

Capture single-line or multiline text with ``xtk_textbox`` (register ``flux_controls_use(&flux_ctrl_textbox)``) and masked secrets with ``xtk_password`` (register ``flux_controls_use(&flux_ctrl_password)``).

Basic Usage
-----------

.. code-block:: c

   // Inside update():
   case MSG_NAME:
       snprintf(m->name, sizeof(m->name), "%s", msg.ptr ? (char const *)msg.ptr : "");
       break;

   // Inside view():
   XtkEl *name_box = xtk_sized(
       xtk_textbox(
           ui,
           "Enter your name",
           (XtkTextBoxDesc){
               .content = m->name,
               .change  = xtk_msg(MSG_NAME),
           }
       ),
       300.0f,
       NAN
   );

Common Patterns
---------------

Auto-Growing vs. Fixed-Height Multiline
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Set ``.multiline = true`` to allow ``Enter`` newlines and line wrapping. Leave the height as ``NAN`` so the box grows automatically with its line count, or pass a pixel height to ``xtk_sized`` to cap the height and scroll internally:

.. code-block:: c

   // Auto-height multiline: expands as lines are added
   XtkEl *auto_notes = xtk_sized(
       xtk_textbox(ui, "Add a comment...", (XtkTextBoxDesc){
           .content   = m->comment,
           .multiline = true,
           .change    = xtk_msg(MSG_COMMENT),
       }),
       380.0f,
       NAN
   );

   // Fixed-height read-only log viewer
   XtkEl *log_box = xtk_sized(
       xtk_textbox(ui, "", (XtkTextBoxDesc){
           .content   = m->build_log,
           .multiline = true,
           .readonly  = true,
       }),
       380.0f,
       120.0f
   );

Password Input (``xtk_password``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

``xtk_password`` shares ``XtkTextBoxDesc`` (single-line) and masks typed characters while providing a press-and-hold reveal button:

.. code-block:: c

   XtkEl *pwd = xtk_sized(
       xtk_password(
           ui,
           "Enter password",
           (XtkTextBoxDesc){
               .content = m->password,
               .change  = xtk_msg(MSG_PASSWORD),
           }
       ),
       300.0f,
       NAN
   );

Descriptor Fields
-----------------

The ``placeholder`` argument to ``xtk_textbox(ui, placeholder, desc)`` and ``xtk_password(ui, placeholder, desc)`` is shown whenever ``content`` is empty.

.. list-table::
   :header-rows: 1
   :widths: 20 20 60

   * - Field
     - Type
     - Description
   * - ``content``
     - ``char const *``
     - Current UTF-8 text displayed in the input.
   * - ``disabled``
     - ``bool``
     - Disables editing, selection, and focus when ``true``.
   * - ``multiline``
     - ``bool``
     - Enables multi-line wrapping and ``Enter`` newlines on ``xtk_textbox``.
   * - ``readonly``
     - ``bool``
     - Allows selection and ``Ctrl+C`` copy while blocking text edits on ``xtk_textbox``.
   * - ``change``
     - ``XtkMsg``
     - Posted on user edits; ``msg.ptr`` is a temporary ``char const *`` valid during ``update()``.

See :doc:`/declarative/basics` for attaching keyboard shortcuts with ``xtk_on_keydown``.
