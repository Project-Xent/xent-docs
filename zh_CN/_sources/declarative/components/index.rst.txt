Declarative Components
======================

Every built-in control has a typed ``xtk_*`` builder in ``<xtk/xtk.h>`` and a matching ``flux_ctrl_*`` module in ``<fluxent/flux_controls.h>``. Call ``flux_controls_use(&flux_ctrl_*)`` before ``flux_run`` to link only the controls your app uses, or ``flux_controls_all()`` to enable the entire catalog.

Layout
------

.. list-table::
   :header-rows: 1
   :widths: 26 28 46

   * - Component
     - Builders
     - Summary
   * - :doc:`stack_and_card`
     - ``xtk_row``, ``xtk_column``, ``xtk_card``, ``xtk_divider``, ``xtk_spacer``
     - Horizontal and vertical flex stacks, themed card surfaces, dividers, and flexible spacers.
   * - :doc:`scroll`
     - ``xtk_scroll``, ``xtk_scroll_bar``
     - Scrollable viewport container and standalone range scroll bar.
   * - :doc:`expander`
     - ``xtk_expander``
     - Collapsible header strip that reveals a child container when expanded.
   * - :doc:`split_view`
     - ``xtk_splitview``
     - Collapsible side pane alongside main content in inline, compact, or overlay modes.
   * - :doc:`pager`
     - ``xtk_pager``, ``xtk_pips``
     - Numeric/button page switcher and dot-indicator pips pager.

Buttons & Menus
---------------

.. list-table::
   :header-rows: 1
   :widths: 26 28 46

   * - Component
     - Builders
     - Summary
   * - :doc:`button`
     - ``xtk_button``, ``xtk_repeat``
     - Push buttons in standard, accent, subtle, or text styles, plus hold-to-repeat buttons.
   * - :doc:`split_button`
     - ``xtk_split``, ``xtk_togglesplit``
     - Primary action or toggle button paired with a chevron flyout menu of alternatives.
   * - :doc:`command_bar`
     - ``xtk_commandbar``, ``xtk_appbarbutton``, ``xtk_appbartoggle``, ``xtk_appbarsep``
     - Primary command toolbar with automatic or secondary overflow menu.
   * - :doc:`menus_and_flyout`
     - ``xtk_menubar``, ``xtk_dropdown``, ``xtk_menufly``, ``xtk_context_menu``
     - Top-level menu bars, dropdown menus, and container/list context flyouts with icons and separators.
   * - :doc:`hyperlink`
     - ``xtk_link``
     - Styled link button that opens a URL or posts a click message.

Inputs
------

.. list-table::
   :header-rows: 1
   :widths: 26 28 46

   * - Component
     - Builders
     - Summary
   * - :doc:`textbox`
     - ``xtk_textbox``, ``xtk_password``
     - Single-line, auto-growing or scrollable multiline text input, and masked password input.
   * - :doc:`number_box`
     - ``xtk_number``
     - Numeric entry field with optional spin buttons, step increments, and wheel stepping.
   * - :doc:`auto_suggest`
     - ``xtk_suggest``
     - Search and autocomplete text box with live suggestion popup and query button.
   * - :doc:`checkbox`
     - ``xtk_checkbox``
     - Two-state and three-state (indeterminate) check boxes.
   * - :doc:`radio`
     - ``xtk_radio``, ``xtk_radiogroup``
     - Individual radio buttons and multi-column grouped ``RadioButtons`` controls.
   * - :doc:`toggle_switch`
     - ``xtk_switch``
     - Binary on/off switch for immediate settings.
   * - :doc:`combo_box`
     - ``xtk_combo``
     - Drop-down single-item picker with optional editable text entry.
   * - :doc:`slider`
     - ``xtk_slider``
     - Horizontal, vertical, ticked, and dual-thumb range sliders.
   * - :doc:`rating`
     - ``xtk_rating``
     - Interactive star rating strip and read-only fractional rating display.

Date, Time & Color
------------------

.. list-table::
   :header-rows: 1
   :widths: 26 28 46

   * - Component
     - Builders
     - Summary
   * - :doc:`date_picker`
     - ``xtk_date_picker``
     - Locale-ordered date button that opens a three-wheel date picker flyout.
   * - :doc:`time_picker`
     - ``xtk_time_picker``
     - 12-hour or 24-hour time button with configurable minute increments.
   * - :doc:`calendar_view`
     - ``xtk_calendar_view``
     - Month, year, and decade calendar grid with single or multiple date selection.
   * - :doc:`looping_selector`
     - ``xtk_looping_selector``
     - Standalone snapping wheel picker with optional wrap-around looping.
   * - :doc:`color_picker`
     - ``xtk_color_picker``
     - 2D color spectrum, hue/value slider, alpha channel, and RGB/hex text fields.

Lists & Collections
-------------------

.. list-table::
   :header-rows: 1
   :widths: 26 28 46

   * - Component
     - Builders
     - Summary
   * - :doc:`list_view`
     - ``xtk_list``, ``xtk_listbox``, ``xtk_repeater``
     - Virtualized single/multi-select list, bordered list box, sticky group headers, and raw repeater.
   * - :doc:`grid_and_items_view`
     - ``xtk_gridview``, ``xtk_itemsview``
     - Virtualized 2D tile grid with 2D keyboard navigation and flexible flow/stack ``ItemsView``.
   * - :doc:`details_header`
     - ``xtk_colheader``, ``xtk_colheader_scroll``, ``xtk_colitem``
     - Resizable, sortable, reorderable table column header bar with horizontal sync scrolling for ``ListView``.
   * - :doc:`tree_view`
     - ``xtk_tree``
     - Virtualized hierarchical tree with animated expand/collapse and cascading multi-select checkboxes.
   * - :doc:`flip_view`
     - ``xtk_flip``
     - Single-item carousel with hover arrows, wheel/arrow navigation, and horizontal or vertical orientation.
   * - :doc:`pull_to_refresh`
     - ``xtk_refresh``
     - Pull-gesture refresh wrapper around scrollable lists or content.

Navigation & Chrome
-------------------

.. list-table::
   :header-rows: 1
   :widths: 26 28 46

   * - Component
     - Builders
     - Summary
   * - :doc:`navigation_view`
     - ``xtk_nav``, ``xtk_nav_slot``, ``xtk_nav_headertemplate``
     - Top-level app navigation shell with left, compact, minimal, and top overflow modes.
   * - :doc:`tab_view`
     - ``xtk_tabs``
     - Document tab strip with selection, close buttons, add button, and drag-to-reorder.
   * - :doc:`breadcrumb_bar`
     - ``xtk_breadcrumb``
     - Hierarchical path bar that collapses leading segments into an ellipsis overflow menu.
   * - :doc:`selector_bar`
     - ``xtk_selector``
     - Horizontal strip of mutually exclusive icon/text filter pills.
   * - :doc:`frame`
     - ``xtk_frame``, ``xtk_nav_transition``
     - Single-child page container that plays directional WinUI navigation transitions on ``page_key`` changes.
   * - :doc:`title_bar`
     - ``xtk_titlebar``, ``xtk_titlebar_slots``
     - Custom window title bar with icon, subtitle, back/pane buttons, drag caption integration, and header slots.

Dialogs, Media & Status
-----------------------

.. list-table::
   :header-rows: 1
   :widths: 26 28 46

   * - Component
     - Builders
     - Summary
   * - :doc:`content_dialog`
     - ``xtk_dialog``
     - Modal overlay dialog with primary, secondary, and close buttons.
   * - :doc:`teaching_tip`
     - ``xtk_teachtip``
     - Non-modal callout surface with icon, subtitle, action button, and close reason reporting.
   * - :doc:`tooltip`
     - ``xtk_tooltip``
     - Hover and keyboard tooltip wrapper attachable to any element.
   * - :doc:`info_bar`
     - ``xtk_infobar``, ``xtk_badge``
     - Inline status banner across four severities and compact dot/number/icon notification badges.
   * - :doc:`progress`
     - ``xtk_progress``, ``xtk_progressring``
     - Determinate and indeterminate linear progress bars and circular progress rings.
   * - :doc:`text_and_icon`
     - ``xtk_text``, ``xtk_fonticon``
     - DirectWrite text blocks with wrapping/truncation/selection and named or Unicode Fluent glyphs.
   * - :doc:`image`
     - ``xtk_image``
     - Async WIC/SVG/animated GIF/APNG image control with stretch modes and 9-slice scaling.
   * - :doc:`person_picture`
     - ``xtk_avatar``
     - Circular user or group avatar displaying a photo, derived initials, or glyph with an optional badge.
   * - :doc:`shapes_and_canvas`
     - ``xtk_rectangle``, ``xtk_ellipse``, ``xtk_line``, ``xtk_polyline``, ``xtk_polygon``, ``xtk_path``, ``xtk_canvas``
     - WinUI vector shapes with stretch/gradient/dash support and an open ``XentDl`` command-list canvas surface.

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
