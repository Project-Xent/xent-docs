========
FlipView
========

``xtk_flip_create`` displays one child page at a time with animated horizontal or vertical previous/next navigation buttons. Register ``flux_controls_use(&flux_ctrl_flip)``.

Basic Usage
-----------

Add each slide as a direct child of ``xtk_flip_create``:

.. code-block:: c

   XtkLocalId flip = xtk_flip_create(txn, parent, &(XtkFlipProps){
       .set = XTK_FLIP_SEL_MASK | XTK_FLIP_W_MASK | XTK_FLIP_H_MASK,
       .sel = 0,
       .w = 420.0f,
       .h = 240.0f,
   });
   xtk_flip_onselect(txn, xtk_ref_local(flip), on_slide_changed, ctx);

   char const *titles[] = {"Welcome", "Connect", "Ready"};
   for (int i = 0; i < 3; i++) {
       XtkLocalId slide = xtk_card_create(txn, xtk_ref_local(flip), &(XtkContainerProps){
           .set = XTK_CONTAINER_ITEMS_MASK | XTK_CONTAINER_JUSTIFY_MASK |
                  XTK_CONTAINER_FILL_MASK,
           .items = XENT_FLEX_ALIGN_CENTER,
           .justify = XENT_FLEX_JUSTIFY_CENTER,
           .fill = true,
       });
       xtk_text_create(txn, xtk_ref_local(slide), &(XtkTextProps){
           .set = XTK_TEXT_TEXT_MASK | XTK_TEXT_FONTSIZE_MASK,
           .text = titles[i],
           .fontsize = 24.0f,
       });
   }

Common Patterns
---------------

Syncing FlipView with a PipsPager dot strip
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Pair ``xtk_flip_create`` with ``xtk_pips_create`` (registering ``&flux_ctrl_pips``) and update the counterpart's ``sel`` property whenever either control fires ``onselect``:

.. code-block:: c

   static uint32_t on_flip_selected(void *user, XtkEvent const *e) {
       CarouselCtx *ctx = user;
       xtk_pips_setsel(&ctx->scene, ctx->pips_ctrl, e->payload.u.i32, (XtkChangeStamp){0});
       return XTK_EVENT_HANDLED;
   }

   static uint32_t on_pips_selected(void *user, XtkEvent const *e) {
       CarouselCtx *ctx = user;
       xtk_flip_setsel(&ctx->scene, ctx->flip_ctrl, e->payload.u.i32, (XtkChangeStamp){0});
       return XTK_EVENT_HANDLED;
   }

Vertical FlipView
~~~~~~~~~~~~~~~~~

Set ``dir = XTK_STACK_COLUMN`` to place navigation arrows at the top and bottom and slide pages vertically:

.. code-block:: c

   xtk_flip_setdir(scene, flip_ctrl, XTK_STACK_COLUMN, (XtkChangeStamp){0});

Props & Events
--------------

``xtk_flip_create`` accepts ``XtkFlipProps`` (``XTK_FLIP_*_MASK``). For shared layout and accessibility fields, see :doc:`/imperative/transactions_and_events`.

.. list-table::
   :header-rows: 1
   :widths: 30 24 46

   * - Field / Setter
     - Type
     - Description
   * - ``sel`` / ``xtk_flip_setsel``
     - ``int32_t``
     - Zero-based index of the active child page.
   * - ``dir`` / ``xtk_flip_setdir``
     - ``XtkStackDirection``
     - ``XTK_STACK_ROW`` (horizontal, default) or ``XTK_STACK_COLUMN`` (vertical).

.. list-table::
   :header-rows: 1
   :widths: 34 22 44

   * - Event Hook
     - Payload
     - Description
   * - ``xtk_flip_onselect``
     - ``I32`` (``u.i32``)
     - Fires with the zero-based index of the newly visible child page.
   * - ``xtk_flip_oninvoke``
     - ``NONE``
     - Fires when a page step button is invoked.
