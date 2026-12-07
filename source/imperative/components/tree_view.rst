========
TreeView
========

``xtk_tree_create`` renders a collapsible hierarchy of folders and leaf items with virtualized rows and full keyboard tree navigation. Register ``flux_controls_use(&flux_ctrl_tree)`` (which automatically registers ``list`` and ``treeitem``).

Basic Usage
-----------

Describe the hierarchy with ``XtkTreeNodeDesc`` structs and attach it inside a transaction using ``xtk_txn_settree``:

.. code-block:: c

   static XtkTreeNodeDesc const kSrcFiles[] = {
       {.text = "main.c", .icon = "Document"},
       {.text = "view.c", .icon = "Document"},
   };
   static XtkTreeNodeDesc const kRoots[] = {
       {
           .text = "src",
           .icon = "Folder",
           .expanded = true,
           .children = kSrcFiles,
           .child_count = 2,
       },
       {.text = "README.md", .icon = "Document"},
   };

   XtkLocalId tree = xtk_tree_create(txn, parent, &(XtkTreeProps){
       .set = XTK_TREE_ITEMH_MASK | XTK_TREE_SEL_MASK | XTK_TREE_H_MASK,
       .itemh = 32.0f,
       .sel = 0,
       .h = 240.0f,
   });
   xtk_txn_settree(txn, xtk_ref_local(tree), &(XtkTreeDesc){
       .roots = kRoots,
       .nroot = 2,
   });
   xtk_tree_onselect(txn, xtk_ref_local(tree), on_tree_select, ctx);
   xtk_tree_onexpand(txn, xtk_ref_local(tree), on_tree_expand, ctx);

Common Patterns
---------------

Handling expand/collapse and selection events
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Both ``xtk_tree_onexpand`` and ``xtk_tree_onselect`` deliver an ``INDEX_BOOL`` payload where ``u.index_bool.index`` is the zero-based flat index among currently visible rows:

.. code-block:: c

   static uint32_t on_tree_expand(void *user, XtkEvent const *e) {
       (void)user;
       int32_t visible_row = e->payload.u.index_bool.index;
       bool expanded = e->payload.u.index_bool.value;
       (void)visible_row;
       (void)expanded;
       return XTK_EVENT_HANDLED;
   }

Multi-selection checkboxes
~~~~~~~~~~~~~~~~~~~~~~~~~~

Enable ``XTK_TREE_SELECT_MULTIPLE`` via ``XTK_PROP_SELECTION_MODE`` to display three-state selection checkboxes on every node:

.. code-block:: c

   xtk_txn_set(txn, xtk_ref_local(tree), XTK_PROP_SELECTION_MODE,
       (XtkValue){.kind = XTK_VALUE_ENUM, .u.u32 = XTK_TREE_SELECT_MULTIPLE},
       (XtkChangeStamp){0});

Props & Events
--------------

``xtk_tree_create`` accepts ``XtkTreeProps`` (``XTK_TREE_*_MASK``). Update the node hierarchy inside a transaction with ``xtk_txn_settree`` (``XtkTreeDesc`` / ``XtkTreeNodeDesc``); ``xtk_treeitem_create`` (``XtkItemProps``) is also available for low-level item construction. For shared layout and accessibility fields, see :doc:`/imperative/transactions_and_events`.

.. list-table::
   :header-rows: 1
   :widths: 32 20 48

   * - Field / Setter
     - Type
     - Description
   * - ``sel`` / ``xtk_tree_setsel``
     - ``int32_t``
     - Zero-based flat index of the selected visible row (``-1`` for none).
   * - ``itemh`` / ``xtk_tree_setitemh``
     - ``float``
     - Row height in DIPs.
   * - ``nitem`` / ``xtk_tree_setnitem``
     - ``int32_t``
     - Visible row count when managing tree items manually.
   * - ``XTK_PROP_SELECTION_MODE``
     - ``XtkTreeSelMode``
     - ``XTK_TREE_SELECT_SINGLE`` (default), ``NONE``, or ``MULTIPLE``.
   * - ``enabled`` / ``xtk_tree_setenabled``
     - ``bool``
     - Enables or disables selection and chevron toggling.

.. list-table::
   :header-rows: 1
   :widths: 32 26 42

   * - Event Hook
     - Payload
     - Description
   * - ``xtk_tree_onselect``
     - ``INDEX_BOOL`` (``u.index_bool``)
     - ``index`` is the visible row index and ``value`` is its new selected state.
   * - ``xtk_tree_onexpand``
     - ``INDEX_BOOL`` (``u.index_bool``)
     - ``index`` is the visible row index and ``value`` is ``true`` when expanded.
   * - ``xtk_tree_oninvoke``
     - ``I32`` (``u.i32``)
     - Fires when a tree row is invoked.
