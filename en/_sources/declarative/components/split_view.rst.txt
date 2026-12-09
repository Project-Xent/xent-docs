SplitView
=========

``xtk_splitview`` pairs a collapsible side pane with a main content area in inline, compact, or light-dismiss overlay modes — register ``flux_controls_use(&flux_ctrl_splitview)``.

Basic Usage
-----------

.. code-block:: c

   XtkEl *shell = xtk_sized(
       xtk_splitview(
           ui,
           (XtkSplitViewDesc){
               .pane_open        = m->pane_open,
               .display_mode     = XTK_SPLITVIEW_INLINE,
               .open_pane_length = 256.0f,
               .change           = xtk_msg(MSG_PANE_OPEN),
           },
           pane_column,
           main_content
       ),
       NAN,
       480.0f
   );

Common Patterns
---------------

Compact Rail and Right-Side Overlay Drawer
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Use ``XTK_SPLITVIEW_COMPACT_INLINE`` or ``XTK_SPLITVIEW_COMPACT_OVERLAY`` to keep a narrow icon strip visible (``compact_pane_length``, typically ``48.0f``) when closed, or place an inspector drawer on the right edge with ``XTK_SPLITVIEW_RIGHT``:

.. code-block:: c

   XtkEl *inspector = xtk_splitview(
       ui,
       (XtkSplitViewDesc){
           .pane_open           = m->inspector_open,
           .display_mode        = XTK_SPLITVIEW_OVERLAY,
           .pane_placement      = XTK_SPLITVIEW_RIGHT,
           .open_pane_length    = 320.0f,
           .compact_pane_length = 48.0f,
           .change              = xtk_msg(MSG_INSPECTOR_OPEN),
       },
       inspector_pane,
       editor_canvas
   );

In ``XTK_SPLITVIEW_OVERLAY`` and ``XTK_SPLITVIEW_COMPACT_OVERLAY``, clicking outside the open pane light-dismisses it and posts ``.change`` with ``msg.b = false``. Update ``m->inspector_open = msg.b`` in ``update()`` to keep your model synchronized.

Descriptor Fields
-----------------

``xtk_splitview(ui, desc, pane, content)`` takes the pane element first and the main content element second.

.. list-table::
   :header-rows: 1
   :widths: 24 28 48

   * - Field
     - Type
     - Description
   * - ``pane_open``
     - ``bool``
     - Whether the side pane is expanded to ``open_pane_length``.
   * - ``display_mode``
     - ``XtkSplitViewDisplayMode``
     - ``XTK_SPLITVIEW_INLINE`` (default), ``XTK_SPLITVIEW_COMPACT_INLINE``, ``XTK_SPLITVIEW_OVERLAY``, or ``XTK_SPLITVIEW_COMPACT_OVERLAY``.
   * - ``pane_placement``
     - ``XtkSplitViewPanePlacement``
     - ``XTK_SPLITVIEW_LEFT`` (default) or ``XTK_SPLITVIEW_RIGHT``.
   * - ``open_pane_length``
     - ``float``
     - Width of the expanded pane in DIPs.
   * - ``compact_pane_length``
     - ``float``
     - Width of the closed rail in compact modes in DIPs.
   * - ``change``
     - ``XtkMsg``
     - Posted when the pane opens or light-dismisses; ``msg.b`` holds the new open state.

See :doc:`navigation_view` when you need a full application navigation shell with built-in menu items and top-mode overflow.
