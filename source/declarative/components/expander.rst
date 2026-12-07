Expander
========

``xtk_expander`` renders a clickable header bar that expands or collapses a child container below it — register ``flux_controls_use(&flux_ctrl_expander)``.

Basic Usage
-----------

.. code-block:: c

   XtkEl *advanced = xtk_expander(
       ui,
       "Advanced network settings",
       (XtkExpanderDesc){
           .expanded = m->show_advanced,
           .toggle   = xtk_msg(MSG_TOGGLE_ADVANCED),
       },
       xtk_kids(
           xtk_text(ui, "Proxy and DNS overrides", (XtkTextDesc){0}),
           xtk_checkbox(ui, "Use system proxy", (XtkToggleDesc){
               .checked = m->use_proxy,
               .change  = xtk_msg(MSG_USE_PROXY),
           })
       )
   );

Common Patterns
---------------

Handling Toggle State in ``update``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When the user clicks the header or presses Space/Enter while focused, ``.toggle`` posts the new expanded boolean in ``msg.b``:

.. code-block:: c

   case MSG_TOGGLE_ADVANCED:
       m->show_advanced = msg.b;
       break;

Explicit Width and Content Height
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

By default, an ``Expander`` stretches to its parent container's width and sizes its body to fit its children. Set ``.w`` and ``.contenth`` when you want fixed dimensions:

.. code-block:: c

   XtkEl *fixed = xtk_expander(
       ui,
       "Diagnostics",
       (XtkExpanderDesc){
           .expanded = m->diag_open,
           .w        = 420.0f,
           .contenth = 160.0f,
           .toggle   = xtk_msg(MSG_DIAG_TOGGLE),
       },
       xtk_kids(log_view)
   );

Descriptor Fields
-----------------

The first string argument to ``xtk_expander(ui, header, desc, children)`` sets the header text.

.. list-table::
   :header-rows: 1
   :widths: 20 20 60

   * - Field
     - Type
     - Description
   * - ``expanded``
     - ``bool``
     - ``true`` when the content region is open.
   * - ``w``
     - ``float``
     - Explicit expander width in DIPs (``0.0f`` uses parent layout width).
   * - ``contenth``
     - ``float``
     - Explicit body height in DIPs (``0.0f`` measures children automatically).
   * - ``toggle``
     - ``XtkMsg``
     - Posted when the user toggles the header; ``msg.b`` is the new ``expanded`` state.

See :doc:`/declarative/basics` and :doc:`/declarative/layout_and_motion` for shared element wrappers.
