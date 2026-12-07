Layout, Styling & Motion
========================

Declarative layouts in Xent combine flex containers (``xtk_column``, ``xtk_row``, ``xtk_card``) with composable element wrappers for sizing, visual styling, and DirectComposition animations.

Stack Containers
----------------

Register ``flux_controls_use(&flux_ctrl_container)`` for ``xtk_column``, ``xtk_row``, and ``xtk_spacer``; ``flux_controls_use(&flux_ctrl_card)`` for ``xtk_card``; and ``flux_controls_use(&flux_ctrl_divider)`` for ``xtk_divider``.

.. code-block:: c

   XtkEl *toolbar = xtk_card(
       ui,
       (XtkStackDesc){
           .gap     = 12,
           .padding = {16, 12, 16, 12},
           .align   = XENT_FLEX_ALIGN_STRETCH,
       },
       xtk_kids(
           xtk_row(
               ui,
               (XtkStackDesc){.gap = 8, .align = XENT_FLEX_ALIGN_CENTER, .fill = true},
               xtk_kids(
                   xtk_text(ui, "Project Files", (XtkTextDesc){.size = 16, .weight = XTK_FONT_SEMI_BOLD}),
                   xtk_spacer(ui),
                   xtk_button(ui, "Refresh", (XtkButtonDesc){.icon = "Refresh", .click = xtk_msg(MSG_REFRESH)})
               )
           ),
           xtk_divider(ui),
           xtk_text(ui, "3 items synced", (XtkTextDesc){.size = 12})
       )
   );

- ``xtk_column(ui, desc, children)`` arranges children top-to-bottom.
- ``xtk_row(ui, desc, children)`` arranges children along the reading direction (left-to-right in LTR, mirrored in RTL).
- ``xtk_card(ui, desc, children)`` renders a themed card surface with rounded corners and border stroke, defaulting to ``16`` px padding on all sides and ``8`` px ``gap`` when both are left zero.
- ``xtk_spacer(ui)`` inserts an empty flex child with ``grow = 1.0f`` that pushes following siblings to the far end of a row or column (`fill = true` on the parent row lets it span the available width).
- ``xtk_divider(ui)`` draws a ``1`` px horizontal separator line.

``XtkStackDesc`` Fields
~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 24 58

   * - Field
     - Type
     - Description
   * - ``gap``
     - ``float``
     - Space in DIPs between adjacent children.
   * - ``padding``
     - ``XentInsets``
     - ``{left, top, right, bottom}`` inner padding in DIPs. Mirrors horizontally under RTL.
   * - ``align``
     - ``XentFlexAlign``
     - Cross-axis child alignment: ``XENT_FLEX_ALIGN_START`` (default), ``XENT_FLEX_ALIGN_CENTER``, ``XENT_FLEX_ALIGN_END``, ``XENT_FLEX_ALIGN_STRETCH``, ``XENT_FLEX_ALIGN_BASELINE``.
   * - ``justify``
     - ``XentFlexJustify``
     - Main-axis distribution: ``XENT_FLEX_JUSTIFY_START`` (default), ``XENT_FLEX_JUSTIFY_END``, ``XENT_FLEX_JUSTIFY_CENTER``, ``XENT_FLEX_JUSTIFY_SPACE_BETWEEN``, ``XENT_FLEX_JUSTIFY_SPACE_AROUND``, ``XENT_FLEX_JUSTIFY_SPACE_EVENLY``.
   * - ``fill``
     - ``bool``
     - Expands the container along its main axis instead of shrink-wrapping its children.
   * - ``wrap``
     - ``XentFlexWrap``
     - ``XENT_FLEX_NO_WRAP`` (default) or ``XENT_FLEX_WRAP`` to wrap overflowing items onto additional lines.
   * - ``flow``
     - ``XentDirection``
     - Reading direction inherited by the subtree: ``XENT_DIRECTION_INHERIT`` (default), ``XENT_DIRECTION_LTR``, or ``XENT_DIRECTION_RTL``. Setting ``XENT_DIRECTION_RTL`` on your root container mirrors rows, margins, padding, and RTL-aware icons across the entire window, including popups.

Sizing and Alignment Modifiers
------------------------------

Wrap any ``XtkEl *`` to control its box dimensions or flex behavior inside its parent container:

.. code-block:: c

   #include <math.h>

   XtkEl *search = xtk_sized(xtk_textbox(ui, "Filter...", (XtkTextBoxDesc){0}), 280.0f, NAN);
   XtkEl *main_pane = xtk_grow(xtk_scroll(ui, (XtkScrollDesc){0}, xtk_kids(body)), 1.0f);
   XtkEl *badge = xtk_align(xtk_badge(ui, (XtkBadgeDesc){.mode = XTK_BADGE_NUMBER, .value = 3}), XENT_FLEX_ALIGN_END);
   XtkEl *indented = xtk_margin(xtk_text(ui, "Note", (XtkTextDesc){0}), (XentInsets){16, 4, 0, 4});

- ``xtk_sized(el, width, height)`` — sets explicit width and/or height in DIPs. Pass ``NAN`` for either axis to keep automatic content or stretch sizing on that axis.
- ``xtk_grow(el, grow)`` — sets the flex-grow factor (with ``0`` flex-basis when ``grow > 0``) so the element claims remaining space along its parent's main axis.
- ``xtk_align(el, align_self)`` — overrides the parent's ``align`` on the cross axis for this single child (for example ``XENT_FLEX_ALIGN_START`` inside a stretched column).
- ``xtk_margin(el, (XentInsets){left, top, right, bottom})`` — adds outer margin around the element.

Inherited Typography and Visual Overrides
-----------------------------------------

Typography Inheritance
~~~~~~~~~~~~~~~~~~~~~~

When ``XtkTextDesc.size`` is left at ``0`` and ``XtkTextDesc.weight`` is left at ``XTK_FONT_INHERIT`` (``0``), text elements inherit font size and font weight from their enclosing control or container (falling back to the ``14`` DIP regular body font). Likewise, ``XtkStackDesc.flow`` and ``xtk_lang(ui, el, "...")`` propagate reading direction and locale down the entire subtree without repeating them on every leaf control.

Per-Element Visual Style (``xtk_style``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

``xtk_style`` applies background/border brushes, corner rounding, opacity, and 2D transforms (around the element's visual geometry) to any ``XtkEl *``:

.. code-block:: c

   XtkStyle pill = {
       .mask          = XTK_STYLE_BACKGROUND | XTK_STYLE_BORDER_COLOR | XTK_STYLE_BORDER_WIDTH
                      | XTK_STYLE_CORNER_RADIUS | XTK_STYLE_OPACITY,
       .background    = xtk_color_rgba(0x00, 0x78, 0xd4, 0xe0),
       .border_color  = xtk_color_hex(0x60cdff),
       .border_width  = 1.0f,
       .corner_radius = 12.0f,
       .opacity       = 0.95f,
   };
   XtkEl *chip = xtk_style(
       ui,
       xtk_row(ui, (XtkStackDesc){.padding = {12, 6, 12, 6}}, xtk_kids(
           xtk_text(ui, "Active", (XtkTextDesc){.size = 12, .color = xtk_color_rgb(255, 255, 255)})
       )),
       &pill
   );

Construct ``XtkColor`` values with ``xtk_color_rgb(r, g, b)``, ``xtk_color_rgba(r, g, b, a)``, or ``xtk_color_hex(0xRRGGBB)``.

If ``style.mask`` is ``0``, ``xtk_style`` enables bits automatically for every non-zero field. Set ``style.mask`` explicitly whenever you need to apply an explicit zero value (such as ``opacity = 0.0f`` or returning ``translate_x`` to ``0.0f``):

.. list-table::
   :header-rows: 1
   :widths: 22 18 32 28

   * - Field
     - Type
     - Mask Bit
     - Default When Unset
   * - ``background``
     - ``XtkColor``
     - ``XTK_STYLE_BACKGROUND``
     - Transparent
   * - ``border_color``
     - ``XtkColor``
     - ``XTK_STYLE_BORDER_COLOR``
     - Transparent
   * - ``corner_radius``
     - ``float``
     - ``XTK_STYLE_CORNER_RADIUS``
     - ``0.0f``
   * - ``border_width``
     - ``float``
     - ``XTK_STYLE_BORDER_WIDTH``
     - ``0.0f``
   * - ``opacity``
     - ``float``
     - ``XTK_STYLE_OPACITY``
     - ``1.0f``
   * - ``translate_x``, ``translate_y``
     - ``float``
     - ``XTK_STYLE_TRANSLATE_X``, ``XTK_STYLE_TRANSLATE_Y``
     - ``0.0f`` (DIPs)
   * - ``scale_x``, ``scale_y``
     - ``float``
     - ``XTK_STYLE_SCALE_X``, ``XTK_STYLE_SCALE_Y``
     - ``1.0f``
   * - ``rotation``
     - ``float``
     - ``XTK_STYLE_ROTATION``
     - ``0.0f`` (degrees)

Motion and Connected Animations
-------------------------------

Implicit and Enter/Exit Transitions (``xtk_motion``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Wrap an element in ``xtk_motion`` to animate ``XtkStyle`` property changes smoothly or play WinUI theme transitions when keyed items enter, leave, or reorder:

.. code-block:: c

   XtkStyle st = {
       .mask        = XTK_STYLE_OPACITY | XTK_STYLE_TRANSLATE_X | XTK_STYLE_SCALE_X | XTK_STYLE_SCALE_Y,
       .opacity     = m->active ? 1.0f : 0.6f,
       .translate_x = m->active ? 48.0f : 0.0f,
       .scale_x     = m->active ? 1.05f : 1.0f,
       .scale_y     = m->active ? 1.05f : 1.0f,
   };
   XtkMotion mo = {
       .implicit_mask      = XTK_MOTION_OPACITY | XTK_MOTION_TRANSLATE | XTK_MOTION_SCALE,
       .transform_duration = 0.25,
       .enter_exit         = XTK_THEME_TRANSITION_ADD_DELETE,
   };
   XtkEl *animated_card = xtk_keyed_u64(
       xtk_motion(ui, xtk_style(ui, card, &st), &mo),
       item->id
   );

- ``implicit_mask`` combines ``XTK_MOTION_OPACITY``, ``XTK_MOTION_TRANSLATE_X``, ``XTK_MOTION_TRANSLATE_Y`` (or ``XTK_MOTION_TRANSLATE``), ``XTK_MOTION_SCALE_X``, ``XTK_MOTION_SCALE_Y`` (or ``XTK_MOTION_SCALE``), ``XTK_MOTION_ROTATION``, ``XTK_MOTION_BACKGROUND``, ``XTK_MOTION_BORDER_COLOR``, ``XTK_MOTION_CORNER_RADIUS``, or ``XTK_MOTION_ALL``. Rapid state changes retarget mid-flight without snapping.
- ``opacity_duration``, ``transform_duration``, and ``brush_duration`` specify optional durations in seconds (leave ``0.0`` to use theme defaults).
- ``enter_exit`` selects an ``XtkThemeTransitionKind``: ``XTK_THEME_TRANSITION_NONE``, ``XTK_THEME_TRANSITION_ENTRANCE``, ``XTK_THEME_TRANSITION_ADD_DELETE``, ``XTK_THEME_TRANSITION_CONTENT``, ``XTK_THEME_TRANSITION_REORDER``, or ``XTK_THEME_TRANSITION_POPUP``. Always pair ``enter_exit`` transitions on dynamic lists with ``xtk_keyed`` or ``xtk_keyed_u64``.

Shared-Element Transitions (``xtk_connected``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When transitioning between a summary view and a detail view (or across pages inside :doc:`components/frame`), tag the shared hero element in both views with the same key using ``xtk_connected``. Tag any companion detail text that should fly in alongside the hero with ``xtk_connected_coord``:

.. code-block:: c

   XtkConnectedDesc cfg = {.kind = XTK_CONNECTED_GRAVITY};

   // Summary state:
   XtkEl *thumb = xtk_connected(ui, xtk_sized(hero_card, 96, 64), "album-art", &cfg);

   // Detail state:
   XtkEl *header = xtk_row(ui, (XtkStackDesc){.gap = 20}, xtk_kids(
       xtk_connected(ui, xtk_sized(hero_card, 220, 140), "album-art", &cfg),
       xtk_connected_coord(ui, detail_column, "album-art")
   ));

``XtkConnectedDesc.kind`` supports ``XTK_CONNECTED_GRAVITY`` (arc with elevation shadow), ``XTK_CONNECTED_DIRECT`` (point-to-point), and ``XTK_CONNECTED_BASIC`` (cross-fade). All animations respect Windows ``UISettings.AnimationsEnabled`` (queryable via ``flux_animations_enabled()``). For full timing curves and page choreography, see :doc:`/guides/motion_and_transitions` and :doc:`components/frame`.
