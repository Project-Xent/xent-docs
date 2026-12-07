CheckBox
========

``xtk_checkbox`` lets users toggle independent boolean options or cycle through a three-state indeterminate value — register ``flux_controls_use(&flux_ctrl_checkbox)``.

Basic Usage
-----------

.. code-block:: c

   XtkEl *cb = xtk_checkbox(
       ui,
       "Send crash reports",
       (XtkToggleDesc){
           .checked = m->telemetry_on,
           .change  = xtk_msg(MSG_TELEMETRY),
       }
   );

Common Patterns
---------------

Three-State (Indeterminate) CheckBox
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Set ``.three_state = true`` and bind ``.change_state`` to receive ``XtkCheckState`` values (``XTK_CHECK_UNCHECKED``, ``XTK_CHECK_CHECKED``, ``XTK_CHECK_INDETERMINATE``) in ``msg.i``:

.. code-block:: c

   // Inside update():
   case MSG_SELECT_ALL:
       m->all_state = (XtkCheckState)msg.i;
       break;

   // Inside view():
   XtkEl *select_all = xtk_checkbox(
       ui,
       "Select all permissions",
       (XtkToggleDesc){
           .checked       = m->all_state == XTK_CHECK_CHECKED,
           .indeterminate = m->all_state == XTK_CHECK_INDETERMINATE,
           .three_state   = true,
           .change_state  = xtk_msg(MSG_SELECT_ALL),
       }
   );

When ``three_state`` is ``false``, you can still display a computed indeterminate parent state by setting ``.indeterminate = (selected_count > 0 && selected_count < total_count)`` while handling clicks as a two-state ``.change`` (``msg.b``).

Descriptor Fields
-----------------

The ``label`` argument to ``xtk_checkbox(ui, label, desc)`` renders beside the check box indicator.

.. list-table::
   :header-rows: 1
   :widths: 22 20 58

   * - Field
     - Type
     - Description
   * - ``checked``
     - ``bool``
     - ``true`` when checked (ignored visually while ``indeterminate`` is ``true``).
   * - ``disabled``
     - ``bool``
     - Disables pointer and keyboard toggling when ``true``.
   * - ``indeterminate``
     - ``bool``
     - Displays the dash indeterminate glyph when ``true``.
   * - ``three_state``
     - ``bool``
     - Makes user clicks cycle Unchecked -> Checked -> Indeterminate instead of two states.
   * - ``change``
     - ``XtkMsg``
     - Posted on toggle; ``msg.b`` holds the new ``checked`` boolean.
   * - ``change_state``
     - ``XtkMsg``
     - Posted on toggle with ``XtkCheckState`` in ``msg.i`` (``0`` unchecked, ``1`` checked, ``2`` indeterminate).

See :doc:`toggle_switch` for immediate on/off settings and :doc:`/declarative/basics` for shared wrappers.
