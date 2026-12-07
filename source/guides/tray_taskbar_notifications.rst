Tray, Taskbar & Notifications
=============================

Integrate your app with the Windows notification area (system tray), taskbar
button, and Action Center toast notifications.

System Tray Icon
----------------

``<fluxent/flux_tray.h>`` adds an icon with a tooltip and Win32 popup menu to the
Windows notification area:

.. code-block:: c

   #include <fluxent/flux_tray.h>

   enum { TRAY_SHOW = 100, TRAY_QUIT = 101 };

   static void on_tray_click(void *ctx) {
       FluxApp *app = ctx;
       ShowWindow(flux_app_hwnd(app), SW_RESTORE);
       SetForegroundWindow(flux_app_hwnd(app));
   }

   static void on_tray_cmd(void *ctx, uint32_t cmd) {
       FluxApp *app = ctx;
       if (cmd == TRAY_QUIT) flux_window_close(flux_app_window(app));
   }

   HMENU menu = CreatePopupMenu();
   AppendMenuW(menu, MF_STRING, TRAY_SHOW, L"Open");
   AppendMenuW(menu, MF_STRING, TRAY_QUIT, L"Exit");

   HICON icon = LoadIconW(NULL, IDI_APPLICATION);
   FluxTrayIcon *tray = NULL;
   flux_tray_create(flux_app_window(app), &(FluxTrayDesc) {
       .icon     = icon,
       .tooltip  = L"My App",
       .menu     = menu,
       .activate = on_tray_click,
       .command  = on_tray_cmd,
       .ctx      = app,
   }, &tray);

Call ``flux_tray_update`` to swap the icon or tooltip later, and call
``flux_tray_destroy(tray)`` (plus ``DestroyMenu(menu)``) before closing the app.

Taskbar Progress, Overlay & Thumbnail Buttons
---------------------------------------------

``<fluxent/flux_taskbar.h>`` updates your app's Windows taskbar button:

.. code-block:: c

   #include <fluxent/flux_taskbar.h>

   FluxWindow *win = flux_app_window(app);

   /* Show 45% progress on the taskbar icon */
   flux_taskbar_set_progress(win, FLUX_TASKBAR_PROGRESS_NORMAL, 45, 100);

   /* Clear progress when finished */
   flux_taskbar_set_progress(win, FLUX_TASKBAR_PROGRESS_NONE, 0, 0);

   /* Badging overlay icon (pass NULL to clear) */
   flux_taskbar_set_overlay(win, badge_hicon, L"2 unread messages");

- **Progress states**: ``NONE``, ``INDETERMINATE``, ``NORMAL``, ``PAUSED``
  (yellow), and ``ERROR`` (red).
- **Thumbnail toolbar buttons**: Add up to ``FLUX_TASKBAR_MAX_BUTTONS`` (7)
  media or quick-action buttons to the taskbar hover preview with
  ``flux_taskbar_set_buttons``.

Toast Notifications
-------------------

``<fluxent/flux_toast.h>`` posts a Windows toast notification using standard
toast XML:

.. code-block:: c

   #include <fluxent/flux_toast.h>

   static const wchar_t *kToastXml =
       L"<toast><visual><binding template=\"ToastGeneric\">"
       L"<text>Export Complete</text>"
       L"<text>Saved report.pdf to Documents.</text>"
       L"</binding></visual></toast>";

   flux_toast_show(L"com.example.myapp", kToastXml);

.. important::

   Windows requires desktop apps that send toast notifications to have a Start
   Menu shortcut registered with the exact same ``AppUserModelID`` (such as
   ``L"com.example.myapp"``) in your installer.
