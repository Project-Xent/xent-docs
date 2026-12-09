RadioButton & RadioButtons
==========================

Present mutually exclusive options as a single grouped control with ``xtk_radiogroup`` (register ``flux_controls_use(&flux_ctrl_radiogroup)``) or compose individual ``xtk_radio`` controls inside custom layouts (register ``flux_controls_use(&flux_ctrl_radio)``).

Basic Usage
-----------

.. code-block:: c

   static XtkRadioItem const kThemes[] = {
       {.label = "System default"},
       {.label = "Light"},
       {.label = "Dark"},
   };

   XtkEl *theme_group = xtk_radiogroup(
       ui,
       (XtkRadioButtonsDesc){
           .header = "App theme",
           .items  = kThemes,
           .nitem  = 3,
           .sel    = m->theme_index,
           .select = xtk_msg(MSG_THEME),
       }
   );

Common Patterns
---------------

Multi-Column RadioButtons Group
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Set ``.max_columns`` on ``XtkRadioButtonsDesc`` to lay options out across multiple columns while preserving arrow-key group navigation, and disable individual options via ``XtkRadioItem.disabled``:

.. code-block:: c

   static XtkRadioItem const kBackdrops[] = {
       {.label = "Mica"},
       {.label = "Mica Alt"},
       {.label = "Desktop Acrylic"},
       {.label = "None", .disabled = true},
   };

   XtkEl *group = xtk_radiogroup(
       ui,
       (XtkRadioButtonsDesc){
           .header      = "Window backdrop",
           .items       = kBackdrops,
           .nitem       = 4,
           .sel         = m->backdrop,
           .max_columns = 2,
           .select      = xtk_msg(MSG_BACKDROP),
       }
   );

Individual ``xtk_radio`` Controls
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Use ``xtk_radio`` when each option sits inside a custom row or card. Bind each button's ``.checked`` to ``m->choice == i`` and update the index when ``msg.b`` is ``true``:

.. code-block:: c

   XtkEl *radios = xtk_column(
       ui,
       (XtkStackDesc){.gap = 8},
       xtk_kids(
           xtk_radio(ui, "Standard", (XtkToggleDesc){.checked = m->tier == 0, .change = xtk_msg_i(MSG_TIER, 0)}),
           xtk_radio(ui, "Pro",      (XtkToggleDesc){.checked = m->tier == 1, .change = xtk_msg_i(MSG_TIER, 1)})
       )
   );

   // Inside update():
   case MSG_TIER:
       if (msg.b) m->tier = msg.i;
       break;

Descriptor Fields
-----------------

``XtkRadioButtonsDesc`` (``xtk_radiogroup``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 22 24 54

   * - Field
     - Type
     - Description
   * - ``header``
     - ``char const *``
     - Optional group header text above the radio items.
   * - ``items``
     - ``XtkRadioItem const *``
     - Array of ``nitem`` options (``{.label, .disabled}``).
   * - ``nitem``
     - ``int``
     - Number of items in ``items``.
   * - ``sel``
     - ``int``
     - Zero-based selected index (``-1`` for no selection).
   * - ``max_columns``
     - ``int``
     - Number of columns (defaults to ``1`` when ``<= 0``).
   * - ``disabled``
     - ``bool``
     - Disables the entire group when ``true``.
   * - ``select``
     - ``XtkMsg``
     - Posted when selection changes; ``msg.i`` is the zero-based selected index.

``xtk_radio(ui, label, XtkToggleDesc)`` uses ``checked``, ``disabled``, and ``change`` (``msg.b``); see :doc:`checkbox` for ``XtkToggleDesc``.
