Pager & PipsPager
=================

Switch between numbered pages with ``xtk_pager`` (register ``flux_controls_use(&flux_ctrl_pager)``) or show a compact dot strip for carousels with ``xtk_pips`` (register ``flux_controls_use(&flux_ctrl_pips)``).

Basic Usage
-----------

.. code-block:: c

   XtkEl *pager = xtk_pager(
       ui,
       (XtkPagerDesc){
           .nitem        = 32,
           .sel          = m->page_index,
           .display_mode = XTK_PAGER_DISPLAY_BUTTON_PANEL,
           .first_button = XTK_PAGER_BUTTON_VISIBLE,
           .last_button  = XTK_PAGER_BUTTON_VISIBLE,
           .select       = xtk_msg(MSG_PAGE_SELECT),
       }
   );

Common Patterns
---------------

NumberBox and ComboBox Display Modes
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

For large page counts, switch ``display_mode`` to ``XTK_PAGER_DISPLAY_NUMBER_BOX`` or ``XTK_PAGER_DISPLAY_COMBO_BOX`` and customize the surrounding label with ``prefix`` / ``suffix``:

.. code-block:: c

   XtkEl *jump_pager = xtk_pager(
       ui,
       (XtkPagerDesc){
           .nitem        = 250,
           .sel          = m->page_index,
           .display_mode = XTK_PAGER_DISPLAY_NUMBER_BOX,
           .prefix       = "Page",
           .suffix       = "of 250",
           .select       = xtk_msg(MSG_PAGE_SELECT),
       }
   );

PipsPager Paired with a Carousel
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

``xtk_pips`` renders a row or column of pip dots that scrolls smoothly when ``nitem`` exceeds ``max_visible``. Bind it to the same selected index and message tag as :doc:`flip_view`:

.. code-block:: c

   XtkEl *dots = xtk_pips(
       ui,
       (XtkPipsDesc){
           .nitem       = 5,
           .sel         = m->slide,
           .max_visible = 5,
           .nav         = XTK_PIPS_NAV_ON_HOVER,
           .select      = xtk_msg(MSG_SLIDE_SELECT),
       }
   );

Descriptor Fields
-----------------

``XtkPagerDesc`` (``xtk_pager``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 22 26 52

   * - Field
     - Type
     - Description
   * - ``nitem``
     - ``int``
     - Total number of pages (clamped to at least ``1``).
   * - ``sel``
     - ``int``
     - Zero-based active page index.
   * - ``display_mode``
     - ``XtkPagerDisplayMode``
     - ``XTK_PAGER_DISPLAY_AUTO`` (default), ``XTK_PAGER_DISPLAY_COMBO_BOX``, ``XTK_PAGER_DISPLAY_NUMBER_BOX``, or ``XTK_PAGER_DISPLAY_BUTTON_PANEL``.
   * - ``first_button``, ``prev_button``, ``next_button``, ``last_button``
     - ``XtkPagerButtonVis``
     - ``XTK_PAGER_BUTTON_VISIBLE`` (default), ``XTK_PAGER_BUTTON_HIDDEN_ON_EDGE``, or ``XTK_PAGER_BUTTON_HIDDEN``.
   * - ``prefix``, ``suffix``
     - ``char const *``
     - Optional text labels before and after the page input.
   * - ``hide_ends``
     - ``bool``
     - Hides first/last page number buttons in button-panel mode when ``true``.
   * - ``select``
     - ``XtkMsg``
     - Posted when the page changes; ``msg.i`` is the zero-based page index.

``XtkPipsDesc`` (``xtk_pips``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 22 26 52

   * - Field
     - Type
     - Description
   * - ``nitem``
     - ``int``
     - Total number of pips.
   * - ``sel``
     - ``int``
     - Zero-based selected pip index.
   * - ``max_visible``
     - ``int``
     - Maximum pips visible at once before scrolling (defaults to ``5`` when ``<= 0``).
   * - ``vertical``
     - ``bool``
     - Arranges pips vertically when ``true``.
   * - ``nav``
     - ``XtkPipsNavVis``
     - Previous/Next arrow visibility: ``XTK_PIPS_NAV_COLLAPSED`` (default), ``XTK_PIPS_NAV_VISIBLE``, or ``XTK_PIPS_NAV_ON_HOVER``.
   * - ``select``
     - ``XtkMsg``
     - Posted when a pip or nav arrow is clicked; ``msg.i`` is the zero-based index.
