Text & FontIcon
===============

Render DirectWrite text paragraphs with ``xtk_text`` (register ``flux_controls_use(&flux_ctrl_text)``) and scalable Fluent icon glyphs with ``xtk_fonticon`` (register ``flux_controls_use(&flux_ctrl_fonticon)``).

Basic Usage
-----------

.. code-block:: c

   XtkEl *heading = xtk_row(
       ui,
       (XtkStackDesc){.gap = 8, .align = XENT_FLEX_ALIGN_CENTER},
       xtk_kids(
           xtk_fonticon(ui, "Home", (XtkFontIconDesc){.size = 20}),
           xtk_text(ui, "Overview", (XtkTextDesc){.size = 20, .weight = XTK_FONT_SEMI_BOLD})
       )
   );

Common Patterns
---------------

Line Clamping, Ellipsis Truncation, and Text Selection
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Text wraps automatically across lines unless ``.nowrap = true``. Combine ``.max_lines`` with ``.trim`` to truncate overflowing paragraphs cleanly, or set ``.selectable = true`` to allow mouse drag and ``Shift+Arrow`` / ``Ctrl+C`` selection:

.. code-block:: c

   XtkEl *excerpt = xtk_text(
       ui,
       m->article_body,
       (XtkTextDesc){
           .size      = 14,
           .max_lines = 2,
           .trim      = XTK_TRIM_WORD_ELLIPSIS,
       }
   );

   XtkEl *copyable = xtk_text(
       ui,
       "commit 979c415 — click and drag or press Ctrl+C to copy",
       (XtkTextDesc){.font_family = "Cascadia Code", .size = 13, .selectable = true}
   );

Named Glyphs, Colors, and RTL Mirroring on ``xtk_fonticon``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Pass either a named Fluent icon (such as ``"Search"``, ``"Settings"``, ``"Heart"``, ``"Forward"``) or a raw UTF-8 glyph codepoint (such as ``"\xEE\x9C\xB4"``). Set ``.mirrored_when_rtl = true`` on directional icons so they flip automatically inside ``XENT_DIRECTION_RTL`` containers:

.. code-block:: c

   XtkEl *icons = xtk_row(
       ui,
       (XtkStackDesc){.gap = 12, .align = XENT_FLEX_ALIGN_CENTER},
       xtk_kids(
           xtk_fonticon(ui, "Heart",   (XtkFontIconDesc){.size = 24, .color = xtk_color_rgb(0xc4, 0x2b, 0x1c)}),
           xtk_fonticon(ui, "Forward", (XtkFontIconDesc){.mirrored_when_rtl = true})
       )
   );

Descriptor Fields
-----------------

``XtkTextDesc`` (``xtk_text(ui, content, desc)``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 20 22 58

   * - Field
     - Type
     - Description
   * - ``font_family``
     - ``char const *``
     - Optional font family name (defaults to the system UI font when ``NULL``).
   * - ``size``
     - ``float``
     - Font size in DIPs (``0.0f`` inherits from ancestor or defaults to ``14`` DIPs).
   * - ``weight``
     - ``XtkFontWeight``
     - ``XTK_FONT_INHERIT`` (``0``), ``THIN`` (``100``) .. ``REGULAR`` (``400``), ``MEDIUM`` (``500``), ``SEMI_BOLD`` (``600``), ``BOLD`` (``700``) .. ``BLACK`` (``900``).
   * - ``align``
     - ``XtkTextAlign``
     - ``XTK_TEXT_LEFT`` (default), ``XTK_TEXT_CENTER``, ``XTK_TEXT_RIGHT``, or ``XTK_TEXT_JUSTIFY``.
   * - ``color``
     - ``XtkColor``
     - Explicit foreground color (zero uses the current theme primary text brush).
   * - ``max_lines``
     - ``uint32_t``
     - Maximum visible lines before clamping (``0`` = unlimited).
   * - ``trim``
     - ``XtkTextTrim``
     - ``XTK_TRIM_NONE`` (default), ``CHAR``, ``CHAR_ELLIPSIS``, ``WORD``, ``WORD_ELLIPSIS``, or ``PATH_ELLIPSIS``.
   * - ``nowrap``
     - ``bool``
     - Keeps text on a single line without wrapping when ``true``.
   * - ``selectable``
     - ``bool``
     - Enables pointer/keyboard text selection and ``Ctrl+C`` copy when ``true``.

``XtkFontIconDesc`` (``xtk_fonticon(ui, glyph, desc)``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 24 20 56

   * - Field
     - Type
     - Description
   * - ``font_family``
     - ``char const *``
     - Optional icon font family override (defaults to Segoe Fluent Icons / Segoe MDL2 Assets).
   * - ``size``, ``weight``, ``color``
     - ``float``, ``XtkFontWeight``, ``XtkColor``
     - Glyph size in DIPs (default ``20.0f``), weight, and foreground override.
   * - ``mirrored_when_rtl``
     - ``bool``
     - Mirrors the glyph horizontally in RTL subtrees when ``true``.
