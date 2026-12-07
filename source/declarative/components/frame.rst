Frame
=====

``xtk_frame`` hosts a single active page element and runs directional WinUI page transitions whenever ``page_key`` changes — register ``flux_controls_use(&flux_ctrl_frame)``.

Basic Usage
-----------

.. code-block:: c

   XtkEl *page = xtk_keyed(
       ui,
       xtk_fmt(ui, "page-%d", m->page),
       build_current_page(ui, m)
   );

   XtkEl *frame = xtk_grow(
       xtk_frame(
           ui,
           (XtkFrameDesc){
               .transition = XTK_NAV_TRANSITION_ENTRANCE,
               .is_back    = m->navigating_back,
               .page_key   = m->page + 1,
           },
           xtk_grow(page, 1.0f)
       ),
       1.0f
   );

Always attach a distinct key (``xtk_keyed`` or ``xtk_keyed_u64``) to each page root so the outgoing page can animate out while the incoming page mounts and animates in.

Common Patterns
---------------

Recommended Transitions with ``NavigationView``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Call ``xtk_nav_recommended_transition(prev_index, next_index, pane_mode)`` to pick ``XTK_NAV_TRANSITION_ENTRANCE`` in left-pane modes and directional ``SLIDE_RIGHT`` / ``SLIDE_LEFT`` transitions in ``XTK_NAV_PANE_TOP`` mode:

.. code-block:: c

   XtkNavTransitionKind tr = xtk_nav_recommended_transition(m->prev_page, m->page, m->pane_mode);

   XtkEl *content = xtk_grow(
       xtk_frame(
           ui,
           (XtkFrameDesc){
               .transition = tr,
               .page_key   = m->page + 1,
           },
           xtk_keyed_u64(page_el, (uint64_t)(m->page + 1))
       ),
       1.0f
   );

Drill-In and Back Navigation
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Use ``XTK_NAV_TRANSITION_DRILL_IN`` when navigating from a master list into an item detail screen, and set ``.is_back = true`` when popping back to play the matching reverse zoom-out animation:

.. code-block:: c

   XtkEl *detail_frame = xtk_frame(
       ui,
       (XtkFrameDesc){
           .transition = XTK_NAV_TRANSITION_DRILL_IN,
           .is_back    = m->popped_detail,
           .page_key   = m->detail_id + 1,
       },
       xtk_keyed_u64(screen_el, (uint64_t)(m->detail_id + 1))
   );

Descriptor Fields
-----------------

.. list-table::
   :header-rows: 1
   :widths: 20 26 54

   * - Field
     - Type
     - Description
   * - ``transition``
     - ``XtkNavTransitionKind``
     - ``XTK_NAV_TRANSITION_ENTRANCE`` (default), ``XTK_NAV_TRANSITION_SLIDE_RIGHT``, ``XTK_NAV_TRANSITION_SLIDE_LEFT``, ``XTK_NAV_TRANSITION_SLIDE_BOTTOM``, ``XTK_NAV_TRANSITION_DRILL_IN``, or ``XTK_NAV_TRANSITION_SUPPRESS``.
   * - ``is_back``
     - ``bool``
     - Reverses slide direction or plays drill-out when ``true``.
   * - ``page_key``
     - ``int32_t``
     - Opaque page identifier; changing ``page_key`` triggers the transition to the new child.

See :doc:`/declarative/layout_and_motion` and :doc:`/guides/motion_and_transitions` for pairing ``xtk_frame`` with ``xtk_connected`` shared-element animations.
