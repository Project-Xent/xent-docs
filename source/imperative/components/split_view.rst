=========
SplitView
=========

``xtk_splitview_create`` divides an area into a collapsible side pane and a main content body, supporting inline, compact, and light-dismiss overlay modes. Register ``flux_controls_use(&flux_ctrl_splitview)`` (which automatically registers ``splitpane`` and ``splitbody``).

Basic Usage
-----------

Create ``xtk_splitbody_create`` **first** and ``xtk_splitpane_create`` **second** as direct children of the ``SplitView``:

.. code-block:: c

   XtkLocalId sv = xtk_splitview_create(txn, parent, &(XtkSplitViewProps){
       .set = XTK_SPLITVIEW_OPEN_MASK | XTK_SPLITVIEW_DISPLAY_MASK |
              XTK_SPLITVIEW_OPENLEN_MASK | XTK_SPLITVIEW_COMPACTLEN_MASK |
              XTK_SPLITVIEW_H_MASK,
       .open = true,
       .display = XTK_SPLITVIEW_COMPACT_INLINE,
       .openlen = 220.0f,
       .compactlen = 48.0f,
       .h = 320.0f,
   });
   xtk_splitview_onopen(txn, xtk_ref_local(sv), on_pane_open_changed, ctx);

   // 1. Main content area (first child)
   XtkLocalId body = xtk_splitbody_create(txn, xtk_ref_local(sv), &(XtkContainerProps){
       .set = XTK_CONTAINER_PL_MASK | XTK_CONTAINER_PT_MASK,
       .pl = 16.0f, .pt = 16.0f,
   });
   xtk_text_create(txn, xtk_ref_local(body), &(XtkTextProps){
       .set = XTK_TEXT_TEXT_MASK,
       .text = "Main workspace",
   });

   // 2. Collapsible pane (second child)
   XtkLocalId pane = xtk_splitpane_create(txn, xtk_ref_local(sv), &(XtkContainerProps){
       .set = XTK_CONTAINER_DIR_MASK | XTK_CONTAINER_GAP_MASK | XTK_CONTAINER_PT_MASK,
       .dir = XTK_STACK_COLUMN,
       .gap = 6.0f,
       .pt = 8.0f,
   });
   xtk_button_create(txn, xtk_ref_local(pane), &(XtkButtonProps){
       .set = XTK_BUTTON_TEXT_MASK | XTK_BUTTON_ICON_MASK | XTK_BUTTON_STYLE_MASK,
       .text = "Inbox",
       .icon = "Mail",
       .style = XTK_BUTTON_SUBTLE,
   });

Common Patterns
---------------

Right-hand inspector drawer
~~~~~~~~~~~~~~~~~~~~~~~~~~~

Set ``placement = XTK_SPLITVIEW_RIGHT`` and ``display = XTK_SPLITVIEW_OVERLAY`` for a temporary inspector that closes when the user clicks outside:

.. code-block:: c

   xtk_splitview_setplacement(scene, sv_ctrl, XTK_SPLITVIEW_RIGHT, (XtkChangeStamp){0});
   xtk_splitview_setdisplay(scene, sv_ctrl, XTK_SPLITVIEW_OVERLAY, (XtkChangeStamp){0});
   xtk_splitview_setopen(scene, sv_ctrl, true, (XtkChangeStamp){0});

Keep toggle state synced on light-dismiss
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

In ``XTK_SPLITVIEW_OVERLAY`` and ``XTK_SPLITVIEW_COMPACT_OVERLAY`` modes, clicking outside the pane dismisses it and fires ``xtk_splitview_onopen`` with ``e->payload.u.b == false``:

.. code-block:: c

   static uint32_t on_pane_open_changed(void *user, XtkEvent const *e) {
       AppState *st = user;
       st->pane_open = e->payload.u.b;
       return XTK_EVENT_HANDLED;
   }

Props & Events
--------------

``xtk_splitview_create`` accepts ``XtkSplitViewProps`` (``XTK_SPLITVIEW_*_MASK``). ``xtk_splitbody_create`` and ``xtk_splitpane_create`` accept ``XtkContainerProps`` (``XTK_CONTAINER_*_MASK``). For shared layout and accessibility fields, see :doc:`/imperative/transactions_and_events`.

.. list-table::
   :header-rows: 1
   :widths: 28 28 44

   * - Field / Setter
     - Type
     - Description
   * - ``open`` / ``xtk_splitview_setopen``
     - ``bool``
     - Whether the pane is expanded.
   * - ``display`` / ``xtk_splitview_setdisplay``
     - ``XtkSplitViewDisplayMode``
     - ``XTK_SPLITVIEW_INLINE``, ``COMPACT_INLINE``, ``OVERLAY``, or ``COMPACT_OVERLAY``.
   * - ``placement`` / ``xtk_splitview_setplacement``
     - ``XtkSplitViewPanePlacement``
     - ``XTK_SPLITVIEW_LEFT`` (default) or ``XTK_SPLITVIEW_RIGHT``.
   * - ``openlen`` / ``xtk_splitview_setopenlen``
     - ``float``
     - Width of the open pane in DIPs.
   * - ``compactlen`` / ``xtk_splitview_setcompactlen``
     - ``float``
     - Width of the collapsed strip in compact modes in DIPs.

.. list-table::
   :header-rows: 1
   :widths: 32 24 44

   * - Event Hook
     - Payload
     - Description
   * - ``xtk_splitview_onopen``
     - ``BOOL`` (``u.b``)
     - Fires when the pane opens or closes (such as light-dismiss in overlay modes).
