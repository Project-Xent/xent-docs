=============
Text and Icon
=============

``xtk_text_create`` renders single-line or wrapped typography with DirectWrite shaping, ellipsis trimming, and optional text selection, while ``xtk_fonticon_create`` renders scalable Segoe Fluent Icons or custom icon-font glyphs. Register ``flux_controls_use(&flux_ctrl_text)`` and ``flux_controls_use(&flux_ctrl_fonticon)``.

Basic Usage
-----------

.. code-block:: c

   XtkLocalId row = xtk_container_create(txn, parent, &(XtkContainerProps){
       .set = XTK_CONTAINER_DIR_MASK | XTK_CONTAINER_ITEMS_MASK | XTK_CONTAINER_GAP_MASK,
       .dir = XTK_STACK_ROW,
       .items = XENT_FLEX_ALIGN_CENTER,
       .gap = 8.0f,
   });

   xtk_fonticon_create(txn, xtk_ref_local(row), &(XtkFontIconProps){
       .set = XTK_FONTICON_GLYPH_MASK | XTK_FONTICON_FONTSIZE_MASK,
       .glyph = "CheckMark",
       .fontsize = 16.0f,
   });

   xtk_text_create(txn, xtk_ref_local(row), &(XtkTextProps){
       .set = XTK_TEXT_TEXT_MASK | XTK_TEXT_FONTSIZE_MASK | XTK_TEXT_FONTWEIGHT_MASK,
       .text = "Build passed",
       .fontsize = 16.0f,
       .fontweight = XTK_FONT_SEMI_BOLD,
   });

Common Patterns
---------------

Wrapping, line clamping, and selectable copyable text
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Combine ``textwrap = true``, ``maxlines``, ``trim = XTK_TRIM_WORD_ELLIPSIS``, and ``selectable = true`` for multi-line body paragraphs or copyable diagnostics:

.. code-block:: c

   xtk_text_create(txn, parent, &(XtkTextProps){
       .set = XTK_TEXT_TEXT_MASK | XTK_TEXT_TEXTWRAP_MASK |
              XTK_TEXT_MAXLINES_MASK | XTK_TEXT_TRIM_MASK |
              XTK_TEXT_SELECTABLE_MASK,
       .text = "Long diagnostic message that wraps across up to three lines and can be copied with Ctrl+C.",
       .textwrap = true,
       .maxlines = 3,
       .trim = XTK_TRIM_WORD_ELLIPSIS,
       .selectable = true,
   });

Named glyphs, raw UTF-8 codepoints, and RTL mirroring
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

``xtk_fonticon_create`` accepts either a named Fluent icon (such as ``"Home"``, ``"Forward"``, ``"Heart"``) or a raw UTF-8 codepoint string (such as ``"\xEE\x9C\xAA"`` for ``U+E72A``). Set ``mirrorrtl = true`` on directional icons so they flip automatically inside ``XENT_DIRECTION_RTL`` containers:

.. code-block:: c

   xtk_fonticon_create(txn, parent, &(XtkFontIconProps){
       .set = XTK_FONTICON_GLYPH_MASK | XTK_FONTICON_FONTSIZE_MASK |
              XTK_FONTICON_FG_MASK | XTK_FONTICON_MIRRORRTL_MASK,
       .glyph = "Forward",
       .fontsize = 20.0f,
       .fg = xtk_color_hex(0x0078D4),
       .mirrorrtl = true,
   });

Props & Events
--------------

``xtk_text_create`` accepts ``XtkTextProps`` (``XTK_TEXT_*_MASK``). ``xtk_fonticon_create`` accepts ``XtkFontIconProps`` (``XTK_FONTICON_*_MASK``). Neither control exposes custom events. For shared layout and accessibility fields (such as ``aheading`` and ``alive``), see :doc:`/imperative/transactions_and_events`.

.. list-table::
   :header-rows: 1
   :widths: 32 22 46

   * - Field / Setter
     - Type
     - Description
   * - ``text`` / ``xtk_text_settext``
     - ``char const *``
     - UTF-8 string displayed by ``Text``.
   * - ``glyph`` / ``xtk_fonticon_setglyph``
     - ``char const *``
     - Named Segoe Fluent glyph or UTF-8 codepoint on ``FontIcon``.
   * - ``fontsize`` / ``setfontsize``
     - ``float``
     - Font size in DIPs on ``Text`` or ``FontIcon``.
   * - ``fontweight`` / ``setfontweight``
     - ``XtkFontWeight``
     - ``XTK_FONT_INHERIT``, ``THIN`` (100) .. ``REGULAR`` (400), ``MEDIUM`` (500), ``SEMI_BOLD`` (600), ``BOLD`` (700) .. ``BLACK`` (900).
   * - ``fontfamily`` / ``setfontfamily``
     - ``char const *``
     - Custom font family name (for example ``"Cascadia Code"``).
   * - ``fg`` / ``setfg``
     - ``XtkColor``
     - Explicit foreground color override (defaults to theme text brush when unset).
   * - ``textalign`` / ``xtk_text_settextalign``
     - ``XtkTextAlign``
     - ``XTK_TEXT_LEFT``, ``CENTER``, ``RIGHT``, or ``JUSTIFY``.
   * - ``textwrap`` / ``xtk_text_settextwrap``
     - ``bool``
     - Enables word wrapping across multiple lines.
   * - ``maxlines`` / ``xtk_text_setmaxlines``
     - ``int32_t``
     - Maximum visible lines before trimming (``0`` for unlimited).
   * - ``trim`` / ``xtk_text_settrim``
     - ``XtkTextTrim``
     - ``XTK_TRIM_NONE``, ``CHAR``, ``CHAR_ELLIPSIS``, ``WORD``, ``WORD_ELLIPSIS``, or ``PATH_ELLIPSIS``.
   * - ``selectable`` / ``xtk_text_setselectable``
     - ``bool``
     - Allows pointer drag selection and ``Ctrl+C`` copy on ``Text``.
   * - ``mirrorrtl`` / ``xtk_fonticon_setmirrorrtl``
     - ``bool``
     - Mirrors ``FontIcon`` horizontally when effective flow direction is RTL.
