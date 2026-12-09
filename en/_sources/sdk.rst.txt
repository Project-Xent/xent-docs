Precompiled SDK
===============

Every ``fluxent`` release publishes prebuilt static SDK archives for ``llvm-mingw``
so you can compile Xent apps directly with ``clang``, ``pkg-config``, Make, or
CMake without Xmake.

1. Download the SDK Archive
---------------------------

Grab the ``.zip`` matching your target architecture from the `fluxent Releases
<https://github.com/Project-Xent/fluxent/releases>`__ page:

- x64 Windows: ``xent-0.4.3-x86_64-windows-gnu.zip``
- ARM64 Windows: ``xent-0.4.3-arm64-windows-gnu.zip``

Extract it anywhere on disk (for example ``C:\xent-sdk``). Inside you will find:

.. code-block:: text

   xent-0.4.3-x86_64-windows-gnu/
     include/
       xent/
       xtk/
       fluxent/
     lib/
       libxent.a
       libcoremessaging.a
       libuiautomationcore.a
       libruntimeobject.a
       pkgconfig/
         xent.pc
     LICENSE

``libxent.a`` bundles ``fluxent``, ``xent-kit``, ``xent-core``, and the required
``cwinrt`` runtime libraries into one archive.

2. Compile with ``pkg-config``
------------------------------

If you have ``pkg-config`` (or ``pkgconf``) installed, point ``PKG_CONFIG_PATH``
at ``lib/pkgconfig`` and pass ``--static``:

.. code-block:: powershell

   $env:PKG_CONFIG_PATH = "C:\xent-sdk\lib\pkgconfig"
   $flags = (pkg-config --static --cflags --libs xent) -split '\s+'
   x86_64-w64-mingw32-clang -std=c23 -O2 -mwindows main.c @flags -o app.exe

3. Compile Directly with ``clang``
----------------------------------

Without ``pkg-config``, pass the include path, ``libxent.a``, and the Windows
system libraries directly:

.. code-block:: powershell

   x86_64-w64-mingw32-clang -std=c23 -O2 -mwindows main.c `
     -IC:\xent-sdk\include -LC:\xent-sdk\lib -lxent `
     -luser32 -lgdi32 -ldcomp -ld2d1 -ld3d11 -ldxgi -ldwrite -ldwmapi `
     -lole32 -loleaut32 -luuid -luxtheme -limm32 -ladvapi32 -lshell32 `
     -lcoremessaging -luiautomationcore -lruntimeobject -lwindowscodecs `
     -o app.exe

*(Drop* ``-mwindows`` *during development if you want* ``stderr`` *output in a
terminal.)*

4. Use from CMake
-----------------

.. code-block:: cmake

   cmake_minimum_required(VERSION 3.25)
   project(hello C)

   set(CMAKE_C_STANDARD 23)
   set(XENT_SDK "C:/xent-sdk" CACHE PATH "Path to extracted Xent SDK")

   add_executable(hello WIN32 src/main.c)
   target_include_directories(hello PRIVATE "${XENT_SDK}/include")
   target_link_directories(hello PRIVATE "${XENT_SDK}/lib")
   target_link_libraries(hello PRIVATE
     xent
     user32 gdi32 dcomp d2d1 d3d11 dxgi dwrite dwmapi
     ole32 oleaut32 uuid uxtheme imm32 advapi32 shell32
     coremessaging uiautomationcore runtimeobject windowscodecs
   )

.. note::

   The release SDK is built for shipping static binaries. If you want
   :doc:`guides/hot_reload` during development, use an Xmake checkout where
   ``--hot=y`` builds the shared ``xent_dev.dll`` runtime.
