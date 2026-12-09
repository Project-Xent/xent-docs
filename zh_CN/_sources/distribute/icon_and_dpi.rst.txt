App Icon & High-DPI
===================

``fluxent`` draws in device-independent pixels (DIPs). Embedding a Windows
``PerMonitorV2`` manifest ensures crisp text and sharp 1-pixel borders on 125%,
150%, and 200% displays—even when dragging windows between monitors with
different scale factors.

1. Create ``app.manifest``
--------------------------

Save the following XML as ``app.manifest`` in your project:

.. code-block:: xml

   <?xml version="1.0" encoding="UTF-8" standalone="yes"?>
   <assembly xmlns="urn:schemas-microsoft-com:asm.v1" manifestVersion="1.0">
     <application xmlns="urn:schemas-microsoft-com:asm.v3">
       <windowsSettings>
         <dpiAwareness xmlns="http://schemas.microsoft.com/SMI/2016/WindowsSettings">PerMonitorV2</dpiAwareness>
       </windowsSettings>
     </application>
   </assembly>

.. warning::

   Without ``PerMonitorV2`` in the executable manifest, Windows stretches the
   window as a bitmap on high-DPI monitors, making text blurry and shifting UI
   Automation screen-reader bounds.

2. Add ``app.rc`` with Your Icon
--------------------------------

Create a Windows resource script ``app.rc`` next to ``app.manifest`` referencing
both the manifest and your multi-size ``app.ico`` file:

.. code-block:: text

   1 24 "app.manifest"
   101 ICON "app.ico"

*(Include 16×16, 24×24, 32×32, 48×48, and 256×256 PNG-compressed frames inside*
``app.ico`` *so Explorer, the title bar, Alt+Tab, and the taskbar all pick a
sharp icon.)*

3. Compile the Resource into Your Executable
--------------------------------------------

With Xmake
~~~~~~~~~~

Add ``app.rc`` directly to ``add_files`` in ``xmake.lua``:

.. code-block:: lua

   target("my_app")
       set_kind("binary")
       add_files("src/*.c", "app.rc")

With ``llvm-mingw`` on the Command Line
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Compile ``app.rc`` to an object file with ``llvm-windres`` (or
``x86_64-w64-mingw32-windres``) and link ``app_res.o`` alongside your C files:

.. code-block:: powershell

   x86_64-w64-mingw32-windres app.rc -O coff -o app_res.o
   x86_64-w64-mingw32-clang -std=c23 -O2 -mwindows src/main.c app_res.o ... -o my_app.exe
