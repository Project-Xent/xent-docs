===========
SelectorBar
===========

``xtk_selector_create`` renders a lightweight horizontal filter or view-switcher strip with an animated selection indicator pill. Register ``flux_controls_use(&flux_ctrl_selector)`` (which automatically registers ``selectoritem`` and ``scroll``).

Basic Usage
-----------

Populate items with ``xtk_txn_setselitems`` using an array of ``XtkSelectorItem`` descriptors:

.. code-block:: c

   static XtkSelectorItem const kFilters[] = {
       {.text = "All", .icon = "AllApps"},
       {.text = "Unread", .icon = "Mail"},
       {.text = "Flagged", .icon = "Flag"},
   };

   static uint32_t on_filter_changed(void *user, XtkEvent const *e) {
       (void)user;
       int32_t idx = e->payload.u.i32;
       (void)idx;
       return XTK_EVENT_HANDLED;
   }

   XtkLocalId bar = xtk_selector_create(txn, parent, &(XtkSelectionProps){
       .set = XTK_SELECTION_SEL_MASK,
       .sel = 0,
   });
   xtk_txn_setselitems(txn, xtk_ref_local(bar), kFilters, 3);
   xtk_selector_onselect(txn, xtk_ref_local(bar), on_filter_changed, NULL);

Common Patterns
---------------

Text-only or disabled filter items
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Omit ``.icon`` for compact text-only segments, and set ``.disabled = true`` on any ``XtkSelectorItem`` that is currently unavailable:

.. code-block:: c

   static XtkSelectorItem const kViews[] = {
       {.text = "Summary"},
       {.text = "Timeline"},
       {.text = "Comparison", .disabled = true},
   };
   xtk_txn_setselitems(txn, xtk_ref_local(bar), kViews, 3);

Changing active selection from code
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Call ``xtk_selector_setsel`` to animate the indicator bar to another item index:

.. code-block:: c

   xtk_selector_setsel(scene, bar_ctrl, 1, (XtkChangeStamp){0});

Props & Events
--------------

``xtk_selector_create`` accepts ``XtkSelectionProps`` (``XTK_SELECTION_*_MASK``). Items are configured via ``xtk_txn_setselitems`` (``XtkSelectorItem``: ``.text``, ``.icon``, ``.disabled``); ``xtk_selectoritem_create`` (``XtkItemProps``) is also available. For shared layout and accessibility fields, see :doc:`/imperative/transactions_and_events`.

.. list-table::
   :header-rows: 1
   :widths: 32 20 48

   * - Field / Setter
     - Type
     - Description
   * - ``sel`` / ``xtk_selector_setsel``
     - ``int32_t``
     - Zero-based selected item index (``-1`` for none).
   * - ``nitem`` / ``xtk_selector_setnitem``
     - ``int32_t``
     - Explicit item count when constructing ``selectoritem`` children manually.
   * - ``enabled`` / ``xtk_selector_setenabled``
     - ``bool``
     - Enables or disables item selection across the bar.

.. list-table::
   :header-rows: 1
   :widths: 34 22 44

   * - Event Hook
     - Payload
     - Description
   * - ``xtk_selector_onselect``
     - ``I32`` (``u.i32``)
     - Fires with the zero-based index of the newly selected item.
   * - ``xtk_selector_oninvoke``
     - ``NONE``
     - Fires when a selector item is activated.
