Imperative Components
=====================

Every control in ``<xtk/xtk_controls.h>`` follows the same pattern: register its ``FluxControlModule`` at startup with ``flux_controls_use``, create it inside an ``XtkTxn`` with ``xtk_*_create`` and ``.set`` bitmasks, subscribe to events with ``xtk_*_on*``, and mutate live handles with ``xtk_*_set*``.

Layout
------

- :doc:`stack_and_card` — Flex row/column stacks, themed cards, and horizontal dividers.
- :doc:`scroll` — Scrollable viewports and standalone range scroll bars.
- :doc:`expander` — Collapsible header-and-body disclosure container.
- :doc:`split_view` — Collapsible side pane paired with a main content area in inline or overlay modes.
- :doc:`pager` — Numeric button/combo/number-box pagers and dot-based ``PipsPager``.

Buttons & Menus
---------------

- :doc:`button` — Standard, accent, subtle, and text push buttons, ``ToggleButton``, and ``RepeatButton``.
- :doc:`split_button` — ``DropDownButton``, ``SplitButton``, and ``ToggleSplitButton`` with attached flyout menus.
- :doc:`command_bar` — Primary action toolbar with secondary overflow menu, toggle commands, and separators.
- :doc:`menus_and_flyout` — ``MenuBar``, ``MenuFlyout`` dropdown/context menus, ``MenuItem`` rows and separators, and popup ``Flyout`` surfaces.
- :doc:`hyperlink` — Styled link button that opens a URI or triggers an invoke callback.

Inputs
------

- :doc:`textbox` — Single-line and multiline UTF-8 text inputs and masked ``PasswordBox``.
- :doc:`number_box` — Numeric editor with spin buttons, step increments, and min/max clamping.
- :doc:`auto_suggest` — Search input with live suggestion popup and query submission.
- :doc:`checkbox` — Two-state and three-state checkboxes.
- :doc:`radio` — Individual ``RadioButton`` controls and single-index ``RadioButtons`` groups.
- :doc:`toggle_switch` — Binary on/off switch control.
- :doc:`combo_box` — Drop-down single-item picker with optional free-text editing and submission.
- :doc:`slider` — Horizontal, vertical, tick-snapping, and dual-thumb range sliders.
- :doc:`rating` — Interactive and read-only fractional star rating strip.

Date, Time & Color
------------------

- :doc:`date_picker` — Locale-aware date button backed by a looping-wheel picker flyout.
- :doc:`time_picker` — 12-hour and 24-hour time picker flyout with configurable minute increments.
- :doc:`calendar_view` — Month, year, and decade calendar grid supporting single or multiple date selection.
- :doc:`looping_selector` — Snap-to-item spinning wheel selector with optional wrap-around looping.
- :doc:`color_picker` — HSV/RGB color spectrum, hue/alpha sliders, and channel text inputs.

Lists & Collections
-------------------

- :doc:`list_view` — Virtualized ``ListView`` and bordered ``ListBox`` with ``XTK_EVENT_REALIZE`` slot recycling and sticky group headers.
- :doc:`grid_and_items_view` — Virtualized 2D ``GridView``, ``ItemsView``, and chrome-free ``ItemsRepeater``.
- :doc:`details_header` — Resizable, sortable, reorderable, and horizontally scroll-synchronized table column headers above list rows.
- :doc:`tree_view` — Virtualized hierarchical tree with expand/collapse chevrons and flat-row selection.
- :doc:`flip_view` — Single-page swipe/arrow gallery carousel often paired with ``PipsPager``.
- :doc:`pull_to_refresh` — ``RefreshContainer`` wrapper that triggers a refresh callback when pulled past a threshold.

Navigation & Chrome
-------------------

- :doc:`navigation_view` — App navigation shell with left/top/minimal panes, search and header slots, Back button, and Settings item.
- :doc:`tab_view` — Closable, reorderable document tab strip with an optional add-tab button.
- :doc:`breadcrumb_bar` — Hierarchical path trail that collapses leading segments on narrow widths.
- :doc:`selector_bar` — Horizontal pill-toggle filter bar with icons and labels.
- :doc:`frame` — Single-page host that plays WinUI navigation transitions when its ``page_key`` changes.
- :doc:`title_bar` — Custom window caption bar with icon, title, subtitle, back/pane buttons, drag integration, and header slots.

Dialogs, Media & Status
-----------------------

- :doc:`content_dialog` — Modal overlay dialog with primary, secondary, and close action buttons.
- :doc:`teaching_tip` — Targeted or untargeted callout surface with icon, subtitle, and action button.
- :doc:`tooltip` — Hover and keyboard-focus tooltips via ``.tip`` or standalone ``Tooltip`` nodes.
- :doc:`info_bar` — Inline severity status banners (``InfoBar``) and compact count/dot/icon indicators (``InfoBadge``).
- :doc:`progress` — Determinate and indeterminate ``ProgressBar`` and ``ProgressRing``.
- :doc:`text_and_icon` — DirectWrite ``Text`` paragraphs and Segoe Fluent ``FontIcon`` glyphs.
- :doc:`image` — Async WIC/SVG/GIF/APNG ``Image`` decoding with stretch modes and 9-slice ``NineGrid`` borders.
- :doc:`person_picture` — Circular avatar displaying a photo, initials, group glyph, and status badge.
- :doc:`shapes_and_canvas` — Vector ``Rectangle``, ``Ellipse``, ``Line``, ``Polyline``, ``Polygon``, and SVG ``Path`` shapes plus ``XentDl`` command-list ``Canvas`` surfaces.

.. toctree::
   :hidden:

   stack_and_card
   scroll
   expander
   split_view
   pager
   button
   split_button
   command_bar
   menus_and_flyout
   hyperlink
   textbox
   number_box
   auto_suggest
   checkbox
   radio
   toggle_switch
   combo_box
   slider
   rating
   date_picker
   time_picker
   calendar_view
   looping_selector
   color_picker
   list_view
   grid_and_items_view
   details_header
   tree_view
   flip_view
   pull_to_refresh
   navigation_view
   tab_view
   breadcrumb_bar
   selector_bar
   frame
   title_bar
   content_dialog
   teaching_tip
   tooltip
   info_bar
   progress
   text_and_icon
   image
   person_picture
   shapes_and_canvas
