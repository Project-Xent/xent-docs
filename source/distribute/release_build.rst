Building for Release
====================

Before distributing your ``.exe`` to users, switch off development-time hot
reload, hide the console window, and verify OS fallback behavior.

1. Turn Off Hot Reload (``--hot=n``)
------------------------------------

Never distribute ``xent_dev.dll`` or ``*_view.dll`` hot-reload builds. Build in
``release`` mode with ``--hot=n`` (the default):

.. code-block:: powershell

   xmake f -p mingw -m release --hot=n -y
   xmake build -y

``fluxent``, ``xent-kit``, ``xent-core``, and ``cwinrt`` link statically into a
single self-contained ``.exe``, and unregistered controls are stripped out by
the linker.

2. Use the Windows GUI Subsystem
--------------------------------

To prevent a black console window from flashing behind your app when launched
from Explorer:

- Use ``WinMain`` as your entry point (or pass ``/ENTRY:mainCRTStartup`` under
  MSVC if you keep ``main``).
- In Xmake, add ``add_rules("win.sdk.application")`` or set ``set_kind("binary")``
  with ``add_ldflags("-mwindows", {tools = {"clang", "gcc"}})`` (the
  ``fluxent.decl`` and ``fluxent.imp`` templates configure this for you).
- When compiling directly with ``llvm-mingw`` ``clang``, pass ``-mwindows``.

3. Check Target Windows Compatibility
-------------------------------------

- **Minimum OS**: Windows 10 version 1903 (Build 18362) or later, on ``x86_64``
  or ``arm64``.
- **Backdrops**: ``FLUX_BACKDROP_MICA``, ``MICA_ALT``, and ``ACRYLIC`` activate
  on Windows 11 Build 22621+ and fall back cleanly to solid theme colors on
  Windows 10 and high-contrast sessions.
- **Toast notifications**: If your app calls ``flux_toast_show``, have your
  installer (Inno Setup, WiX, MSIX, or NSIS) create a Start Menu shortcut
  carrying the same ``AppUserModelID``.

Next, embed your application icon and high-DPI manifest in
:doc:`icon_and_dpi`.
