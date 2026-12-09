Keyboard, Focus & Accessibility
===============================

Every built-in control supports standard Windows keyboard interaction and UI
Automation out of the box. Use the features below when you need custom shortcuts,
focus order adjustments, or screen reader announcements.

Window Accelerators
-------------------

Register window-wide shortcuts (such as ``Ctrl+S`` or ``F5``) on ``FluxWindow``
using a standard Win32 ``ACCEL`` table:

.. code-block:: c

   #include <fluxent/flux_window.h>

   enum { CMD_SAVE = 1, CMD_REFRESH = 2 };

   static void on_accel(void *ctx, uint16_t cmd) {
       FluxApp *app = ctx;
       if (cmd == CMD_SAVE)    flux_app_post(app, xtk_msg(MSG_SAVE));
       if (cmd == CMD_REFRESH) flux_app_post(app, xtk_msg(MSG_REFRESH));
   }

   static const ACCEL kAccels[] = {
       {.fVirt = FCONTROL | FVIRTKEY, .key = 'S',   .cmd = CMD_SAVE},
       {.fVirt = FVIRTKEY,            .key = VK_F5, .cmd = CMD_REFRESH},
   };

   flux_window_setaccelerators(
       flux_app_window(app), kAccels, 2, on_accel, app
   );

Key Events on Controls
----------------------

Focused controls (or the window root when nothing is focused) receive
``KEY_DOWN`` and ``KEY_UP`` events before default control handling runs. Each
event carries an ``XtkKeyCode`` (``A``–``Z``, ``D0``–``D9``, numpad, ``F1``–``F12``,
arrows, ``ENTER``, ``ESCAPE``, punctuation) and ``XtkKeyMod`` flags (``SHIFT``,
``CTRL``, ``ALT``, ``META``, ``REPEAT``).

Consuming ``KEY_DOWN`` suppresses the matching character input (``WM_CHAR``) and
default control behavior—useful for ``Ctrl+Enter`` to send a message inside a
multiline ``TextBox``, or custom arrow-key handling.

Tab Order and Focus Traps
-------------------------

Three properties control how ``Tab`` and ``Shift+Tab`` move through a container
or control:

- **Tab Stop** (``tab_stop``): Set to ``false`` to skip a focusable control when
  tabbing (pointer clicks and programmatic focus still work).
- **Tab Index** (``tab_index``): Orders controls in ascending numeric order
  within their container before unindexed controls.
- **Tab Navigation** (``tab_nav`` / ``XtkTabNav``) on a container:

  - ``XTK_TAB_NAV_LOCAL`` (default): Tab visits each child in order, then leaves
    the container.
  - ``XTK_TAB_NAV_CYCLE``: Tab wraps from the last child back to the first child
    inside the container (handy for toolbars or custom dialogs).
  - ``XTK_TAB_NAV_ONCE``: Tab enters the container once; pressing Tab again jumps
    out to the next control after the container (handy for arrow-navigated
    button strips).

Moving Focus in Code
--------------------

Move keyboard focus to a control handle (or read which control currently holds
focus) on the UI thread:

.. code-block:: c

   #include <fluxent/flux_app.h>

   flux_app_setfocus(app, search_box_ctrl);

   XtkCtrl current = flux_app_focus(app);

If you pass a container or composite control (such as an ``AutoSuggestBox``),
``fluxent`` focuses its first focusable descendant automatically. Focus requests are
applied right after the next layout pass, so you can focus a control created in
the same update.

Alt Access Keys and Screen Readers
----------------------------------

- **Alt KeyTips**: Give any interactive control an ``access_key`` (for example
  ``"S"`` on a *Send* button). Pressing ``Alt`` reveals KeyTip badges, and
  pressing ``Alt+S`` invokes the control.
- **Icon-only controls & landmarks**: Always give icon-only buttons an
  accessibility ``name`` so Windows Narrator announces their purpose, and mark
  major regions with ``landmark`` (``MAIN``, ``NAVIGATION``, ``SEARCH``, ``FORM``)
  or ``live`` (``POLITE``, ``ASSERTIVE``) for status banners.
- **Announcements from code**: Push a spoken screen-reader announcement without
  changing focus via ``flux_app_raisenotification``:

  .. code-block:: c

     flux_app_raisenotification(
         app, status_ctrl,
         FLUX_NOTIFICATION_ACTION_COMPLETED,
         FLUX_NOTIFICATION_MOST_RECENT,
         "3 files exported", "export-done"
     );

Where to Write Per-Element Attributes
-------------------------------------

- **Declarative**: ``xtk_on_keydown``, ``xtk_on_keyup``, ``xtk_tabstop``,
  ``xtk_tabindex``, ``xtk_tabnav``, and ``xtk_automation`` in
  :doc:`/declarative/basics`.
- **Imperative**: ``.tabstop``, ``.tabindex``, ``.tabnav``, ``.aname`` /
  ``.akey`` property masks and ``xtk_*_onkeydown`` / ``onkeyup`` hooks in
  :doc:`/imperative/transactions_and_events`.
