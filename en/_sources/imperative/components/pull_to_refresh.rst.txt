===============
Pull to Refresh
===============

``xtk_refresh_create`` wraps a scrollable list or viewport with an overscroll spinner gesture and programmatic refresh state. Register ``flux_controls_use(&flux_ctrl_refresh)``.

Basic Usage
-----------

Place a ``xtk_list_create`` or ``xtk_scroll_create`` child inside ``xtk_refresh_create``, subscribe to ``xtk_refresh_onrefresh``, and clear ``refreshing`` once the reload completes:

.. code-block:: c

   static uint32_t on_feed_refresh(void *user, XtkEvent const *e) {
       (void)e;
       FeedCtx *ctx = user;
       // Start async fetch or reload items; when finished:
       xtk_refresh_setrefreshing(&ctx->scene, ctx->refresh_ctrl, false, (XtkChangeStamp){0});
       return XTK_EVENT_HANDLED;
   }

   XtkLocalId ref = xtk_refresh_create(txn, parent, &(XtkRefreshProps){
       .set = XTK_REFRESH_DIRECTION_MASK | XTK_REFRESH_GROW_MASK,
       .direction = XTK_PULL_TOP_TO_BOTTOM,
       .grow = 1.0f,
   });
   xtk_refresh_onrefresh(txn, xtk_ref_local(ref), on_feed_refresh, ctx);

   xtk_list_create(txn, xtk_ref_local(ref), &(XtkListProps){
       .set = XTK_LIST_NITEM_MASK | XTK_LIST_ITEMH_MASK | XTK_LIST_GROW_MASK,
       .nitem = 50,
       .itemh = 44.0f,
       .grow = 1.0f,
   });

Common Patterns
---------------

Triggering refresh from a toolbar button
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Set ``refreshing = true`` with ``xtk_refresh_setrefreshing`` to display the pull indicator spinner while a button-initiated sync runs:

.. code-block:: c

   xtk_refresh_setrefreshing(scene, refresh_ctrl, true, (XtkChangeStamp){0});

Customizing pull threshold and direction
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Adjust ``visualizer`` (indicator travel size in DIPs), ``threshold`` (pull ratio required to arm), or ``direction`` for horizontal timelines:

.. code-block:: c

   XtkLocalId horiz = xtk_refresh_create(txn, parent, &(XtkRefreshProps){
       .set = XTK_REFRESH_DIRECTION_MASK | XTK_REFRESH_VISUALIZER_MASK |
              XTK_REFRESH_THRESHOLD_MASK,
       .direction = XTK_PULL_LEFT_TO_RIGHT,
       .visualizer = 64.0f,
       .threshold = 0.8f,
   });

Props & Events
--------------

``xtk_refresh_create`` accepts ``XtkRefreshProps`` (``XTK_REFRESH_*_MASK``). For shared layout and accessibility fields, see :doc:`/imperative/transactions_and_events`.

.. list-table::
   :header-rows: 1
   :widths: 34 22 44

   * - Field / Setter
     - Type
     - Description
   * - ``refreshing`` / ``xtk_refresh_setrefreshing``
     - ``bool``
     - Shows or hides the active refresh spinner.
   * - ``direction`` / ``xtk_refresh_setdirection``
     - ``XtkPullDirection``
     - ``XTK_PULL_TOP_TO_BOTTOM``, ``LEFT_TO_RIGHT``, ``RIGHT_TO_LEFT``, or ``BOTTOM_TO_TOP``.
   * - ``visualizer`` / ``xtk_refresh_setvisualizer``
     - ``float``
     - Visualizer container extent in DIPs.
   * - ``threshold`` / ``xtk_refresh_setthreshold``
     - ``float``
     - Pull distance ratio required before releasing triggers ``onrefresh``.

.. list-table::
   :header-rows: 1
   :widths: 34 22 44

   * - Event Hook
     - Payload
     - Description
   * - ``xtk_refresh_onrefresh``
     - ``I32`` (``u.i32``)
     - Fires when the user pulls past the threshold and releases.
