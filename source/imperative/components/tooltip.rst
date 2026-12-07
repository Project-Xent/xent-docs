=======
Tooltip
=======

Every control supports hover and keyboard-focus tooltips directly through its ``.tip`` field without registering an extra module; ``xtk_tooltip_create`` (``flux_controls_use(&flux_ctrl_tooltip)``) is also available for explicit tooltip overlay nodes.

Basic Usage
-----------

Set ``.tip`` and the control group's ``*_TIP_MASK`` bit on any control:

.. code-block:: c

   XtkLocalId save = xtk_button_create(txn, parent, &(XtkButtonProps){
       .set = XTK_BUTTON_TEXT_MASK | XTK_BUTTON_TIP_MASK,
       .text = "Save",
       .tip = "Save current document (Ctrl+S)",
   });

Common Patterns
---------------

Pairing ``.tip`` and ``.aname`` on icon-only buttons
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Icon-only controls have no visible caption text, so always set both ``.tip`` (for sighted pointer/keyboard users) and ``.aname`` (for UI Automation screen readers):

.. code-block:: c

   xtk_button_create(txn, parent, &(XtkButtonProps){
       .set = XTK_BUTTON_ICON_MASK | XTK_BUTTON_STYLE_MASK |
              XTK_BUTTON_TIP_MASK | XTK_BUTTON_ANAME_MASK,
       .icon = "Copy",
       .style = XTK_BUTTON_SUBTLE,
       .tip = "Copy to clipboard (Ctrl+C)",
       .aname = "Copy to clipboard",
   });

Updating tooltip text at runtime
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Every control exposes a typed ``xtk_<token>_settip`` setter (or ``xtk_ctrl_setstring`` with ``XTK_PROP_TOOLTIP``). Pass ``NULL`` or ``""`` to remove an existing tooltip:

.. code-block:: c

   xtk_button_settip(scene, save_ctrl, "All changes saved", 0, (XtkChangeStamp){0});

Standalone tooltip overlay
~~~~~~~~~~~~~~~~~~~~~~~~~~

When building custom composite surfaces that manage their own tooltip node, register ``flux_controls_use(&flux_ctrl_tooltip)`` and create ``xtk_tooltip_create`` with ``XtkOverlayProps``:

.. code-block:: c

   XtkLocalId tip_node = xtk_tooltip_create(txn, xtk_ref_local(target), &(XtkOverlayProps){
       .set = XTK_OVERLAY_TEXT_MASK | XTK_OVERLAY_OPEN_MASK,
       .text = "Custom overlay hint",
       .open = false,
   });

Props & Events
--------------

``.tip`` (``XTK_PROP_TOOLTIP``) is present on every ``Xtk*Props`` struct. Standalone ``xtk_tooltip_create`` accepts ``XtkOverlayProps`` (``XTK_OVERLAY_*_MASK``) and exposes no custom events. For shared properties, see :doc:`/imperative/transactions_and_events`.

.. list-table::
   :header-rows: 1
   :widths: 34 20 46

   * - Field / Setter
     - Type
     - Description
   * - ``tip`` / ``xtk_<token>_settip``
     - ``char const *``
     - Tooltip text shown automatically on pointer hover or keyboard focus.
   * - ``text`` / ``xtk_tooltip_settext``
     - ``char const *``
     - Text content on a standalone ``xtk_tooltip_create`` node.
   * - ``open`` / ``xtk_tooltip_setopen``
     - ``bool``
     - Opens or hides a standalone ``xtk_tooltip_create`` node.
   * - ``enabled`` / ``xtk_tooltip_setenabled``
     - ``bool``
     - Enables or disables a standalone ``xtk_tooltip_create`` node.
