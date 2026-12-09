ToolTip
=======

``xtk_tooltip`` attaches a hover and keyboard-focus tooltip string to any ``XtkEl *`` — no extra module registration is required (register ``flux_controls_use(&flux_ctrl_tooltip)`` if exposing standalone tooltip UI Automation classes).

Basic Usage
-----------

.. code-block:: c

   XtkEl *btn = xtk_tooltip(
       ui,
       xtk_button(ui, "Export", (XtkButtonDesc){.click = xtk_msg(MSG_EXPORT)}),
       "Export current document as PDF (Ctrl+E)"
   );

Common Patterns
---------------

Icon-Only Buttons with Tooltip and Accessible Name
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Icon-only controls have no visible text label. Wrap them with both ``xtk_automation`` (so screen readers announce a concise control name) and ``xtk_tooltip`` (so sighted pointer/keyboard users see a hover hint):

.. code-block:: c

   XtkEl *save_icon = xtk_tooltip(
       ui,
       xtk_automation(
           ui,
           xtk_button(ui, NULL, (XtkButtonDesc){.icon = "Save", .click = xtk_msg(MSG_SAVE)}),
           &(XtkAutomation){.name = "Save"}
       ),
       "Save (Ctrl+S)"
   );

Conditional or Dynamic Tooltips
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Pass a dynamic string formatted with ``xtk_fmt``, or pass ``NULL`` when no tooltip should appear:

.. code-block:: c

   XtkEl *sync_btn = xtk_tooltip(
       ui,
       xtk_button(ui, "Sync", (XtkButtonDesc){.disabled = !m->online, .click = xtk_msg(MSG_SYNC)}),
       m->online ? xtk_fmt(ui, "Last synced %d min ago", m->mins_ago) : "Reconnect to sync changes"
   );

Function Parameters
-------------------

``XtkEl *xtk_tooltip(XtkUi *ui, XtkEl *el, char const *text)``

.. list-table::
   :header-rows: 1
   :widths: 20 22 58

   * - Parameter
     - Type
     - Description
   * - ``ui``
     - ``XtkUi *``
     - Active frame UI builder (copies ``text`` into the per-frame arena).
   * - ``el``
     - ``XtkEl *``
     - Target element to decorate; returned unchanged so wrappers compose inline.
   * - ``text``
     - ``char const *``
     - UTF-8 tooltip text shown on pointer hover, or ``NULL`` / ``""`` to clear it.

See :doc:`teaching_tip` when your callout needs interactive buttons or persistent dismissal.
