=====
Image
=====

``xtk_image_create`` displays raster images (PNG, JPEG, WebP, BMP, ICO), animated GIFs and APNGs, and vector SVGs loaded through ``flux_image_respath``. Register ``flux_controls_use(&flux_ctrl_image)``.

Basic Usage
-----------

Register a file path once with ``flux_image_respath`` (from ``<fluxent/flux_host.h>``) to obtain a process-lifetime ``XtkResource`` handle, then pass it as ``.src``:

.. code-block:: c

   #include <fluxent/flux_host.h>

   XtkResource hero = flux_image_respath("assets/cover.png");

   XtkLocalId img = xtk_image_create(txn, parent, &(XtkImageProps){
       .set = XTK_IMAGE_SRC_MASK | XTK_IMAGE_FIT_MASK |
              XTK_IMAGE_W_MASK | XTK_IMAGE_H_MASK | XTK_IMAGE_ANAME_MASK,
       .src = hero,
       .fit = XTK_IMAGE_UNIFORM_TO_FILL,
       .w = 320.0f,
       .h = 180.0f,
       .aname = "Album cover art",
   });

Common Patterns
---------------

9-slice NineGrid stretching
~~~~~~~~~~~~~~~~~~~~~~~~~~~

Set ``nl``, ``nt``, ``nr``, and ``nb`` corner insets in DIPs to preserve corner borders while stretching only the center edges of a frame or bubble texture:

.. code-block:: c

   XtkLocalId frame_img = xtk_image_create(txn, parent, &(XtkImageProps){
       .set = XTK_IMAGE_SRC_MASK | XTK_IMAGE_FIT_MASK |
              XTK_IMAGE_NL_MASK | XTK_IMAGE_NT_MASK |
              XTK_IMAGE_NR_MASK | XTK_IMAGE_NB_MASK |
              XTK_IMAGE_W_MASK | XTK_IMAGE_H_MASK,
       .src = border_tex,
       .fit = XTK_IMAGE_FILL,
       .nl = 12.0f, .nt = 12.0f, .nr = 12.0f, .nb = 12.0f,
       .w = 240.0f, .h = 80.0f,
   });

Handling load completion and decode failure
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Subscribe to ``xtk_image_onopened`` and ``xtk_image_onfailed`` to hide a loading placeholder or swap in a fallback graphic if an asset is missing:

.. code-block:: c

   xtk_image_onopened(txn, xtk_ref_local(img), on_img_ready, ctx);
   xtk_image_onfailed(txn, xtk_ref_local(img), on_img_error, ctx);

Props & Events
--------------

``xtk_image_create`` accepts ``XtkImageProps`` (``XTK_IMAGE_*_MASK``). For shared layout and accessibility fields, see :doc:`/imperative/transactions_and_events`.

.. list-table::
   :header-rows: 1
   :widths: 32 22 46

   * - Field / Setter
     - Type
     - Description
   * - ``src`` / ``xtk_image_setsrc``
     - ``XtkResource``
     - Image resource handle returned by ``flux_image_respath``.
   * - ``fit`` / ``xtk_image_setfit``
     - ``XtkImageStretch``
     - ``XTK_IMAGE_NONE``, ``XTK_IMAGE_FILL``, ``XTK_IMAGE_UNIFORM``, or ``XTK_IMAGE_UNIFORM_TO_FILL``.
   * - ``nl``, ``nt``, ``nr``, ``nb``
     - ``float``
     - Left, top, right, and bottom 9-slice NineGrid insets in DIPs.

.. list-table::
   :header-rows: 1
   :widths: 34 22 44

   * - Event Hook
     - Payload
     - Description
   * - ``xtk_image_onopened``
     - ``NONE``
     - Fires once the image source has decoded and is ready to paint.
   * - ``xtk_image_onfailed``
     - ``NONE``
     - Fires if opening or decoding ``src`` fails.
