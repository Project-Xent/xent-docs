Stack & Card
============

Arrange children horizontally or vertically with ``xtk_row``, ``xtk_column``, ``xtk_card``, ``xtk_divider``, and ``xtk_spacer`` — register ``flux_controls_use(&flux_ctrl_container)`` for rows, columns, and spacers, ``flux_controls_use(&flux_ctrl_card)`` for cards, and ``flux_controls_use(&flux_ctrl_divider)`` for dividers.

Basic Usage
-----------

.. code-block:: c

   XtkEl *panel = xtk_card(
       ui,
       (XtkStackDesc){.gap = 12, .align = XENT_FLEX_ALIGN_STRETCH},
       xtk_kids(
           xtk_text(ui, "Account", (XtkTextDesc){.size = 16, .weight = XTK_FONT_SEMI_BOLD}),
           xtk_divider(ui),
           xtk_row(
               ui,
               (XtkStackDesc){.gap = 8, .align = XENT_FLEX_ALIGN_CENTER, .fill = true},
               xtk_kids(
                   xtk_text(ui, "Signed in as Ada", (XtkTextDesc){0}),
                   xtk_spacer(ui),
                   xtk_button(ui, "Sign out", (XtkButtonDesc){.click = xtk_msg(MSG_SIGNOUT)})
               )
           )
       )
   );

Common Patterns
---------------

Wrapping Tag or Button Rows
~~~~~~~~~~~~~~~~~~~~~~~~~~~

Set ``.wrap = XENT_FLEX_WRAP`` on ``xtk_row`` so items flow onto new lines when the window narrows:

.. code-block:: c

   XtkEl *tags = xtk_row(
       ui,
       (XtkStackDesc){.gap = 8, .align = XENT_FLEX_ALIGN_CENTER, .wrap = XENT_FLEX_WRAP},
       xtk_kids(
           xtk_button(ui, "C23", (XtkButtonDesc){0}),
           xtk_button(ui, "Direct2D", (XtkButtonDesc){0}),
           xtk_button(ui, "UI Automation", (XtkButtonDesc){0})
       )
   );

Right-to-Left Subtree
~~~~~~~~~~~~~~~~~~~~~

Set ``.flow = XENT_DIRECTION_RTL`` on any container to mirror horizontal rows, padding, margins, and RTL-aware controls inside that subtree:

.. code-block:: c

   XtkEl *root = xtk_column(
       ui,
       (XtkStackDesc){
           .align = XENT_FLEX_ALIGN_STRETCH,
           .flow  = m->rtl ? XENT_DIRECTION_RTL : XENT_DIRECTION_LTR,
       },
       xtk_kids(body)
   );

Descriptor Fields
-----------------

``xtk_column``, ``xtk_row``, and ``xtk_card`` all take ``XtkStackDesc``. ``xtk_card`` defaults ``padding`` to ``{16, 16, 16, 16}`` and ``gap`` to ``8.0f`` when both are left zero.

.. list-table::
   :header-rows: 1
   :widths: 20 22 58

   * - Field
     - Type
     - Description
   * - ``gap``
     - ``float``
     - Space in DIPs between adjacent children.
   * - ``padding``
     - ``XentInsets``
     - ``{left, top, right, bottom}`` inner padding in DIPs.
   * - ``align``
     - ``XentFlexAlign``
     - Cross-axis alignment (``XENT_FLEX_ALIGN_START`` default, ``CENTER``, ``END``, ``STRETCH``, ``BASELINE``).
   * - ``justify``
     - ``XentFlexJustify``
     - Main-axis distribution (``XENT_FLEX_JUSTIFY_START`` default, ``END``, ``CENTER``, ``SPACE_BETWEEN``, ``SPACE_AROUND``, ``SPACE_EVENLY``).
   * - ``fill``
     - ``bool``
     - Expands along the main axis instead of shrink-wrapping children.
   * - ``wrap``
     - ``XentFlexWrap``
     - ``XENT_FLEX_NO_WRAP`` (default) or ``XENT_FLEX_WRAP``.
   * - ``flow``
     - ``XentDirection``
     - ``XENT_DIRECTION_INHERIT`` (default), ``XENT_DIRECTION_LTR``, or ``XENT_DIRECTION_RTL``.

See :doc:`/declarative/layout_and_motion` for child sizing wrappers (``xtk_sized``, ``xtk_grow``, ``xtk_align``, ``xtk_margin``) and :doc:`/declarative/basics` for keys and accessibility wrappers.
