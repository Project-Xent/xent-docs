TreeView
========

``xtk_tree`` flattens hierarchical ``XtkTreeNodeDesc`` nodes into a virtualized, keyboard-navigable tree with animated expand/collapse and single or cascading checkbox multi-selection — register ``flux_controls_use(&flux_ctrl_tree)``.

Basic Usage
-----------

.. code-block:: c

   XtkTreeNodeDesc const docs_children[] = {
       {.text = "Proposal.docx"},
       {.text = "Budget.xlsx"},
   };
   XtkTreeNodeDesc const roots[] = {
       {
           .text        = "Documents",
           .icon        = "Folder",
           .expanded    = m->docs_expanded,
           .children    = docs_children,
           .child_count = 2,
       },
       {.text = "Music", .icon = "MusicNote"},
   };

   XtkEl *tree = xtk_sized(
       xtk_tree(
           ui,
           (XtkTreeDesc){
               .roots  = roots,
               .nroot  = 2,
               .sel    = m->tree_sel, // 1-based flat row; 0 = unselected
               .select = xtk_msg(MSG_TREE_SELECT),
               .expand = xtk_msg(MSG_TREE_EXPAND),
               .invoke = xtk_msg(MSG_TREE_INVOKE),
           }
       ),
       NAN,
       280.0f
   );

Common Patterns
---------------

1-Based Selection vs. 0-Based Expand & Invoke Indices
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

In ``XTK_TREE_SELECT_SINGLE`` (default), ``XtkTreeDesc.sel`` and ``.select`` use **1-based** visible flat row indices so ``0`` cleanly means "nothing selected". By contrast, ``.expand`` and ``.invoke`` report **0-based** visible flat row indices:

.. code-block:: c

   case MSG_TREE_SELECT:
       m->tree_sel = msg.i; // 0 = none, 1 = first visible row
       break;
   case MSG_TREE_EXPAND:
       // msg.i = 0-based visible flat row, msg.b = new expanded state
       if (msg.i == 0) m->docs_expanded = msg.b;
       break;
   case MSG_TREE_INVOKE:
       m->last_invoked_row = msg.i; // 0-based visible flat row
       break;

Multi-Select Tree with Cascading Checkboxes
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Set ``.sel_mode = XTK_TREE_SELECT_MULTIPLE`` to show a checkbox on every tree row and seed initial check states via ``XtkTreeNodeDesc.checked``. Clicking a parent node cascades down to its descendants and updates ancestor partial/checked states automatically, posting ``.select`` with the **1-based** flat row in ``msg.i`` and the toggled boolean in ``msg.b``:

.. code-block:: c

   XtkEl *check_tree = xtk_sized(
       xtk_tree(
           ui,
           (XtkTreeDesc){
               .roots    = m->roots,
               .nroot    = m->root_count,
               .sel_mode = XTK_TREE_SELECT_MULTIPLE,
               .select   = xtk_msg(MSG_TREE_CHECK),
               .expand   = xtk_msg(MSG_TREE_EXPAND),
               .version  = {.ptr = m->roots, .revision = m->tree_rev},
           }
       ),
       NAN,
       320.0f
   );

Descriptor Fields
-----------------

``XtkTreeDesc`` & ``XtkTreeNodeDesc``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 26 26 48

   * - Field
     - Type
     - Description
   * - ``XtkTreeDesc.roots``, ``nroot``
     - ``XtkTreeNodeDesc const *``, ``int32_t``
     - Top-level tree nodes and count.
   * - ``XtkTreeDesc.sel_mode``
     - ``XtkTreeSelMode``
     - ``XTK_TREE_SELECT_SINGLE`` (default), ``XTK_TREE_SELECT_NONE``, or ``XTK_TREE_SELECT_MULTIPLE``.
   * - ``XtkTreeDesc.sel``
     - ``int32_t``
     - **1-based** selected flat row in single-selection mode (``0`` = no selection).
   * - ``XtkTreeDesc.rowh``
     - ``float``
     - Row height in DIPs (defaults to ``32.0f`` when ``<= 0.0f``).
   * - ``XtkTreeDesc.select``
     - ``XtkMsg``
     - Posted on selection/checkbox change: ``msg.i`` = **1-based** flat row, ``msg.b`` = selected/checked.
   * - ``XtkTreeDesc.expand``
     - ``XtkMsg``
     - Posted when a chevron toggles: ``msg.i`` = **0-based** flat row, ``msg.b`` = ``expanded``.
   * - ``XtkTreeDesc.invoke``
     - ``XtkMsg``
     - Posted on double-click or ``Enter``: ``msg.i`` = **0-based** flat row.
   * - ``XtkTreeDesc.version``
     - ``XtkModelVer``
     - Optional ``{ptr, revision}`` token skipping deep node duplication when unchanged.
   * - ``XtkTreeNodeDesc`` fields
     - struct
     - ``text``, ``icon``, ``expanded``, ``disabled``, ``checked`` (multi-select), ``children``, ``child_count``.
