===========
ColorPicker
===========

``xtk_colorpicker_create`` provides a 2D color spectrum, value/alpha sliders, and optional RGB/HSV/hex text inputs. Register ``flux_controls_use(&flux_ctrl_colorpicker)``.

Basic Usage
-----------

Colors use ``XtkColor`` (packed ``0xRRGGBBAA`` via ``xtk_color_rgb``, ``xtk_color_rgba``, or ``xtk_color_hex``). In ``xtk_colorpicker_onvalue``, read ``(uint32_t)e->payload.u.i32`` as the packed ``0xRRGGBBAA`` word:

.. code-block:: c

   static uint32_t on_color_changed(void *user, XtkEvent const *e) {
       (void)user;
       XtkColor c = {.rgba = (uint32_t)e->payload.u.i32};
       uint8_t r = (uint8_t)(c.rgba >> 24);
       uint8_t g = (uint8_t)(c.rgba >> 16);
       uint8_t b = (uint8_t)(c.rgba >> 8);
       uint8_t a = (uint8_t)(c.rgba & 0xff);
       (void)r; (void)g; (void)b; (void)a;
       return XTK_EVENT_HANDLED;
   }

   XtkLocalId cp = xtk_colorpicker_create(txn, parent, &(XtkColorPickerProps){
       .set = XTK_COLORPICKER_COLOR_MASK | XTK_COLORPICKER_ALPHA_MASK |
              XTK_COLORPICKER_MOREBUTTON_MASK,
       .color = xtk_color_hex(0x0078D4),
       .alpha = true,
       .morebutton = true,
   });
   xtk_colorpicker_onvalue(txn, xtk_ref_local(cp), on_color_changed, NULL);

Common Patterns
---------------

Switching spectrum axes
~~~~~~~~~~~~~~~~~~~~~~~

Choose which two HSV axes map onto the 2D spectrum box (leaving the third axis on the companion slider):

.. code-block:: c

   xtk_colorpicker_setspectrum(
       scene, cp_ctrl, XTK_SPECTRUM_SATURATION_VALUE, (XtkChangeStamp){0});

Compact picker without channel fields
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Leave ``alpha = false`` and ``morebutton = false`` when embedding ``ColorPicker`` inside a toolbar flyout where only the spectrum, third-channel slider, and hex preview are needed:

.. code-block:: c

   xtk_colorpicker_create(txn, xtk_ref_local(flyout), &(XtkColorPickerProps){
       .set = XTK_COLORPICKER_COLOR_MASK,
       .color = xtk_color_rgb(232, 17, 35),
   });

Props & Events
--------------

``xtk_colorpicker_create`` accepts ``XtkColorPickerProps`` (``XTK_COLORPICKER_*_MASK``). For shared layout and accessibility fields, see :doc:`/imperative/transactions_and_events`.

.. list-table::
   :header-rows: 1
   :widths: 34 20 46

   * - Field / Setter
     - Type
     - Description
   * - ``color`` / ``xtk_colorpicker_setcolor``
     - ``XtkColor``
     - Current RGBA color (packed ``0xRRGGBBAA``).
   * - ``alpha`` / ``xtk_colorpicker_setalpha``
     - ``bool``
     - Shows the opacity slider and alpha numeric channel when ``true``.
   * - ``morebutton`` / ``xtk_colorpicker_setmorebutton``
     - ``bool``
     - Shows the "More / Less" toggle for numeric RGB/HSV channel boxes.
   * - ``spectrum`` / ``xtk_colorpicker_setspectrum``
     - ``XtkSpectrum``
     - ``XTK_SPECTRUM_HUE_SATURATION``, ``HUE_VALUE``, or ``SATURATION_VALUE``.
   * - ``enabled`` / ``xtk_colorpicker_setenabled``
     - ``bool``
     - Enables or disables color picking and channel text inputs.

.. list-table::
   :header-rows: 1
   :widths: 34 22 44

   * - Event Hook
     - Payload
     - Description
   * - ``xtk_colorpicker_onvalue``
     - ``I32`` (``u.i32``)
     - Fires continuously with the packed ``0xRRGGBBAA`` word in ``(uint32_t)u.i32``.
