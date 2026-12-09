Hot Reload
==========

During development, Xent can watch your C source files, recompile your view into
a DLL, and swap the live UI in place while keeping your running window and
``Model`` state intact.

How ``--hot=y`` Works
---------------------

In normal builds (``--hot=n``), everything links statically into one ``.exe``.
When you configure Xmake with ``--hot=y``, your project splits into:

1. ``xent_dev.dll`` — A shared development runtime so the host and view DLL talk
   to the same live window and control tree.
2. A thin **host executable** that opens the window and starts the watcher.
3. A **view DLL** (``*_view.dll``) containing your UI code.

You can see a complete setup in ``fluxent``'s built-in galleries:

.. code-block:: powershell

   cd fluxent
   xmake f -p mingw -m release --hot=y
   xmake build -y fluxent_gallery_decl

*(Under MSVC, run* ``xmake f -p windows -a x64 -m release --hot=y`` *. Always
switch back to* ``--hot=n`` *before shipping—see* :doc:`/distribute/release_build` *.)*

Configuring ``FluxHotCfg``
--------------------------

In your host executable, include ``<fluxent/flux_hot.h>`` (located in
``fluxent/dev/include``, excluded from release packages) and fill out
``FluxHotCfg``:

.. code-block:: c

   #include <fluxent/flux_hot.h>

   FluxHotCfg hot = {
       .module      = L"my_app_view.dll",
       .build       = L"xmake build -y my_app_view",
       .watch       = L"src",
       .build_dir   = L".",
       .debounce_ms = 200,
   };

- **Source watching**: When ``.build``, ``.watch``, and ``.build_dir`` are all
  set, saving a file under ``.watch`` runs ``.build`` inside ``.build_dir``
  (cancelling any in-flight build if you save again) and reloads the new DLL on
  success.
- **Binary watching**: Leave ``.build`` and ``.watch`` empty to watch the
  ``.module`` DLL file directly and compile from your editor or terminal.
- **Manual trigger**: Set ``.manual = true`` (or bind a shortcut) and call
  ``flux_hot_reload()`` from any thread whenever you want to reload.

Safety Checks & Module Globals
------------------------------

- **Model compatibility**: Before swapping, Xent checks ``sizeof(Model)``,
  ``alignof(Model)``, and your ``model_version`` number. If you changed ``Model``'s
  struct layout, Xent prints a notice to ``stderr`` (never altering your window
  title or drawing debug overlays on your UI) and keeps the previous module
  running safely until you restart.
- **Static variables**: Each reloaded DLL gets fresh static variables. If your
  view module caches a ``FluxWindow *`` pointer or temporary files, reinitialize
  them in the module's ``on_load(host)`` callback and clean up in ``on_unload()``.

Exporting Your View Module
--------------------------

- **Declarative** (``XTK_HOT_MODULE`` + ``flux_run_hot``): see
  :doc:`/declarative/basics`.
- **Imperative** (``XTK_HOT_PAGE`` + ``flux_hot_page_open``): see
  :doc:`/imperative/basics`.
