========
Info Bar
========

``xtk_infobar_create`` displays an inline status banner with severity coloring, title, message, and an optional dismiss button, while ``xtk_badge_create`` renders a compact dot, numeric count, or glyph badge. Register ``flux_controls_use(&flux_ctrl_infobar)`` or ``flux_controls_use(&flux_ctrl_badge)``.

Basic Usage
-----------

.. code-block:: c

   static uint32_t on_banner_closed(void *user, XtkEvent const *e) {
       (void)e;
       BannerCtx *ctx = user;
       XtkTxn txn;
       xtk_txn_begin(&ctx->scene, &txn);
       xtk_txn_drop(&txn, xtk_ref_existing(ctx->banner_ctrl));
       xtk_batchresult_destroy(xtk_txn_commit(&txn, NULL));
       ctx->banner_ctrl = XTK_CTRL_INVALID;
       return XTK_EVENT_HANDLED;
   }

   XtkLocalId bar = xtk_infobar_create(txn, parent, &(XtkInfoBarProps){
       .set = XTK_INFOBAR_SEVERITY_MASK | XTK_INFOBAR_TEXT_MASK |
              XTK_INFOBAR_MESSAGE_MASK | XTK_INFOBAR_CLOSABLE_MASK,
       .severity = XTK_INFOBAR_WARNING,
       .text = "Degraded connection",
       .message = "Retrying sync in 10 seconds.",
       .closable = true,
   });
   xtk_infobar_onclose(txn, xtk_ref_local(bar), on_banner_closed, ctx);

Common Patterns
---------------

Switching banner severity live
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Update an existing ``InfoBar`` in place as an operation transitions from informational to success or error:

.. code-block:: c

   xtk_infobar_setseverity(scene, bar_ctrl, XTK_INFOBAR_SUCCESS, (XtkChangeStamp){0});
   xtk_infobar_settext(scene, bar_ctrl, "Connected", 0, (XtkChangeStamp){0});
   xtk_infobar_setmessage(scene, bar_ctrl, "All changes synced.", 0, (XtkChangeStamp){0});

InfoBadge counts, dots, and icons
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Use ``xtk_badge_create`` next to headings, navigation labels, or toolbar buttons to display unread counts (``XTK_BADGE_NUMBER``), attention dots (``XTK_BADGE_DOT``), or status glyphs (``XTK_BADGE_ICON``):

.. code-block:: c

   // Numeric unread count
   XtkLocalId unread = xtk_badge_create(txn, parent, &(XtkBadgeProps){
       .set = XTK_BADGE_BADGEMODE_MASK | XTK_BADGE_VALUE_MASK,
       .badgemode = XTK_BADGE_NUMBER,
       .value = 12,
   });

   // Icon status badge
   xtk_badge_create(txn, parent, &(XtkBadgeProps){
       .set = XTK_BADGE_BADGEMODE_MASK | XTK_BADGE_ICON_MASK,
       .badgemode = XTK_BADGE_ICON,
       .icon = "Accept",
   });

Props & Events
--------------

``xtk_infobar_create`` accepts ``XtkInfoBarProps`` (``XTK_INFOBAR_*_MASK``). ``xtk_badge_create`` accepts ``XtkBadgeProps`` (``XTK_BADGE_*_MASK``). For shared layout and accessibility fields, see :doc:`/imperative/transactions_and_events`.

.. list-table::
   :header-rows: 1
   :widths: 34 22 44

   * - Field / Setter
     - Type
     - Description
   * - ``severity`` / ``xtk_infobar_setseverity``
     - ``XtkInfoBarSeverity``
     - ``XTK_INFOBAR_INFORMATIONAL``, ``SUCCESS``, ``WARNING``, or ``ERROR``.
   * - ``text`` / ``xtk_infobar_settext``
     - ``char const *``
     - Bold banner title on ``InfoBar``.
   * - ``message`` / ``xtk_infobar_setmessage``
     - ``char const *``
     - Secondary message text on ``InfoBar``.
   * - ``closable`` / ``xtk_infobar_setclosable``
     - ``bool``
     - Shows or hides the trailing ``x`` dismiss button on ``InfoBar``.
   * - ``badgemode`` / ``xtk_badge_setbadgemode``
     - ``XtkBadgeMode``
     - ``XTK_BADGE_DOT``, ``XTK_BADGE_NUMBER``, or ``XTK_BADGE_ICON`` on ``InfoBadge``.
   * - ``value`` / ``xtk_badge_setvalue``
     - ``int32_t``
     - Integer count displayed when ``badgemode == XTK_BADGE_NUMBER``.
   * - ``icon`` / ``xtk_badge_seticon``
     - ``char const *``
     - Named glyph displayed when ``badgemode == XTK_BADGE_ICON``.

.. list-table::
   :header-rows: 1
   :widths: 34 22 44

   * - Event Hook
     - Payload
     - Description
   * - ``xtk_infobar_onclose``
     - ``I32`` (``u.i32``)
     - Fires when the user clicks the ``InfoBar`` close button.
