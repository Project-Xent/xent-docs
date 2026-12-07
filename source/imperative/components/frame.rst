=====
Frame
=====

``xtk_frame_create`` hosts a single active page subtree and plays Fluent entrance, slide, or drill transitions whenever you swap its child page and increment ``page_key``. Register ``flux_controls_use(&flux_ctrl_frame)``.

Basic Usage
-----------

.. code-block:: c

   XtkLocalId frame = xtk_frame_create(txn, parent, &(XtkFrameProps){
       .set = XTK_FRAME_TRANSITION_MASK | XTK_FRAME_PAGE_KEY_MASK | XTK_FRAME_GROW_MASK,
       .transition = XTK_NAV_TRANSITION_ENTRANCE,
       .page_key = 1,
       .grow = 1.0f,
   });

   XtkLocalId page = xtk_container_create(txn, xtk_ref_local(frame), &(XtkContainerProps){
       .set = XTK_CONTAINER_FILL_MASK,
       .fill = true,
   });

Common Patterns
---------------

Swapping pages with ``xtk_nav_recommended_transition``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Use ``xtk_nav_recommended_transition(prev_index, next_index, pane_mode)`` from ``<xtk/xtk.h>`` to pick the right transition automatically (vertical entrance for left-nav panes, left/right horizontal slide for top-nav panes). Drop the outgoing page root, update ``transition`` and ``page_key``, and create the incoming page root in the **same** ``XtkTxn``:

.. code-block:: c

   XtkNavTransitionKind tr = xtk_nav_recommended_transition(
       app->prev_page, app->next_page, XTK_NAV_PANE_TOP);

   XtkTxn txn;
   xtk_txn_begin(&app->scene, &txn);

   if (app->page_root != XTK_CTRL_INVALID) {
       xtk_txn_drop(&txn, xtk_ref_existing(app->page_root));
   }
   xtk_txn_set(&txn, xtk_ref_existing(app->frame), XTK_PROP_FRAME_TRANSITION,
       (XtkValue){.kind = XTK_VALUE_ENUM, .u.u32 = (uint32_t)tr}, (XtkChangeStamp){0});
   xtk_txn_set(&txn, xtk_ref_existing(app->frame), XTK_PROP_FRAME_PAGE_KEY,
       (XtkValue){.kind = XTK_VALUE_I32, .u.i32 = ++app->nav_seq}, (XtkChangeStamp){0});

   XtkLocalId next_root = build_next_page(&txn, xtk_ref_existing(app->frame));

   XtkBatchResult *res = xtk_txn_commit(&txn, NULL);
   for (uint32_t i = 0; res && i < res->control_count; i++) {
       if (res->controls[i].local == next_root) app->page_root = res->controls[i].control;
   }
   xtk_batchresult_destroy(res);

Drill-in and back navigation
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Use ``XTK_NAV_TRANSITION_DRILL_IN`` with ``is_back = false`` when navigating deeper into a detail page, and ``is_back = true`` when returning to the parent list so the zoom direction reverses:

.. code-block:: c

   xtk_txn_set(&txn, xtk_ref_existing(frame_ctrl), XTK_PROP_FRAME_TRANSITION,
       (XtkValue){.kind = XTK_VALUE_ENUM, .u.u32 = XTK_NAV_TRANSITION_DRILL_IN},
       (XtkChangeStamp){0});
   xtk_txn_set(&txn, xtk_ref_existing(frame_ctrl), XTK_PROP_FRAME_BACK,
       (XtkValue){.kind = XTK_VALUE_BOOL, .u.b = going_back},
       (XtkChangeStamp){0});

Props & Events
--------------

``xtk_frame_create`` accepts ``XtkFrameProps`` (``XTK_FRAME_*_MASK``) and exposes no custom events beyond shared keyboard hooks. For shared layout fields and motion APIs, see :doc:`/imperative/transactions_and_events` and :doc:`/guides/motion_and_transitions`.

.. list-table::
   :header-rows: 1
   :widths: 32 24 44

   * - Field / Setter
     - Type
     - Description
   * - ``transition`` / ``xtk_frame_settransition``
     - ``XtkNavTransitionKind``
     - ``XTK_NAV_TRANSITION_ENTRANCE``, ``SLIDE_RIGHT``, ``SLIDE_LEFT``, ``SLIDE_BOTTOM``, ``DRILL_IN``, or ``SUPPRESS``.
   * - ``is_back`` / ``xtk_frame_setis_back``
     - ``bool``
     - Reverses transition direction for back navigation (such as drill-out).
   * - ``page_key`` / ``xtk_frame_setpage_key``
     - ``int32_t``
     - Changing this key triggers the configured transition between outgoing and incoming children.
