=================
Shapes and Canvas
=================

Render Direct2D-backed WinUI vector shapes with ``xtk_rectangle_create``, ``xtk_ellipse_create``, ``xtk_line_create``, ``xtk_polyline_create``, ``xtk_polygon_create``, and ``xtk_path_create``, or draw arbitrary ``XentDl`` vector command streams onto ``xtk_canvas_create``. Register ``flux_controls_use(&flux_ctrl_rectangle)``, ``&flux_ctrl_ellipse``, ``&flux_ctrl_line``, ``&flux_ctrl_polyline``, ``&flux_ctrl_polygon``, ``&flux_ctrl_path``, and ``&flux_ctrl_canvas`` for the modules you create.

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

   XtkLocalId rect = xtk_rectangle_create(txn, parent, &(XtkRectProps){
       .set = XTK_RECTANGLE_W_MASK | XTK_RECTANGLE_H_MASK |
              XTK_RECTANGLE_RX_MASK | XTK_RECTANGLE_RY_MASK |
              XTK_RECTANGLE_STROKE_MASK | XTK_RECTANGLE_STROKEWIDTH_MASK,
       .w = 120.0f, .h = 84.0f,
       .rx = 14.0f, .ry = 14.0f,
       .stroke = {.rgba = 0xffffffffu},
       .strokewidth = 2.0f,
   });
   xtk_txn_setbytes(txn, xtk_ref_local(rect), XTK_PROP_SHAPE_FILL_GRAD,
       &kFillGrad, sizeof(kFillGrad), (XtkChangeStamp){0});

   XtkLocalId poly = xtk_polygon_create(txn, parent, &(XtkPolyProps){
       .set = XTK_POLY_W_MASK | XTK_POLY_H_MASK | XTK_POLY_FILL_MASK |
              XTK_POLY_STROKE_MASK | XTK_POLY_STROKEWIDTH_MASK |
              XTK_POLY_FILLRULE_MASK,
       .w = 120.0f, .h = 84.0f,
       .fill = {.rgba = 0xa855f7b0u},
       .stroke = {.rgba = 0xe879f9ffu},
       .strokewidth = 2.0f,
       .fillrule = XTK_FILL_EVENODD,
   });
   xtk_txn_setbytes(txn, xtk_ref_local(poly), XTK_PROP_SHAPE_POINTS,
       kStar, sizeof(kStar), (XtkChangeStamp){0});

   XtkLocalId line = xtk_line_create(txn, parent, &(XtkLineProps){
       .set = XTK_LINE_W_MASK | XTK_LINE_H_MASK | XTK_LINE_STROKE_MASK |
              XTK_LINE_STROKEWIDTH_MASK | XTK_LINE_STARTCAP_MASK | XTK_LINE_ENDCAP_MASK |
              XTK_LINE_X1_MASK | XTK_LINE_Y1_MASK | XTK_LINE_X2_MASK | XTK_LINE_Y2_MASK,
       .w = 120.0f, .h = 84.0f,
       .stroke = {.rgba = 0xf59e0bffu}, .strokewidth = 3.5f,
       .startcap = XTK_CAP_ROUND, .endcap = XTK_CAP_ROUND,
       .x1 = 8.0f, .y1 = 64.0f, .x2 = 110.0f, .y2 = 16.0f,
   });
   xtk_txn_setbytes(txn, xtk_ref_local(line), XTK_PROP_STROKE_DASH_ARRAY,
       kDashes, sizeof(kDashes), (XtkChangeStamp){0});

Common Patterns
---------------

Updating shape stretch, geometry, and buffer properties on live handles
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

After resolving ``XtkLocalId`` into ``XtkCtrl``, mutate scalars with typed setters (such as ``xtk_rectangle_setstretch``, ``xtk_line_setx2``, or ``xtk_path_setdata``) and update vertex, dash, or gradient byte buffers via ``xtk_ctrl_setbytes`` (pass ``NULL, 0`` to clear a gradient, dash array, or point list):

.. code-block:: c

   xtk_ctrl_setenum(scene, shape_ctrl, XTK_PROP_SHAPE_STRETCH, XTK_STRETCH_UNIFORM, (XtkChangeStamp){0});
   xtk_path_setdata(scene, path_ctrl, new_svg_data, (uint32_t)strlen(new_svg_data), (XtkChangeStamp){0});
   xtk_ctrl_setbytes(scene, poly_ctrl, XTK_PROP_SHAPE_POINTS, pts, sizeof(pts), (XtkChangeStamp){0});

Note the WinUI defaults: ``Rectangle`` and ``Ellipse`` default ``stretch`` to ``XTK_STRETCH_FILL``, while ``Line``, ``Polyline``, ``Polygon``, and ``Path`` default to ``XTK_STRETCH_NONE``.

Recording ``XentDl`` command streams onto ``Canvas``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Record display-list drawing commands with ``<xent/xent_display.h>``, upload them inside a transaction with ``xtk_txn_setdl`` (or live with ``xtk_ctrl_setdl``), and free your local ``XentDl`` immediately afterward. Both helpers validate and serialize the display list into the command batch:

.. code-block:: c

   XtkLocalId canvas = xtk_canvas_create(txn, parent, &(XtkLayoutProps){
       .set = XTK_LAYOUT_W_MASK | XTK_LAYOUT_H_MASK,
       .w = 360.0f, .h = 160.0f,
   });

   XentDlBuilder *b = xent_dl_begin();
   xent_dl_fillrrect(b, (XentRect){8, 8, 344, 144}, 10.0f, xent_color_rgba(0x1e, 0x29, 0x3b, 0xff));
   uint32_t path = xent_dl_pathbegin(b);
   xent_dl_pathmove(b, 20.0f, 118.0f);
   xent_dl_pathquad(b, 180.0f, 24.0f, 340.0f, 118.0f);
   xent_dl_strokepathgrad(b, path, &(XentStrokeStyle){.width = 3.0f, .start_cap = XTK_CAP_ROUND, .end_cap = XTK_CAP_ROUND}, &stroke_grad);
   XentDl *dl = xent_dl_end(b);

   if (dl) {
       xtk_txn_setdl(txn, xtk_ref_local(canvas), dl, (XtkChangeStamp){0});
       xent_dl_free(dl);
   }

For pre-serialized wire buffers encoded with ``xent_dl_encode``, write directly to ``XTK_PROP_CANVAS_DL`` via ``xtk_txn_setbytes`` or ``xtk_ctrl_setbytes``. ``Canvas`` may also contain ordinary overlaid child controls created beneath ``xtk_ref_local(canvas)``.

Props & Events
--------------

Shape controls accept ``XtkRectProps`` (``XTK_RECTANGLE_*_MASK``), ``XtkShapeProps`` (``XTK_SHAPE_*_MASK`` for ``Ellipse``), ``XtkLineProps`` (``XTK_LINE_*_MASK``), ``XtkPolyProps`` (``XTK_POLY_*_MASK`` for ``Polyline`` / ``Polygon``), and ``XtkPathProps`` (``XTK_PATH_*_MASK``); ``xtk_canvas_create`` accepts ``XtkLayoutProps``. Every control exposes matching ``xtk_<ctrl>_set*`` scene setters; shared layout and accessibility fields are covered in :doc:`/imperative/transactions_and_events`.

.. list-table::
   :header-rows: 1
   :widths: 34 22 44

   * - Field / Setter
     - Type
     - Description
   * - ``fill`` / ``setfill``, ``stroke`` / ``setstroke``
     - ``XtkColor``
     - Solid fill and outline stroke colors.
   * - ``strokewidth`` / ``setstrokewidth``
     - ``float``
     - Stroke thickness in DIPs.
   * - ``stretch`` / ``setstretch``
     - ``XtkStretch``
     - ``NONE``, ``FILL``, ``UNIFORM``, or ``UNIFORM_TO_FILL``.
   * - ``startcap``, ``endcap``, ``dashcap``
     - ``XtkLineCap``
     - ``XTK_CAP_FLAT``, ``ROUND``, ``SQUARE``, or ``TRIANGLE``.
   * - ``linejoin`` / ``setlinejoin``
     - ``XtkLineJoin``
     - ``XTK_JOIN_MITER``, ``BEVEL``, or ``ROUND``.
   * - ``miterlimit`` / ``setmiterlimit``, ``dashoffset``
     - ``float``
     - Miter ratio limit (``0`` defaults to ``10.0f``) and dash phase offset.
   * - ``rx``, ``ry`` (``Rectangle``)
     - ``float``
     - Corner radii in DIPs via ``XtkRectProps`` / ``xtk_rectangle_setrx`` / ``setry``.
   * - ``x1``, ``y1``, ``x2``, ``y2`` (``Line``)
     - ``float``
     - Endpoints in local DIPs via ``XtkLineProps`` / ``xtk_line_set*``.
   * - ``fillrule`` (``Polyline`` / ``Polygon``)
     - ``XtkFillRule``
     - ``XTK_FILL_EVENODD`` (default) or ``XTK_FILL_NONZERO``.
   * - ``data`` / ``xtk_path_setdata`` (``Path``)
     - ``char const *``
     - WinUI / SVG path markup string (supports ``F0``/``F1`` prefix and ``M/L/H/V/C/S/Q/T/A/Z``).
   * - ``XTK_PROP_SHAPE_POINTS`` (``Polyline`` / ``Polygon``)
     - ``XentPoint[]`` (``BYTES``)
     - Vertex buffer set via ``xtk_txn_setbytes`` or ``xtk_ctrl_setbytes``.
   * - ``XTK_PROP_STROKE_DASH_ARRAY``
     - ``float[]`` (``BYTES``)
     - Custom dash/gap lengths set via ``xtk_txn_setbytes`` or ``xtk_ctrl_setbytes``.
   * - ``XTK_PROP_SHAPE_FILL_GRAD``, ``XTK_PROP_SHAPE_STROKE_GRAD``
     - ``XentLinearGrad`` (``BYTES``)
     - Linear gradient fill or stroke brush set via ``xtk_txn_setbytes`` / ``xtk_ctrl_setbytes``.
   * - ``xtk_txn_setdl`` / ``xtk_ctrl_setdl`` / ``XTK_PROP_CANVAS_DL``
     - ``XentDl const *`` / ``BYTES``
     - Serialized ``XentDl`` command stream rendered by ``Canvas``.
