Localization & RTL
==================

Xent handles multilingual typography, word breaking for unspaced scripts, and
right-to-left (RTL) layout mirroring across your UI tree.

Language Tags (BCP-47)
----------------------

You can attach a BCP-47 language tag—such as ``"en-US"``, ``"zh-Hans"``,
``"zh-Hant"``, ``"ja"``, ``"ko"``, ``"ar"``, or ``"th"``—to any container or
control. Descendants, attached popups, and tooltips inherit the nearest
ancestor's tag automatically (passing ``NULL`` or ``""`` clears a child's
override so it inherits again).

Setting a language tag affects three things automatically:

1. **Regional glyph variants and line breaking**: Unified Han characters render
   with the right regional letterforms for Simplified Chinese (``zh-Hans``),
   Traditional Chinese (``zh-Hant``), Japanese (``ja``), or Korean (``ko``), and
   follow that language's line-wrap rules.
2. **Word navigation in TextBox**: Pressing ``Ctrl+Left``, ``Ctrl+Right``,
   ``Ctrl+Backspace``, or double-clicking inside a ``TextBox`` segments words
   according to the resolved language—including Chinese, Japanese, and Thai
   sentences that do not put spaces between words.
3. **Screen reader pronunciation**: UI Automation exposes the resolved language
   as the element's ``Culture`` so screen readers switch to the matching voice.

Right-to-Left (RTL) Mirroring
-----------------------------

Setting flow direction to ``XENT_DIRECTION_RTL`` on a container mirrors its
entire subtree:

- Row children, margins, and padding flip horizontally—left padding and left
  margin act as the **start** edge in both LTR and RTL.
- Text switches to RTL reading order, including ``TextBox`` cursor movement,
  selection, and IME candidate window placement.
- ``Left`` and ``Right`` arrow keys swap automatically inside sliders, tabs, and
  menus; directional chevrons and navigation arrows flip to match Windows
  conventions.
- Popups, menus, ``TeachingTip``, and horizontal scrollbars inherit their owner's
  flow direction.
- Setting ``XENT_DIRECTION_RTL`` on your root container also mirrors the window
  overlay layer and custom ``TitleBar`` caption regions.

Mixed-Direction Screens
-----------------------

An app can stay LTR overall while embedding an RTL card (for example, previewing
an Arabic or Hebrew message inside an English workspace), or flip the entire
window to RTL while keeping a code snippet LTR by overriding flow direction on
that child container.

Where to Write It
-----------------

- **Declarative**: Wrap any element with ``xtk_lang(ui, el, "ja")`` (see
  :doc:`/declarative/basics`) and set ``.flow = XENT_DIRECTION_RTL`` on
  ``XtkStackDesc`` (see :doc:`/declarative/layout_and_motion`).
- **Imperative**: Set ``.lang`` on any control's ``Xtk*Props`` and ``.flow`` on
  ``XtkContainerProps`` (see :doc:`/imperative/transactions_and_events`).
