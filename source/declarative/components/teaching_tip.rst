TeachingTip
===========

``xtk_teachtip`` displays a non-modal contextual callout with a title, subtitle, optional icon, action and close buttons, and custom body content — register ``flux_controls_use(&flux_ctrl_teachtip)``.

Basic Usage
-----------

.. code-block:: c

   XtkEl *tip = xtk_teachtip(
       ui,
       "Keyboard shortcuts enabled",
       (XtkTeachingTipDesc){
           .open          = m->tip_open,
           .subtitle      = "Press Ctrl+K anywhere to jump to a command.",
           .icon          = "Lightbulb",
           .action_text   = "Got it",
           .action_accent = true,
           .untargeted    = true,
           .on_action     = xtk_msg(MSG_TIP_ACTION),
           .close         = xtk_msg(MSG_TIP_CLOSE),
       },
       xtk_kids()
   );

Common Patterns
---------------

Light-Dismiss Placement and Close Reasons
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When ``.untargeted`` is ``false``, ``TeachingTip`` positions itself relative to its anchor region according to ``.placement`` and ``.tail``. Enable ``.light_dismiss = true`` so clicking outside dismisses the tip automatically. ``.close`` reports an ``XtkTeachingTipCloseReason`` in ``msg.i``:

.. code-block:: c

   // Inside update():
   case MSG_TIP_ACTION:
       m->tip_open = false;
       break;
   case MSG_TIP_CLOSE:
       m->tip_open         = false;
       m->last_close_cause = (XtkTeachingTipCloseReason)msg.i;
       break;

   // Inside view():
   XtkEl *anchored = xtk_teachtip(
       ui,
       "Auto-save is active",
       (XtkTeachingTipDesc){
           .open          = m->tip_open,
           .subtitle      = "Snapshots are written every 30 seconds.",
           .placement     = XTK_TIP_PLACE_BOTTOM,
           .tail          = XTK_TIP_TAIL_VISIBLE,
           .light_dismiss = true,
           .close_text    = "Dismiss",
           .close         = xtk_msg(MSG_TIP_CLOSE),
       },
       xtk_kids()
   );

Descriptor Fields
-----------------

The ``title`` argument to ``xtk_teachtip(ui, title, desc, children)`` sets the callout heading.

.. list-table::
   :header-rows: 1
   :widths: 24 26 50

   * - Field
     - Type
     - Description
   * - ``open``
     - ``bool``
     - Shows the teaching tip while ``true``.
   * - ``subtitle``
     - ``char const *``
     - Supporting body message below ``title``.
   * - ``icon``
     - ``char const *``
     - Optional leading Fluent icon name or UTF-8 glyph.
   * - ``action_text``, ``action_accent``
     - ``char const *``, ``bool``
     - Optional action button label and whether it uses accent styling.
   * - ``close_text``
     - ``char const *``
     - Optional footer close button label (when omitted, a top-right ``X`` close button is shown).
   * - ``placement``
     - ``XtkTeachingTipPlacement``
     - ``XTK_TIP_PLACE_AUTO`` (default), ``TOP``, ``BOTTOM``, ``LEFT``, ``RIGHT``, corner variants, or ``XTK_TIP_PLACE_CENTER``.
   * - ``untargeted``
     - ``bool``
     - Displays the tip without pointing at a target element when ``true``.
   * - ``light_dismiss``
     - ``bool``
     - Closes the tip when clicking outside or pressing ``Escape``.
   * - ``tail``
     - ``int8_t`` (``XtkTeachingTipTail``)
     - ``XTK_TIP_TAIL_AUTO`` (default), ``XTK_TIP_TAIL_VISIBLE``, or ``XTK_TIP_TAIL_COLLAPSED``.
   * - ``placement_margin``
     - ``float``
     - Extra offset in DIPs from the target or window edge.
   * - ``on_action``
     - ``XtkMsg``
     - Posted when the action button is clicked.
   * - ``close``
     - ``XtkMsg``
     - Posted when closed; ``msg.i`` is ``XTK_TIP_CLOSE_BUTTON`` (``0``), ``XTK_TIP_CLOSE_LIGHT_DISMISS`` (``1``), or ``XTK_TIP_CLOSE_PROGRAMMATIC`` (``2``).
