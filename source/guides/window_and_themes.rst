Window & Themes
===============

Configure your window's title, initial size, theme mode, and background material
at startup through ``FluxAppCfg``, or change them at runtime through
``FluxWindow`` and ``FluxTheme``.

Startup Configuration
---------------------

.. code-block:: c

   #include <fluxent/flux_app.h>

   FluxAppCfg cfg = {
       .title    = L"Notes",
       .width    = 1024,
       .height   = 700,
       .theme    = FLUX_THEME_SYSTEM,
       .backdrop = FLUX_BACKDROP_MICA,
   };

- **Theme modes** (``FluxThemeMode``): ``FLUX_THEME_SYSTEM`` (follows Windows),
  ``FLUX_THEME_LIGHT``, or ``FLUX_THEME_DARK``.
- **Backdrops** (``FluxBackdropType``): ``FLUX_BACKDROP_NONE`` (solid theme
  background), ``FLUX_BACKDROP_MICA``, ``FLUX_BACKDROP_MICA_ALT``, or
  ``FLUX_BACKDROP_ACRYLIC``.

.. note::

   Mica and Acrylic require Windows 11 Build 22621 or newer. On Windows 10—or
   when a Windows contrast theme is active—``fluxent`` falls back to a solid theme
   background automatically.

Accessing ``FluxApp`` and ``FluxWindow``
----------------------------------------

In imperative apps you already hold ``FluxApp *`` from ``flux_app_create``. In
declarative apps, save ``FluxApp *`` inside ``cfg.on_start``:

.. code-block:: c

   static void on_start(FluxApp *app, void *user) {
       Model *m = user;
       m->app   = app;
   }

From ``FluxApp *`` you can grab the window handle, size, DPI, or close the
window:

.. code-block:: c

   #include <fluxent/flux_window.h>

   FluxWindow *win  = flux_app_window(app);
   HWND        hwnd = flux_app_hwnd(app);
   FluxSize    sz   = flux_window_size(win);

   flux_window_settitle(win, L"Notes — Unsaved");
   flux_window_close(win);

Switching Theme and Backdrop at Runtime
---------------------------------------

Change between Light, Dark, and System themes on the fly:

.. code-block:: c

   #include <fluxent/flux_theme.h>

   FluxTheme *theme = flux_app_theme(app);
   flux_theme_setmode(theme, FLUX_THEME_DARK);

Switch the window material without recreating the window:

.. code-block:: c

   flux_window_setbackdrop(flux_app_window(app), FLUX_BACKDROP_MICA_ALT);

Testing High-Contrast Mode
--------------------------

When a user turns on a Windows contrast theme in Settings, controls switch to
the system contrast palette and disable translucent backdrops. To test high
contrast locally without changing your OS theme, set ``FLUX_HIGH_CONTRAST=1``
before launching your app:

.. code-block:: powershell

   $env:FLUX_HIGH_CONTRAST = "1"
   .\build\mingw\x86_64\release\my_app.exe

Custom TitleBar
---------------

To replace the standard Win32 caption bar with an integrated Fluent title bar
(including back button, icon, search slot, and native minimize/maximize/close
buttons), add a ``TitleBar`` control to your UI:

- **Declarative**: :doc:`/declarative/components/title_bar`
- **Imperative**: :doc:`/imperative/components/title_bar`
