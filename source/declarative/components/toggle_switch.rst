ToggleSwitch
============

``xtk_switch`` renders a sliding binary switch for settings that take effect immediately — register ``flux_controls_use(&flux_ctrl_switch)``.

Basic Usage
-----------

.. code-block:: c

   XtkEl *wifi_row = xtk_row(
       ui,
       (XtkStackDesc){.gap = 12, .align = XENT_FLEX_ALIGN_CENTER},
       xtk_kids(
           xtk_switch(
               ui,
               (XtkToggleDesc){
                   .checked = m->wifi_enabled,
                   .change  = xtk_msg(MSG_WIFI),
               }
           ),
           xtk_text(ui, m->wifi_enabled ? "On" : "Off", (XtkTextDesc){0})
       )
   );

Common Patterns
---------------

Settings Card Row with Accessible Label
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

``xtk_switch`` draws the pill track and thumb without built-in text so you can place its label on either side. Attach an accessible name via ``xtk_automation`` so screen readers announce the setting title:

.. code-block:: c

   XtkEl *setting = xtk_card(
       ui,
       (XtkStackDesc){.padding = {16, 12, 16, 12}, .align = XENT_FLEX_ALIGN_STRETCH},
       xtk_kids(
           xtk_row(
               ui,
               (XtkStackDesc){.gap = 12, .align = XENT_FLEX_ALIGN_CENTER, .fill = true},
               xtk_kids(
                   xtk_text(ui, "Hardware acceleration", (XtkTextDesc){0}),
                   xtk_spacer(ui),
                   xtk_automation(
                       ui,
                       xtk_switch(ui, (XtkToggleDesc){
                           .checked  = m->hw_accel,
                           .disabled = m->safe_mode,
                           .change   = xtk_msg(MSG_HW_ACCEL),
                       }),
                       &(XtkAutomation){.name = "Hardware acceleration"}
                   )
               )
           )
       )
   );

Descriptor Fields
-----------------

``xtk_switch(ui, desc)`` takes ``XtkToggleDesc``:

.. list-table::
   :header-rows: 1
   :widths: 20 20 60

   * - Field
     - Type
     - Description
   * - ``checked``
     - ``bool``
     - ``true`` for the On position, ``false`` for Off.
   * - ``disabled``
     - ``bool``
     - Disables clicking, dragging, and Space key toggling when ``true``.
   * - ``change``
     - ``XtkMsg``
     - Posted when the user flips the switch; ``msg.b`` holds the new ``bool`` state.

(``indeterminate``, ``three_state``, and ``change_state`` on ``XtkToggleDesc`` apply only to :doc:`checkbox`.) See :doc:`/declarative/basics` for shared wrappers.
