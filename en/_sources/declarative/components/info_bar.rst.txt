InfoBar & InfoBadge
===================

Display inline status banners across four severity levels with ``xtk_infobar`` (register ``flux_controls_use(&flux_ctrl_infobar)``) and compact notification dots, counters, or icon pills with ``xtk_badge`` (register ``flux_controls_use(&flux_ctrl_badge)``).

Basic Usage
-----------

.. code-block:: c

   XtkEl *banner = m->show_warning
       ? xtk_infobar(
             ui,
             "Update required",
             "Restart the application to finish applying security patches.",
             (XtkInfoBarDesc){
                 .severity = XTK_INFOBAR_WARNING,
                 .closable = true,
                 .close    = xtk_msg(MSG_DISMISS_WARNING),
             }
         )
       : NULL;

Common Patterns
---------------

Severity Levels on ``xtk_infobar``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

``XtkInfoBarDesc.severity`` chooses the status icon and semantic background tint (``XTK_INFOBAR_INFORMATIONAL``, ``XTK_INFOBAR_SUCCESS``, ``XTK_INFOBAR_WARNING``, ``XTK_INFOBAR_ERROR``). When ``.closable = true``, clicking the close button posts ``.close`` so ``update()`` can hide the bar in ``Model``:

.. code-block:: c

   XtkEl *saved = xtk_infobar(
       ui,
       "Saved",
       "All workspace settings are up to date.",
       (XtkInfoBarDesc){.severity = XTK_INFOBAR_SUCCESS}
   );

Dot, Numeric, and Icon Badges (``xtk_badge``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

``xtk_badge`` supports three compact indicator modes via ``XtkBadgeMode``:

.. code-block:: c

   XtkEl *badges = xtk_row(
       ui,
       (XtkStackDesc){.gap = 16, .align = XENT_FLEX_ALIGN_CENTER},
       xtk_kids(
           xtk_badge(ui, (XtkBadgeDesc){.mode = XTK_BADGE_DOT}),
           xtk_badge(ui, (XtkBadgeDesc){.mode = XTK_BADGE_NUMBER, .value = m->unread_count}),
           xtk_badge(ui, (XtkBadgeDesc){.mode = XTK_BADGE_ICON,   .icon  = "Mail"})
       )
   );

Descriptor Fields
-----------------

``XtkInfoBarDesc`` (``xtk_infobar(ui, title, message, desc)``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 20 26 54

   * - Field
     - Type
     - Description
   * - ``severity``
     - ``XtkInfoBarSeverity``
     - ``XTK_INFOBAR_INFORMATIONAL`` (default), ``XTK_INFOBAR_SUCCESS``, ``XTK_INFOBAR_WARNING``, or ``XTK_INFOBAR_ERROR``.
   * - ``closable``
     - ``bool``
     - Shows the trailing close button when ``true``.
   * - ``close``
     - ``XtkMsg``
     - Posted when the close button is activated.

*(Note: ``xtk_infobar`` copies its ``message`` parameter directly into ``desc.message``.)*

``XtkBadgeDesc`` (``xtk_badge(ui, desc)``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 20 26 54

   * - Field
     - Type
     - Description
   * - ``mode``
     - ``XtkBadgeMode``
     - ``XTK_BADGE_DOT`` (default), ``XTK_BADGE_NUMBER``, or ``XTK_BADGE_ICON``.
   * - ``value``
     - ``int32_t``
     - Integer count displayed in ``XTK_BADGE_NUMBER`` mode.
   * - ``icon``
     - ``char const *``
     - Fluent icon name or UTF-8 glyph displayed in ``XTK_BADGE_ICON`` mode.
