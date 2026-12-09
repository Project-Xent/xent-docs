Shapes & Canvas
===============

Render resolution-independent vector shapes with ``xtk_rectangle``, ``xtk_ellipse``, ``xtk_line``, ``xtk_polyline``, ``xtk_polygon``, and ``xtk_path`` (``flux_controls_use(&flux_ctrl_rectangle)``, ``&flux_ctrl_ellipse``, ``&flux_ctrl_line``, ``&flux_ctrl_polyline``, ``&flux_ctrl_polygon``, ``&flux_ctrl_path``), or record custom Direct2D display lists into ``xtk_canvas`` (``flux_controls_use(&flux_ctrl_canvas)``) with optional child elements layered on top.

Basic Usage
-----------

.. code-block:: c

   static float const kDashes[] = {6.0f, 4.0f};
   static XentPoint const kStar[] = {
       {50, 4}, {80, 82}, {6, 32}, {94, 32}, {20, 82},
   };
   static XentLinearGrad const kFillGrad = {
       .x0 = 0.0f, .y0 = 0.0f, .x1 = 120.0f, .y1 = 84.0f,
       .s0 = 0.0f, .s1 = 1.0f,
       .c0 = {0x0e, 0xa5, 0xe9, 0xff},
       .c1 = {0x63, 0x66, 0xf1, 0xff},
   };

   XtkEl *shapes = xtk_row(
       ui,
       (XtkStackDesc){.gap = 16, .wrap = XENT_FLEX_WRAP},
       xtk_kids(
           xtk_sized(
               xtk_rectangle(ui, (XtkRectDesc){
                   .style = {.fill_grad = &kFillGrad, .stroke = xtk_color_hex(0xffffff), .stroke_width = 2.0f},
                   .rx = 14.0f, .ry = 14.0f,
               }),
               120.0f, 84.0f
           ),
           xtk_sized(
               xtk_ellipse(ui, (XtkEllipseDesc){
                   .style = {.fill = xtk_color_rgba(0x10, 0xb9, 0x81, 0xcc), .stroke = xtk_color_hex(0xf97316), .stroke_width = 3.0f},
               }),
               120.0f, 84.0f
           ),
           xtk_sized(
               xtk_line(ui, (XtkLineDesc){
                   .style = {
                       .stroke = xtk_color_hex(0xf59e0b), .stroke_width = 3.5f,
                       .start_cap = XTK_CAP_ROUND, .end_cap = XTK_CAP_ROUND,
                       .dashes = kDashes, .ndash = 2,
                   },
                   .x1 = 8.0f, .y1 = 64.0f, .x2 = 110.0f, .y2 = 16.0f,
               }),
               120.0f, 84.0f
           ),
           xtk_sized(
               xtk_polygon(ui, (XtkPolyDesc){
                   .style = {.fill = xtk_color_rgba(0xa8, 0x55, 0xf7, 0xb0), .stroke = xtk_color_hex(0xe879f9), .stroke_width = 2.0f},
                   .points = kStar, .npoint = 5, .fill_rule = XTK_FILL_EVENODD,
               }),
               120.0f, 84.0f
           ),
           xtk_sized(
               xtk_path(ui, "F1 M 12 48 C 28 8, 60 8, 60 40 C 60 72, 92 72, 108 32", (XtkPathDesc){
                   .style = {.fill_grad = &kFillGrad, .stroke = xtk_color_hex(0xf43f5e), .stroke_width = 2.5f},
               }),
               120.0f, 84.0f
           )
       )
   );

Common Patterns
---------------

Stretch Modes, Gradients, and Stroke Styles
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

All six shapes share ``XtkShapeStyle``:

- **Default stretch**: ``xtk_rectangle`` and ``xtk_ellipse`` default to ``XTK_STRETCH_FILL`` (pass ``.stretch_none = true`` when you explicitly want ``XTK_STRETCH_NONE``). ``xtk_line``, ``xtk_polyline``, ``xtk_polygon``, and ``xtk_path`` default to ``XTK_STRETCH_NONE`` and also support ``XTK_STRETCH_FILL``, ``XTK_STRETCH_UNIFORM``, and ``XTK_STRETCH_UNIFORM_TO_FILL``.
- **Gradients & fills**: Set solid colors with ``.fill`` / ``.stroke`` or attach two-stop linear gradients via ``.fill_grad`` / ``.stroke_grad`` (``XentLinearGrad``).
- **Stroke geometry**: Configure ``.start_cap``, ``.end_cap``, and ``.dash_cap`` (``XTK_CAP_FLAT``, ``ROUND``, ``SQUARE``, ``TRIANGLE``), ``.line_join`` (``XTK_JOIN_MITER``, ``BEVEL``, ``ROUND``), ``.stroke_miter_limit`` (defaults to ``10.0f`` when left ``0.0f``), and ``.dashes`` / ``.ndash`` / ``.dash_offset``. All array/gradient pointers passed to declarative builders are copied into the UI frame arena during construction.

SVG Path Markup (``xtk_path``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Pass WinUI ``Path.Data`` geometry markup to ``xtk_path(ui, data, desc)``. Uppercase commands use absolute coordinates and lowercase commands use coordinates relative to the current point:

- ``F0`` / ``F1`` — Optional leading fill-rule prefix (``F0`` = ``EvenOdd``, ``F1`` = ``NonZero`` / winding).
- ``M`` / ``m`` — Move to; starts a new figure (subsequent coordinate pairs are treated as implicit line-to commands).
- ``L`` / ``l``, ``H`` / ``h``, ``V`` / ``v`` — Line to, horizontal line, vertical line.
- ``C`` / ``c``, ``S`` / ``s`` — Cubic Bezier and smooth cubic Bezier.
- ``Q`` / ``q``, ``T`` / ``t`` — Quadratic Bezier and smooth quadratic Bezier.
- ``A`` / ``a`` — Elliptical arc (``rx ry rot large_arc sweep x y``).
- ``Z`` / ``z`` — Close the active figure.

Custom Drawing with ``xtk_canvas`` and ``XentDl``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Use ``<xent/xent_display.h>`` to record display-list commands onto ``xtk_canvas``. You can either pass a fresh ``XentDl *`` directly via ``.dl`` (``xtk_canvas`` serializes it into the frame arena so you free ``dl`` immediately) or encode once into a reusable byte buffer with ``xent_dl_encode`` and tag it with ``XtkModelVer`` so unchanged frames skip re-copying and re-uploading:

.. code-block:: c

   // 1. Record per-frame XentDl (caller frees dl right after xtk_canvas):
   XentDlBuilder *b = xent_dl_begin();
   xent_dl_fillrectgrad(b, (XentRect){0, 0, 320, 160}, &bg_grad);
   uint32_t path = xent_dl_pathbegin(b);
   xent_dl_pathmove(b, 20.0f, 118.0f);
   xent_dl_pathcubic(b, 60.0f, 18.0f, 128.0f, 18.0f, 160.0f, 92.0f);
   xent_dl_strokepathgrad(b, path, &(XentStrokeStyle){.width = 3.0f, .start_cap = XTK_CAP_ROUND, .end_cap = XTK_CAP_ROUND}, &stroke_grad);
   XentDl *dl = xent_dl_end(b);

   XtkEl *direct = xtk_sized(
       xtk_canvas(ui, (XtkCanvasDesc){.dl = dl}, xtk_kids(overlay_badge)),
       320.0f, 160.0f
   );
   xent_dl_free(dl);

   // 2. Or cache wire bytes and skip unchanged updates with XtkModelVer:
   XtkEl *cached = xtk_sized(
       xtk_canvas(
           ui,
           (XtkCanvasDesc){
               .bytes   = m->canvas_bytes,
               .len     = m->canvas_len,
               .version = {.ptr = m->canvas_bytes, .revision = m->canvas_rev},
           },
           NULL
       ),
       320.0f, 160.0f
   );

Descriptor Fields
-----------------

``XtkShapeStyle`` (shared ``.style`` field on all shapes)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 24 24 52

   * - Field
     - Type
     - Description
   * - ``fill``, ``stroke``
     - ``XtkColor``
     - Solid interior fill color and outline stroke color.
   * - ``fill_grad``, ``stroke_grad``
     - ``XentLinearGrad const *``
     - Optional two-stop linear gradient brush overriding ``fill`` / ``stroke``.
   * - ``stroke_width``
     - ``float``
     - Outline thickness in DIPs (normalized to ``1.0f`` when left ``0.0f``; paired with stroke brush/color).
   * - ``stroke_miter_limit``
     - ``float``
     - Miter ratio limit for ``XTK_JOIN_MITER`` (defaults to ``10.0f`` when ``0.0f``).
   * - ``start_cap``, ``end_cap``, ``dash_cap``
     - ``XtkLineCap``
     - Line cap styles (``XTK_CAP_FLAT``, ``ROUND``, ``SQUARE``, ``TRIANGLE``).
   * - ``line_join``
     - ``XtkLineJoin``
     - Corner join style (``XTK_JOIN_MITER``, ``BEVEL``, ``ROUND``).
   * - ``dashes``, ``ndash``, ``dash_offset``
     - ``float const *``, ``uint32_t``, ``float``
     - Custom alternating dash/gap pattern lengths (in stroke-width multiples) and initial phase offset.
   * - ``stretch``, ``stretch_none``
     - ``XtkStretch``, ``bool``
     - ``NONE``, ``FILL``, ``UNIFORM``, or ``UNIFORM_TO_FILL``. Set ``stretch_none = true`` to keep ``XTK_STRETCH_NONE`` on ``Rectangle`` / ``Ellipse``.

Shape Descriptors & ``XtkCanvasDesc``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 26 24 50

   * - Descriptor & Field
     - Type
     - Description
   * - ``XtkRectDesc.rx``, ``ry``
     - ``float``
     - Horizontal and vertical corner radii on ``xtk_rectangle``.
   * - ``XtkEllipseDesc.style``
     - ``XtkShapeStyle``
     - Shared fill, stroke, dash, and stretch options on ``xtk_ellipse``.
   * - ``XtkLineDesc.x1``, ``y1``, ``x2``, ``y2``
     - ``float``
     - Start and end coordinates in local shape space on ``xtk_line``.
   * - ``XtkPolyDesc.points``, ``npoint``
     - ``XentPoint const *``, ``uint32_t``
     - Vertex list on ``xtk_polyline`` and ``xtk_polygon`` (automatically closed for polygons).
   * - ``XtkPolyDesc.fill_rule``
     - ``XtkFillRule``
     - ``XTK_FILL_EVENODD`` (default) or ``XTK_FILL_NONZERO``.
   * - ``xtk_path`` ``data``, ``XtkPathDesc.style``
     - ``char const *``, ``XtkShapeStyle``
     - SVG path markup string and shared shape style.
   * - ``XtkCanvasDesc.dl``
     - ``XentDl const *``
     - Display list serialized automatically for the current frame (caller retains ownership).
   * - ``XtkCanvasDesc.bytes``, ``len``
     - ``uint8_t const *``, ``uint32_t``
     - Pre-encoded ``xent_dl_encode`` command stream when skipping ``dl``.
   * - ``XtkCanvasDesc.version``
     - ``XtkModelVer``
     - Optional ``{ptr, revision}`` token skipping canvas re-uploads when unchanged.
