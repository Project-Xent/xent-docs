Image
=====

``xtk_image`` decodes and renders raster images (PNG, JPEG, BMP, WebP), SVG vectors, animated GIFs, and APNGs off the UI thread — register ``flux_controls_use(&flux_ctrl_image)``.

Basic Usage
-----------

.. code-block:: c

   #include <fluxent/flux_host.h>

   // Intern a file path once (or on demand); the XtkResource ID stays valid for the process lifetime:
   XtkResource hero_res = flux_image_respath("assets/hero.png");

   XtkEl *photo = xtk_sized(
       xtk_image(
           ui,
           (XtkImageDesc){
               .source  = hero_res,
               .stretch = XTK_IMAGE_UNIFORM,
           }
       ),
       320.0f,
       180.0f
   );

Common Patterns
---------------

Natural Sizing vs. Stretch Modes
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When you omit ``xtk_sized``, ``xtk_image`` measures to the image's natural pixel/SVG dimensions as soon as its header finishes decoding. Inside a fixed box, ``.stretch`` controls aspect handling (``XTK_IMAGE_UNIFORM``, ``XTK_IMAGE_FILL``, ``XTK_IMAGE_UNIFORM_TO_FILL``, or ``XTK_IMAGE_NONE``):

.. code-block:: c

   XtkEl *cover = xtk_sized(
       xtk_image(ui, (XtkImageDesc){
           .source  = flux_image_respath("assets/banner.jpg"),
           .stretch = XTK_IMAGE_UNIFORM_TO_FILL,
           .opened  = xtk_msg(MSG_IMG_READY),
           .failed  = xtk_msg(MSG_IMG_ERROR),
       }),
       480.0f,
       200.0f
   );

Nine-Grid (9-Slice) Frame Scaling
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Combine ``.stretch = XTK_IMAGE_FILL`` with ``.nine = {left, top, right, bottom}`` to keep corner regions unscaled while stretching edges and center:

.. code-block:: c

   XtkEl *frame_img = xtk_sized(
       xtk_image(
           ui,
           (XtkImageDesc){
               .source  = flux_image_respath("assets/frame.png"),
               .stretch = XTK_IMAGE_FILL,
               .nine    = {12.0f, 12.0f, 12.0f, 12.0f},
           }
       ),
       240.0f,
       80.0f
   );

Descriptor Fields
-----------------

.. list-table::
   :header-rows: 1
   :widths: 20 24 56

   * - Field
     - Type
     - Description
   * - ``source``
     - ``XtkResource``
     - Image resource handle returned by ``flux_image_respath(utf8_path)``.
   * - ``stretch``
     - ``XtkImageStretch``
     - ``XTK_IMAGE_NONE`` (``0``), ``XTK_IMAGE_FILL``, ``XTK_IMAGE_UNIFORM``, or ``XTK_IMAGE_UNIFORM_TO_FILL``.
   * - ``nine``
     - ``XentInsets``
     - ``{left, top, right, bottom}`` 9-slice corner insets in DIPs.
   * - ``opened``
     - ``XtkMsg``
     - Posted once the image finishes decoding and is ready to display.
   * - ``failed``
     - ``XtkMsg``
     - Posted if the file cannot be read or decoded.

Attach ``xtk_automation(ui, img, &(XtkAutomation){.name = "..."})`` to provide alt text for screen readers; see :doc:`/declarative/basics`.
