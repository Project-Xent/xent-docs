=====
Pager
=====

``xtk_pager_create`` renders numbered page navigation controls, while ``xtk_pips_create`` renders a compact dot indicator strip for carousels and onboarding flows. Register ``flux_controls_use(&flux_ctrl_pager)`` or ``flux_controls_use(&flux_ctrl_pips)``.

Basic Usage
-----------

.. code-block:: c

   static uint32_t on_page_selected(void *user, XtkEvent const *e) {
       (void)user;
       int32_t page = e->payload.u.i32; // 0-based page index
       (void)page;
       return XTK_EVENT_HANDLED;
   }

   XtkLocalId pager = xtk_pager_create(txn, parent, &(XtkPagerProps){
       .set = XTK_PAGER_NITEM_MASK | XTK_PAGER_SEL_MASK | XTK_PAGER_DISPLAY_MASK,
       .nitem = 12,
       .sel = 0,
       .display = XTK_PAGER_DISPLAY_BUTTON_PANEL,
   });
   xtk_pager_onselect(txn, xtk_ref_local(pager), on_page_selected, NULL);

Common Patterns
---------------

NumberBox or ComboBox pager with edge rules
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Switch ``display`` for large page counts and hide the First/Previous or Next/Last buttons automatically on the first and last pages:

.. code-block:: c

   XtkLocalId pager = xtk_pager_create(txn, parent, &(XtkPagerProps){
       .set = XTK_PAGER_NITEM_MASK | XTK_PAGER_SEL_MASK |
              XTK_PAGER_DISPLAY_MASK | XTK_PAGER_PREFIX_MASK | XTK_PAGER_SUFFIX_MASK |
              XTK_PAGER_FIRST_MASK | XTK_PAGER_PREV_MASK |
              XTK_PAGER_NEXT_MASK | XTK_PAGER_LAST_MASK,
       .nitem = 250,
       .sel = 0,
       .display = XTK_PAGER_DISPLAY_NUMBER_BOX,
       .prefix = "Page",
       .suffix = "of 250",
       .first = XTK_PAGER_BUTTON_HIDDEN_ON_EDGE,
       .prev = XTK_PAGER_BUTTON_HIDDEN_ON_EDGE,
       .next = XTK_PAGER_BUTTON_HIDDEN_ON_EDGE,
       .last = XTK_PAGER_BUTTON_HIDDEN_ON_EDGE,
   });

PipsPager dot strip
~~~~~~~~~~~~~~~~~~~

Use ``xtk_pips_create`` for a compact dot indicator with optional hover-only previous/next arrows:

.. code-block:: c

   XtkLocalId pips = xtk_pips_create(txn, parent, &(XtkPipsProps){
       .set = XTK_PIPS_NITEM_MASK | XTK_PIPS_SEL_MASK |
              XTK_PIPS_MAXVISIBLE_MASK | XTK_PIPS_NAV_MASK,
       .nitem = 8,
       .sel = 0,
       .maxvisible = 5,
       .nav = XTK_PIPS_NAV_ON_HOVER,
   });
   xtk_pips_onselect(txn, xtk_ref_local(pips), on_page_selected, NULL);

Props & Events
--------------

``xtk_pager_create`` accepts ``XtkPagerProps`` (``XTK_PAGER_*_MASK``); ``xtk_pips_create`` accepts ``XtkPipsProps`` (``XTK_PIPS_*_MASK``). For shared layout and accessibility fields, see :doc:`/imperative/transactions_and_events`.

.. list-table::
   :header-rows: 1
   :widths: 28 26 46

   * - Field / Setter
     - Type
     - Description
   * - ``nitem`` / ``setnitem``
     - ``int32_t``
     - Total number of pages on ``Pager`` or ``PipsPager``.
   * - ``sel`` / ``setsel``
     - ``int32_t``
     - Zero-based active page index on ``Pager`` or ``PipsPager``.
   * - ``display`` / ``xtk_pager_setdisplay``
     - ``XtkPagerDisplayMode``
     - ``XTK_PAGER_DISPLAY_AUTO``, ``COMBO_BOX``, ``NUMBER_BOX``, or ``BUTTON_PANEL``.
   * - ``first``, ``prev``, ``next``, ``last``
     - ``XtkPagerButtonVis``
     - ``XTK_PAGER_BUTTON_VISIBLE``, ``HIDDEN_ON_EDGE``, or ``HIDDEN`` on ``Pager``.
   * - ``prefix``, ``suffix``
     - ``char const *``
     - Text labels before and after the input box on ``Pager``.
   * - ``hideends`` / ``xtk_pager_sethideends``
     - ``bool``
     - Hide First and Last jump indicators in button-panel mode.
   * - ``dir`` / ``xtk_pips_setdir``
     - ``XtkStackDirection``
     - ``XTK_STACK_ROW`` (horizontal) or ``XTK_STACK_COLUMN`` (vertical) on ``PipsPager``.
   * - ``maxvisible`` / ``xtk_pips_setmaxvisible``
     - ``int32_t``
     - Maximum visible dots before scrolling the pip window.
   * - ``nav`` / ``xtk_pips_setnav``
     - ``XtkPipsNavVis``
     - ``XTK_PIPS_NAV_COLLAPSED``, ``VISIBLE``, or ``ON_HOVER`` for prev/next buttons.

.. list-table::
   :header-rows: 1
   :widths: 34 22 44

   * - Event Hook
     - Payload
     - Description
   * - ``xtk_pager_onselect`` / ``xtk_pips_onselect``
     - ``I32`` (``u.i32``)
     - Fires with the newly selected zero-based page index.
   * - ``xtk_pager_oninvoke`` / ``xtk_pips_oninvoke``
     - ``NONE``
     - Fires when a page step action is invoked.
