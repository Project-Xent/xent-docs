PullToRefresh
=============

``xtk_refresh`` wraps a scrollable child (such as ``xtk_list`` or ``xtk_scroll``) in a pull-to-refresh container with an animated refresh visualizer — register ``flux_controls_use(&flux_ctrl_refresh)``.

Basic Usage
-----------

.. code-block:: c

   XtkEl *feed = xtk_sized(
       xtk_refresh(
           ui,
           (XtkRefreshDesc){
               .is_refreshing = m->refresh_busy,
               .on_refresh    = xtk_msg(MSG_REFRESH_START),
           },
           xtk_kids(
               xtk_grow(
                   xtk_list(ui, (XtkListDesc){
                       .nitem = m->row_count,
                       .itemh = 40.0f,
                       .item  = render_feed_row,
                       .env   = (void *)m,
                   }),
                   1.0f
               )
           )
       ),
       NAN,
       360.0f
   );

Common Patterns
---------------

Completing an Asynchronous Refresh
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When the user pulls past the threshold, ``.on_refresh`` posts to ``update()``. Set ``m->refresh_busy = true`` while fetching data, then clear ``m->refresh_busy = false`` (for example via ``flux_app_post`` when background work finishes) to retract the spinner:

.. code-block:: c

   case MSG_REFRESH_START:
       m->refresh_busy = true;
       start_async_fetch(m);
       break;
   case MSG_REFRESH_DONE:
       m->refresh_busy = false;
       break;

Custom Pull Edge and Threshold
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Change ``.direction`` to trigger refresh from any edge and tune ``.visualizer_size`` / ``.threshold_ratio``:

.. code-block:: c

   XtkEl *bottom_pull = xtk_refresh(
       ui,
       (XtkRefreshDesc){
           .direction       = XTK_PULL_BOTTOM_TO_TOP,
           .visualizer_size = 80.0f,
           .threshold_ratio = 0.75f,
           .is_refreshing   = m->loading_more,
           .on_refresh      = xtk_msg(MSG_LOAD_MORE),
       },
       xtk_kids(xtk_grow(content_scroll, 1.0f))
   );

Descriptor Fields
-----------------

.. list-table::
   :header-rows: 1
   :widths: 24 24 52

   * - Field
     - Type
     - Description
   * - ``direction``
     - ``XtkPullDirection``
     - ``XTK_PULL_TOP_TO_BOTTOM`` (default), ``XTK_PULL_LEFT_TO_RIGHT``, ``XTK_PULL_RIGHT_TO_LEFT``, or ``XTK_PULL_BOTTOM_TO_TOP``.
   * - ``visualizer_size``
     - ``float``
     - Pull distance extent in DIPs (defaults to ``100.0f`` when ``<= 0.0f``).
   * - ``threshold_ratio``
     - ``float``
     - Fraction of ``visualizer_size`` required to trigger refresh (defaults to ``0.8f`` when ``<= 0.0f``).
   * - ``is_refreshing``
     - ``bool``
     - Keeps the refresh spinner active while ``true``.
   * - ``on_refresh``
     - ``XtkMsg``
     - Posted when a pull gesture crosses the threshold and releases.

See :doc:`list_view` and :doc:`scroll` for scrollable children to place inside ``xtk_refresh``.
