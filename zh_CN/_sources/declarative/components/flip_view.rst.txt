FlipView
========

``xtk_flip`` displays one child item at a time with hover navigation arrows, mouse-wheel flipping, and arrow-key paging — register ``flux_controls_use(&flux_ctrl_flip)``.

Basic Usage
-----------

.. code-block:: c

   XtkEl *gallery = xtk_sized(
       xtk_flip(
           ui,
           (XtkFlipDesc){
               .sel    = m->slide,
               .select = xtk_msg(MSG_SLIDE),
           },
           xtk_kids(slide_one, slide_two, slide_three)
       ),
       560.0f,
       300.0f
   );

Common Patterns
---------------

Pairing FlipView with PipsPager
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Combine ``xtk_flip`` and :doc:`pager` (``xtk_pips``) over the same model index and message tag so either the overlay arrows or the dot strip advances the active slide:

.. code-block:: c

   XtkEl *carousel = xtk_column(
       ui,
       (XtkStackDesc){.gap = 12, .align = XENT_FLEX_ALIGN_CENTER},
       xtk_kids(
           xtk_sized(
               xtk_flip(
                   ui,
                   (XtkFlipDesc){.sel = m->slide, .select = xtk_msg(MSG_SLIDE)},
                   xtk_kids(slide_a, slide_b, slide_c, slide_d)
               ),
               560.0f,
               300.0f
           ),
           xtk_pips(
               ui,
               (XtkPipsDesc){
                   .nitem  = 4,
                   .sel    = m->slide,
                   .nav    = XTK_PIPS_NAV_ON_HOVER,
                   .select = xtk_msg(MSG_SLIDE),
               }
           )
       )
   );

Vertical FlipView
~~~~~~~~~~~~~~~~~

Set ``.vertical = true`` to flip vertically with Up/Down navigation buttons and vertical wheel scrolling:

.. code-block:: c

   XtkEl *vertical_deck = xtk_sized(
       xtk_flip(
           ui,
           (XtkFlipDesc){.sel = m->card_idx, .vertical = true, .select = xtk_msg(MSG_CARD)},
           xtk_kids(card_1, card_2, card_3)
       ),
       400.0f,
       260.0f
   );

Descriptor Fields
-----------------

.. list-table::
   :header-rows: 1
   :widths: 20 20 60

   * - Field
     - Type
     - Description
   * - ``sel``
     - ``int``
     - Zero-based index of the currently visible child element.
   * - ``vertical``
     - ``bool``
     - Flips top-to-bottom instead of left-to-right when ``true``.
   * - ``select``
     - ``XtkMsg``
     - Posted when the user navigates to another page; ``msg.i`` holds the zero-based child index.

Give ``xtk_flip`` explicit dimensions with ``xtk_sized`` (or ``xtk_grow`` inside a sized container) so each page has a viewport to fill.
