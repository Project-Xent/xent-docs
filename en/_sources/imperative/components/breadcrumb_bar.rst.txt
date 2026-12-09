=============
BreadcrumbBar
=============

``xtk_breadcrumb_create`` displays a horizontal trail of path segments that collapses leading segments into an ``...`` overflow menu when space is tight. Register ``flux_controls_use(&flux_ctrl_breadcrumb)`` (which automatically registers ``crumb``).

Basic Usage
-----------

Populate segments with ``xtk_txn_setitems`` during creation and subscribe to ``xtk_breadcrumb_onselect``:

.. code-block:: c

   static char const *const kPath[] = {"Workspace", "src", "controls", "nav"};

   static uint32_t on_crumb_clicked(void *user, XtkEvent const *e) {
       (void)user;
       int32_t depth = e->payload.u.i32; // 0..3
       (void)depth;
       return XTK_EVENT_HANDLED;
   }

   XtkLocalId bar = xtk_breadcrumb_create(txn, parent, NULL);
   xtk_txn_setitems(txn, xtk_ref_local(bar), kPath, 4);
   xtk_breadcrumb_onselect(txn, xtk_ref_local(bar), on_crumb_clicked, NULL);

Common Patterns
---------------

Truncating the trail when an ancestor is clicked
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Inside ``xtk_breadcrumb_onselect``, slice your path array down to ``idx + 1`` and call ``xtk_ctrl_setitems`` to update the bar immediately:

.. code-block:: c

   static uint32_t on_crumb_clicked(void *user, XtkEvent const *e) {
       PathCtx *ctx = user;
       int32_t idx = e->payload.u.i32;
       if (idx >= 0 && idx + 1 < ctx->depth) {
           ctx->depth = idx + 1;
           xtk_ctrl_setitems(&ctx->scene, ctx->bar_ctrl, ctx->segments, ctx->depth);
       }
       return XTK_EVENT_HANDLED;
   }

Pushing a deeper folder segment
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Append a new string pointer to your path array and call ``xtk_ctrl_setitems(&scene, bar_ctrl, segments, new_depth)``.

Props & Events
--------------

``xtk_breadcrumb_create`` accepts ``XtkSelectionProps`` (``XTK_SELECTION_*_MASK``). Trail labels are set with ``xtk_txn_setitems`` or ``xtk_ctrl_setitems`` (``xtk_crumb_create`` with ``XtkItemProps`` is also available). For shared layout and accessibility fields, see :doc:`/imperative/transactions_and_events`.

.. list-table::
   :header-rows: 1
   :widths: 32 20 48

   * - Field / Setter
     - Type
     - Description
   * - ``nitem`` / ``xtk_breadcrumb_setnitem``
     - ``int32_t``
     - Segment count when constructing ``crumb`` children manually.
   * - ``enabled`` / ``xtk_breadcrumb_setenabled``
     - ``bool``
     - Enables or disables clicking trail segments and the overflow button.

.. list-table::
   :header-rows: 1
   :widths: 34 22 44

   * - Event Hook
     - Payload
     - Description
   * - ``xtk_breadcrumb_onselect``
     - ``I32`` (``u.i32``)
     - Fires with the zero-based index of the clicked segment (including items chosen from ``...`` overflow).
   * - ``xtk_breadcrumb_oninvoke``
     - ``NONE``
     - Fires when a breadcrumb segment is invoked.
