TabView
=======

``xtk_tabs`` renders a horizontal document tab strip above a content area, supporting tab selection, close buttons, an add-tab button, and drag-to-reorder — register ``flux_controls_use(&flux_ctrl_tabs)``.

Basic Usage
-----------

.. code-block:: c

   XtkTabDesc tabs[8];
   for (int i = 0; i < m->tab_count; i++) {
       tabs[i] = (XtkTabDesc){
           .icon  = "OpenFile",
           .label = xtk_fmt(ui, "Document %d", m->tab_ids[i]),
       };
   }

   XtkEl *workspace = xtk_sized(
       xtk_tabs(
           ui,
           (XtkTabViewDesc){
               .tabs   = tabs,
               .ntab   = m->tab_count,
               .sel    = m->active_tab,
               .select = xtk_msg(MSG_TAB_SELECT),
               .close  = xtk_msg(MSG_TAB_CLOSE),
               .add    = xtk_msg(MSG_TAB_ADD),
               .move   = xtk_msg(MSG_TAB_MOVE),
           },
           xtk_kids(render_active_document(ui, m))
       ),
       NAN,
       320.0f
   );

Common Patterns
---------------

Closable Tabs, Add Button, and Drag Reorder
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- Binding ``.add`` to a non-zero message tag automatically reveals the trailing ``+`` button.
- Binding ``.close`` enables per-tab close buttons and posts the closed tab's zero-based index in ``msg.i``.
- Binding ``.move`` lets users drag tabs along the strip and posts the source index in ``msg.i`` and the destination index in ``(int)msg.d``:

.. code-block:: c

   case MSG_TAB_SELECT:
       m->active_tab = msg.i;
       break;
   case MSG_TAB_ADD:
       if (m->tab_count < 8) {
           m->tab_ids[m->tab_count] = m->next_id++;
           m->active_tab            = m->tab_count++;
       }
       break;
   case MSG_TAB_CLOSE:
       remove_tab(m, msg.i);
       break;
   case MSG_TAB_MOVE:
       reorder_tab(m, msg.i, (int)msg.d);
       break;

When reordering or closing tabs in ``update()``, shift ``m->active_tab`` along with the moved/removed entry so the same document remains active.

Descriptor Fields
-----------------

.. list-table::
   :header-rows: 1
   :widths: 22 24 54

   * - Field
     - Type
     - Description
   * - ``tabs``
     - ``XtkTabDesc const *``
     - Array of ``ntab`` tab descriptors (``{.icon, .label}``).
   * - ``ntab``
     - ``int``
     - Number of open tabs.
   * - ``sel``
     - ``int``
     - Zero-based index of the selected tab.
   * - ``select``
     - ``XtkMsg``
     - Posted when the user activates a tab; ``msg.i`` is the zero-based tab index.
   * - ``close``
     - ``XtkMsg``
     - Posted when a tab's close button (or middle-click / ``Ctrl+F4``) fires; ``msg.i`` is the tab index.
   * - ``add``
     - ``XtkMsg``
     - Shows the ``+`` add button when bound (``tag != 0``) and posts when clicked.
   * - ``move``
     - ``XtkMsg``
     - Posted after drag-reordering a tab; ``msg.i`` = ``from`` index and ``(int)msg.d`` = ``to`` index.
   * - ``version``
     - ``XtkModelVer``
     - Optional ``{ptr, revision}`` token skipping tab-array copies when unchanged.

See :doc:`selector_bar` for lightweight filter strips that do not add, close, or reorder items.
