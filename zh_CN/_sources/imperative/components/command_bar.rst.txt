===========
Command Bar
===========

``xtk_commandbar_create`` hosts primary toolbar commands and an ``...`` overflow menu built from ``xtk_appbarbutton_create``, ``xtk_appbartoggle_create``, and ``xtk_appbarsep_create``. Register ``&flux_ctrl_commandbar`` along with ``&flux_ctrl_appbarbutton``, ``&flux_ctrl_appbartoggle``, and ``&flux_ctrl_appbarsep``.

Basic Usage
-----------

.. code-block:: c

   XtkLocalId bar = xtk_commandbar_create(txn, parent, &(XtkCommandBarProps){
       .set = XTK_COMMANDBAR_LABELS_MASK,
       .labels = XTK_LABEL_RIGHT,
   });

   XtkLocalId add_btn = xtk_appbarbutton_create(txn, xtk_ref_local(bar), &(XtkAppBarButtonProps){
       .set = XTK_APPBARBUTTON_TEXT_MASK | XTK_APPBARBUTTON_ICON_MASK |
              XTK_APPBARBUTTON_ACCEL_MASK,
       .text = "New",
       .icon = "Add",
       .accel = "Ctrl+N",
   });
   xtk_appbarbutton_oninvoke(txn, xtk_ref_local(add_btn), on_new, ctx);

   xtk_appbarsep_create(txn, xtk_ref_local(bar), NULL);

   XtkLocalId shuffle = xtk_appbartoggle_create(txn, xtk_ref_local(bar), &(XtkAppBarToggleProps){
       .set = XTK_APPBARTOGGLE_TEXT_MASK | XTK_APPBARTOGGLE_ICON_MASK |
              XTK_APPBARTOGGLE_CHECKED_MASK,
       .text = "Shuffle",
       .icon = "Shuffle",
       .checked = false,
   });
   xtk_appbartoggle_onchange(txn, xtk_ref_local(shuffle), on_shuffle_changed, ctx);

Common Patterns
---------------

Secondary overflow commands
~~~~~~~~~~~~~~~~~~~~~~~~~~~

Set ``secondary = true`` on any ``appbarbutton``, ``appbartoggle``, or ``appbarsep`` to place it permanently inside the ``...`` overflow flyout:

.. code-block:: c

   XtkLocalId props_cmd = xtk_appbarbutton_create(txn, xtk_ref_local(bar), &(XtkAppBarButtonProps){
       .set = XTK_APPBARBUTTON_TEXT_MASK | XTK_APPBARBUTTON_ICON_MASK |
              XTK_APPBARBUTTON_SECONDARY_MASK | XTK_APPBARBUTTON_ACCEL_MASK,
       .text = "Properties",
       .icon = "Setting",
       .accel = "Alt+Enter",
       .secondary = true,
   });
   xtk_appbarbutton_oninvoke(txn, xtk_ref_local(props_cmd), on_properties, ctx);

Dynamic width-based overflow
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Enable ``dynamic = true`` on the command bar and assign ``order`` values on primary commands so lower-priority items move into the overflow menu first as the bar narrows:

.. code-block:: c

   XtkLocalId bar = xtk_commandbar_create(txn, parent, &(XtkCommandBarProps){
       .set = XTK_COMMANDBAR_DYNAMIC_MASK | XTK_COMMANDBAR_LABELS_MASK,
       .dynamic = true,
       .labels = XTK_LABEL_RIGHT,
   });

   xtk_appbarbutton_create(txn, xtk_ref_local(bar), &(XtkAppBarButtonProps){
       .set = XTK_APPBARBUTTON_TEXT_MASK | XTK_APPBARBUTTON_ICON_MASK |
              XTK_APPBARBUTTON_ORDER_MASK,
       .text = "Share",
       .icon = "Share",
       .order = 1,
   });

Props & Events
--------------

``xtk_commandbar_create`` accepts ``XtkCommandBarProps`` (``XTK_COMMANDBAR_*_MASK``). Child items use ``XtkAppBarButtonProps`` (``XTK_APPBARBUTTON_*_MASK``), ``XtkAppBarToggleProps`` (``XTK_APPBARTOGGLE_*_MASK``), and ``XtkAppBarSeparatorProps`` (``XTK_APPBARSEP_*_MASK``). For shared layout and accessibility fields, see :doc:`/imperative/transactions_and_events`.

.. list-table::
   :header-rows: 1
   :widths: 28 24 48

   * - Field / Setter
     - Type
     - Description
   * - ``open`` / ``xtk_commandbar_setopen``
     - ``bool``
     - Expands or closes the command bar and its overflow menu.
   * - ``sticky`` / ``xtk_commandbar_setsticky``
     - ``bool``
     - Prevents light-dismiss when open.
   * - ``mode`` / ``xtk_commandbar_setmode``
     - ``XtkAppBarMode``
     - ``XTK_APPBAR_COMPACT`` (default), ``MINIMAL``, or ``HIDDEN`` when closed.
   * - ``labels`` / ``xtk_commandbar_setlabels``
     - ``XtkLabelPosition``
     - ``XTK_LABEL_BOTTOM``, ``XTK_LABEL_RIGHT``, or ``XTK_LABEL_COLLAPSED``.
   * - ``more`` / ``xtk_commandbar_setmore``
     - ``XtkOverflowButton``
     - ``XTK_OVERFLOW_BUTTON_AUTO``, ``VISIBLE``, or ``COLLAPSED``.
   * - ``dynamic`` / ``xtk_commandbar_setdynamic``
     - ``bool``
     - Automatically spills primary items into overflow when width is constrained.
   * - ``text``, ``icon``, ``accel``
     - ``char const *``
     - Label, glyph name, and shortcut hint on ``AppBarButton`` / ``AppBarToggleButton``.
   * - ``labelpos``
     - ``XtkElementLabel``
     - Per-item override: ``XTK_ELEMENT_LABEL_DEFAULT`` or ``XTK_ELEMENT_LABEL_COLLAPSED``.
   * - ``secondary``, ``order``
     - ``bool`` / ``int32_t``
     - Places an item in overflow permanently or sets its dynamic overflow priority.
   * - ``checked``
     - ``bool``
     - Toggle state on ``AppBarToggleButton``.

.. list-table::
   :header-rows: 1
   :widths: 34 22 44

   * - Event Hook
     - Payload
     - Description
   * - ``xtk_commandbar_onopen``
     - ``BOOL`` (``u.b``)
     - Fires when the command bar opens or closes.
   * - ``xtk_appbarbutton_oninvoke``
     - ``NONE``
     - Fires when an ``AppBarButton`` is clicked.
   * - ``xtk_appbartoggle_onchange``
     - ``BOOL`` (``u.b``)
     - Fires with the new ``checked`` state when an ``AppBarToggleButton`` toggles.
