========
Expander
========

``xtk_expander_create`` displays a clickable header card that expands or collapses a child content container. Register ``flux_controls_use(&flux_ctrl_expander)`` (which automatically registers its internal ``exphead``, ``expbody``, and ``text`` modules).

Basic Usage
-----------

.. code-block:: c

   static uint32_t on_expander_toggle(void *user, XtkEvent const *e) {
       (void)user;
       bool expanded = e->payload.u.b;
       (void)expanded;
       return XTK_EVENT_HANDLED;
   }

   XtkLocalId exp = xtk_expander_create(txn, parent, &(XtkExpanderProps){
       .set = XTK_EXPANDER_TEXT_MASK | XTK_EXPANDER_EXPANDED_MASK | XTK_EXPANDER_W_MASK,
       .text = "Advanced network options",
       .expanded = true,
       .w = 420.0f,
   });
   xtk_expander_ontoggle(txn, xtk_ref_local(exp), on_expander_toggle, NULL);

   // Children parented to `exp` are placed inside the collapsible body
   xtk_checkbox_create(txn, xtk_ref_local(exp), &(XtkCheckBoxProps){
       .set = XTK_CHECKBOX_TEXT_MASK | XTK_CHECKBOX_CHECKED_MASK,
       .text = "Use hardware packet offload",
       .checked = true,
   });

Common Patterns
---------------

Structured body layout
~~~~~~~~~~~~~~~~~~~~~~

Parent a row or column ``xtk_container_create`` to ``xtk_ref_local(exp)`` when the collapsible body needs custom padding, gaps, or multiple rows:

.. code-block:: c

   XtkLocalId body = xtk_container_create(txn, xtk_ref_local(exp), &(XtkContainerProps){
       .set = XTK_CONTAINER_DIR_MASK | XTK_CONTAINER_GAP_MASK,
       .dir = XTK_STACK_COLUMN,
       .gap = 8.0f,
   });
   xtk_text_create(txn, xtk_ref_local(body), &(XtkTextProps){
       .set = XTK_TEXT_TEXT_MASK,
       .text = "Proxy endpoint",
   });
   xtk_textbox_create(txn, xtk_ref_local(body), &(XtkTextBoxProps){
       .set = XTK_TEXTBOX_PLACEHOLDER_MASK,
       .placeholder = "http://127.0.0.1:8080",
   });

Programmatic expand and collapse
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Toggle an existing expander from another control callback with ``xtk_expander_setexpanded``:

.. code-block:: c

   xtk_expander_setexpanded(scene, expander_ctrl, false, (XtkChangeStamp){0});

Props & Events
--------------

``xtk_expander_create`` accepts ``XtkExpanderProps`` (``XTK_EXPANDER_*_MASK``). Low-level part constructors ``xtk_exphead_create`` (``XtkItemProps``) and ``xtk_expbody_create`` (``XtkContainerProps``) are also available when building custom composite templates. For shared layout and accessibility fields, see :doc:`/imperative/transactions_and_events`.

.. list-table::
   :header-rows: 1
   :widths: 28 22 50

   * - Field / Setter
     - Type
     - Description
   * - ``text`` / ``xtk_expander_settext``
     - ``char const *``
     - Header label shown next to the chevron.
   * - ``expanded`` / ``xtk_expander_setexpanded``
     - ``bool``
     - Whether the body container is expanded (``false`` by default).
   * - ``contenth`` / ``xtk_expander_setcontenth``
     - ``float``
     - Explicit height for the expanded content area in DIPs when needed.

.. list-table::
   :header-rows: 1
   :widths: 32 24 44

   * - Event Hook
     - Payload
     - Description
   * - ``xtk_expander_ontoggle``
     - ``BOOL`` (``u.b``)
     - Fires ``true`` when expanded and ``false`` when collapsed by the user.
