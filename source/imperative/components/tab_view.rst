=======
TabView
=======

``xtk_tabs_create`` renders a document tab strip with close buttons, an optional ``+`` add-tab button, overflow scroll arrows, and drag-to-reorder tabs. Register ``flux_controls_use(&flux_ctrl_tabs)`` (which automatically registers ``tabitem`` and ``scroll``).

Basic Usage
-----------

Supply tab headers with ``xtk_txn_settabs`` (an array of ``XtkTabDesc``), enable the ``+`` button with ``XTK_PROP_ADD_VISIBLE``, and parent the active tab's body content under ``xtk_ref_local(tabs)``:

.. code-block:: c

   static XtkTabDesc const kInitialTabs[] = {
       {.icon = "Document", .label = "main.c"},
       {.icon = "Document", .label = "app.h"},
   };

   XtkLocalId tabs = xtk_tabs_create(txn, parent, &(XtkSelectionProps){
       .set = XTK_SELECTION_SEL_MASK | XTK_SELECTION_GROW_MASK,
       .sel = 0,
       .grow = 1.0f,
   });
   xtk_txn_settabs(txn, xtk_ref_local(tabs), kInitialTabs, 2);
   xtk_txn_set(txn, xtk_ref_local(tabs), XTK_PROP_ADD_VISIBLE,
       (XtkValue){.kind = XTK_VALUE_BOOL, .u.b = true}, (XtkChangeStamp){0});

   xtk_tabs_onselect(txn, xtk_ref_local(tabs), on_tab_selected, ctx);
   xtk_tabs_onclose(txn, xtk_ref_local(tabs), on_tab_closed, ctx);
   xtk_tabs_oninvoke(txn, xtk_ref_local(tabs), on_tab_add_clicked, ctx);

   // Children created under `tabs` render in the tab content body
   xtk_text_create(txn, xtk_ref_local(tabs), &(XtkTextProps){
       .set = XTK_TEXT_TEXT_MASK,
       .text = "Active document body",
   });

Common Patterns
---------------

Handling drag-to-reorder with ``xtk_tabs_onmove``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When the user drags a tab to a new slot in the strip, ``xtk_tabs_onmove`` fires with ``e->payload.u.move.from`` and ``e->payload.u.move.to`` so you can reorder your open-document array to match:

.. code-block:: c

   static uint32_t on_tab_moved(void *user, XtkEvent const *e) {
       EditorState *ed = user;
       int32_t from = e->payload.u.move.from;
       int32_t to = e->payload.u.move.to;
       if (from == to || from < 0 || to < 0) return XTK_EVENT_CONTINUE;

       DocTab moved = ed->docs[from];
       if (from < to) {
           memmove(&ed->docs[from], &ed->docs[from + 1], (size_t)(to - from) * sizeof(DocTab));
       } else {
           memmove(&ed->docs[to + 1], &ed->docs[to], (size_t)(from - to) * sizeof(DocTab));
       }
       ed->docs[to] = moved;
       return XTK_EVENT_HANDLED;
   }

   xtk_tabs_onmove(txn, xtk_ref_local(tabs), on_tab_moved, editor);

Adding and closing tabs
~~~~~~~~~~~~~~~~~~~~~~~

When ``xtk_tabs_oninvoke`` (``+`` clicked) or ``xtk_tabs_onclose`` (tab close ``x`` clicked at ``e->payload.u.i32``) fires, update your ``XtkTabDesc`` array and commit a transaction calling ``xtk_txn_settabs`` and updating ``sel``. Low-level ``xtk_tabitem_create`` (``XtkItemProps``) and ``xtk_tab_create`` (``XtkLayoutProps``) constructors are also available in ``<xtk/xtk_controls.h>``.

Props & Events
--------------

``xtk_tabs_create`` accepts ``XtkSelectionProps`` (``XTK_SELECTION_*_MASK``). Tab headers are configured with ``xtk_txn_settabs`` (``XtkTabDesc``: ``.icon``, ``.label``). For shared layout and accessibility fields, see :doc:`/imperative/transactions_and_events`.

.. list-table::
   :header-rows: 1
   :widths: 30 22 48

   * - Field / Setter
     - Type
     - Description
   * - ``sel`` / ``xtk_tabs_setsel``
     - ``int32_t``
     - Zero-based index of the active tab.
   * - ``nitem`` / ``xtk_tabs_setnitem``
     - ``int32_t``
     - Explicit tab count when managed manually.
   * - ``XTK_PROP_ADD_VISIBLE``
     - ``bool``
     - Shows or hides the trailing ``+`` button on the tab strip.
   * - ``enabled`` / ``xtk_tabs_setenabled``
     - ``bool``
     - Enables or disables tab switching, closing, and dragging.

.. list-table::
   :header-rows: 1
   :widths: 32 24 44

   * - Event Hook
     - Payload
     - Description
   * - ``xtk_tabs_onselect``
     - ``I32`` (``u.i32``)
     - Fires with the zero-based index of the newly selected tab.
   * - ``xtk_tabs_onclose``
     - ``I32`` (``u.i32``)
     - Fires with the index of the tab whose close button was clicked.
   * - ``xtk_tabs_oninvoke``
     - ``NONE``
     - Fires when the trailing ``+`` add-tab button is clicked.
   * - ``xtk_tabs_onmove``
     - ``MOVE`` (``u.move``)
     - Fires with ``from`` and ``to`` indices after the user drags a tab to reorder it.
