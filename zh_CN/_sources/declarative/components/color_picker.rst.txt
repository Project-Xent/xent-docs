ColorPicker
===========

``xtk_color_picker`` combines a 2D color spectrum, third-axis slider, optional alpha slider, and RGB/HSV/hex channel inputs — register ``flux_controls_use(&flux_ctrl_colorpicker)`` (plus ``&flux_ctrl_colorspectrum`` and ``&flux_ctrl_colorslider`` for UI Automation sub-sliders).

Basic Usage
-----------

.. code-block:: c

   // Inside update():
   case MSG_ACCENT_COLOR:
       m->accent = (XtkColor){.rgba = (uint32_t)msg.i};
       break;

   // Inside view():
   XtkEl *picker = xtk_color_picker(
       ui,
       (XtkColorPickerDesc){
           .color  = m->accent,
           .change = xtk_msg(MSG_ACCENT_COLOR),
       }
   );

Common Patterns
---------------

Alpha Channel and Expandable Channel Fields
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Enable ``.alpha = true`` to expose opacity editing and ``.morebutton = true`` to let the user collapse or expand the numeric RGB/HSV text inputs. ``XtkColor`` stores a packed ``0xRRGGBBAA`` word:

.. code-block:: c

   XtkEl *fill_picker = xtk_color_picker(
       ui,
       (XtkColorPickerDesc){
           .color      = m->fill_color,
           .alpha      = true,
           .morebutton = true,
           .spectrum   = XTK_SPECTRUM_HUE_VALUE,
           .change     = xtk_msg(MSG_FILL_COLOR),
       }
   );

   uint32_t c = m->fill_color.rgba;
   XtkEl *hex = xtk_text(
       ui,
       xtk_fmt(ui, "#%02X%02X%02X%02X", c >> 24, (c >> 16) & 0xffu, (c >> 8) & 0xffu, c & 0xffu),
       (XtkTextDesc){0}
   );

Create initial colors with ``xtk_color_rgb(r, g, b)``, ``xtk_color_rgba(r, g, b, a)``, or ``xtk_color_hex(0x0078d4)``, and read normalized ``0.0f..1.0f`` channels with ``xtk_color_rf``, ``xtk_color_gf``, ``xtk_color_bf``, and ``xtk_color_af``.

Descriptor Fields
-----------------

.. list-table::
   :header-rows: 1
   :widths: 20 22 58

   * - Field
     - Type
     - Description
   * - ``color``
     - ``XtkColor``
     - Current packed ``0xRRGGBBAA`` color value.
   * - ``alpha``
     - ``bool``
     - Shows the alpha slider and alpha numeric input when ``true``.
   * - ``morebutton``
     - ``bool``
     - Shows a More/Less toggle button over the numeric channel fields when ``true``.
   * - ``spectrum``
     - ``XtkSpectrum``
     - 2D spectrum axes: ``XTK_SPECTRUM_HUE_SATURATION`` (default), ``XTK_SPECTRUM_HUE_VALUE``, or ``XTK_SPECTRUM_SATURATION_VALUE``.
   * - ``disabled``
     - ``bool``
     - Disables spectrum, sliders, and text inputs when ``true``.
   * - ``change``
     - ``XtkMsg``
     - Posted live as the color changes; ``(uint32_t)msg.i`` holds the packed ``0xRRGGBBAA`` value.

See :doc:`/declarative/layout_and_motion` for applying ``XtkColor`` values with ``xtk_style``.
