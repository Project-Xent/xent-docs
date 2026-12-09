========
ComboBox
========

``xtk_combo_create`` presents a compact dropdown selector with optional free-text editing. Register ``flux_controls_use(&flux_ctrl_combo)``.

Basic Usage
-----------

Populate dropdown options with ``xtk_txn_setitems`` during creation (or ``xtk_ctrl_setitems`` at runtime) and subscribe to ``xtk_combo_onselect``:

.. code-block:: c

   static char const *const kFonts[] = {"Segoe UI", "Cascadia Code", "Consolas"};

   static uint32_t on_font_selected(void *user, XtkEvent const *e) {
       (void)user;
       int32_t idx = e->payload.u.i32;
       (void)idx;
       return XTK_EVENT_HANDLED;
   }

   XtkLocalId cb = xtk_combo_create(txn, parent, &(XtkComboProps){
       .set = XTK_COMBO_SEL_MASK | XTK_COMBO_PLACEHOLDER_MASK | XTK_COMBO_W_MASK,
       .sel = 0,
       .placeholder = "Choose a font",
       .w = 220.0f,
   });
   xtk_txn_setitems(txn, xtk_ref_local(cb), kFonts, 3);
   xtk_combo_onselect(txn, xtk_ref_local(cb), on_font_selected, NULL);

Common Patterns
---------------

Editable ComboBox
~~~~~~~~~~~~~~~~~

Set ``editable = true`` so users can either pick a preset from the dropdown list or type a custom value and press Enter (firing ``xtk_combo_onsubmit``):

.. code-block:: c

   static char const *const kZoomPresets[] = {"50%", "100%", "150%", "200%"};

   static uint32_t on_zoom_submitted(void *user, XtkEvent const *e) {
       (void)user;
       char const *custom = e->payload.u.string.data;
       uint32_t len = e->payload.u.string.len;
       (void)custom;
       (void)len;
       return XTK_EVENT_HANDLED;
   }

   XtkLocalId zoom = xtk_combo_create(txn, parent, &(XtkComboProps){
       .set = XTK_COMBO_EDITABLE_MASK | XTK_COMBO_TEXT_MASK | XTK_COMBO_W_MASK,
       .editable = true,
       .text = "100%",
       .w = 140.0f,
   });
   xtk_txn_setitems(txn, xtk_ref_local(zoom), kZoomPresets, 4);
   xtk_combo_onselect(txn, xtk_ref_local(zoom), on_zoom_preset, ctx);
   xtk_combo_onsubmit(txn, xtk_ref_local(zoom), on_zoom_submitted, ctx);

Replacing options dynamically
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Call ``xtk_ctrl_setitems`` and reset ``xtk_combo_setsel`` when one dropdown's options depend on an earlier selection:

.. code-block:: c

   xtk_ctrl_setitems(scene, city_combo, region_cities, region_city_count);
   xtk_combo_setsel(scene, city_combo, 0, (XtkChangeStamp){0});

Props & Events
--------------

``xtk_combo_create`` accepts ``XtkComboProps`` (``XTK_COMBO_*_MASK``). Options are set with ``xtk_txn_setitems`` or ``xtk_ctrl_setitems``. For shared layout and accessibility fields, see :doc:`/imperative/transactions_and_events`.

.. list-table::
   :header-rows: 1
   :widths: 32 20 48

   * - Field / Setter
     - Type
     - Description
   * - ``sel`` / ``xtk_combo_setsel``
     - ``int32_t``
     - Zero-based selected option index (``-1`` for no selection).
   * - ``placeholder`` / ``xtk_combo_setplaceholder``
     - ``char const *``
     - Prompt text shown when ``sel < 0`` and ``text`` is empty.
   * - ``editable`` / ``xtk_combo_seteditable``
     - ``bool``
     - Replaces the static button face with an inline text input.
   * - ``text`` / ``xtk_combo_settext``
     - ``char const *``
     - Current text in an editable ``ComboBox``.
   * - ``enabled`` / ``xtk_combo_setenabled``
     - ``bool``
     - Enables or disables opening the popup and editing text.

.. list-table::
   :header-rows: 1
   :widths: 34 24 42

   * - Event Hook
     - Payload
     - Description
   * - ``xtk_combo_onselect``
     - ``I32`` (``u.i32``)
     - Fires with the zero-based index of the chosen option.
   * - ``xtk_combo_onsubmit``
     - ``STRING`` (``u.string``)
     - Fires when Enter is pressed inside an ``editable`` ``ComboBox``.
   * - ``xtk_combo_oninvoke``
     - ``NONE``
     - Fires when the dropdown is invoked.
