Files, Clipboard & Drag-and-Drop
================================

Open native Windows file pickers, read and write clipboard data, and accept
files or text dragged from Explorer and other apps.

File & Folder Dialogs
---------------------

``<fluxent/flux_filedialog.h>`` opens the standard Windows Open, Save, and Pick
Folder dialogs.

Blocking Call (Imperative or Callback)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

``flux_filedialog_show`` blocks until the user picks a path or cancels. It
returns a ``malloc``-allocated UTF-8 string (one path per ``\n`` line when
``multiple`` is ``true``), or ``NULL`` if cancelled:

.. code-block:: c

   #include <fluxent/flux_filedialog.h>
   #include <stdlib.h>

   static const FluxFileFilter kFilters[] = {
       {.name = "Markdown", .spec = "*.md"},
       {.name = "All Files", .spec = "*.*"},
   };

   char *path = flux_filedialog_show(app, &(FluxFileDialogDesc) {
       .kind         = FLUX_FILEDIALOG_OPEN,
       .title        = "Open Document",
       .filters      = kFilters,
       .filter_count = 2,
   });
   if (path) {
       /* Use path... */
       free(path);
   }

Use ``FLUX_FILEDIALOG_SAVE`` (with optional default ``.name`` and ``.ext``) to
save a file, or ``FLUX_FILEDIALOG_FOLDER`` to choose a directory.

Posting a Message (Declarative)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

In a declarative ``update()`` handler, call ``flux_filedialog_post`` to deliver
the chosen path(s) back via ``(char const *) msg.ptr``:

.. code-block:: c

   flux_filedialog_post(
       m->app,
       &(FluxFileDialogDesc) {.kind = FLUX_FILEDIALOG_FOLDER, .title = "Pick Workspace"},
       xtk_msg(MSG_FOLDER_CHOSEN)
   );

Clipboard
---------

``<fluxent/flux_data.h>`` provides quick helpers for UTF-8 text as well as
multi-format ``FluxData`` payloads (text, file lists, RGBA bitmaps, and custom
binary formats).

Copy and Paste Text
~~~~~~~~~~~~~~~~~~~

.. code-block:: c

   #include <fluxent/flux_data.h>
   #include <stdlib.h>
   #include <string.h>

   /* Copy */
   char const *msg = "Hello from Xent";
   flux_clipboard_settext(msg, strlen(msg));

   /* Paste */
   char *pasted = flux_clipboard_text();
   if (pasted) {
       /* Use pasted... */
       free(pasted);
   }

Copy Files or Bitmaps
~~~~~~~~~~~~~~~~~~~~~

.. code-block:: c

   FluxData *data = flux_data_create();
   flux_data_setfiles(data, "C:\\notes\\a.txt\nC:\\notes\\b.txt");
   flux_clipboard_set(data);
   flux_data_destroy(data);

Drag and Drop
-------------

Any container can act as a drop target, a drag source, or both:

- **Accepting drops**: Set the container's drop operation (``XTK_DROP_COPY``,
  ``XTK_DROP_MOVE``, or ``XTK_DROP_LINK``). When the user drops files from
  Explorer or text from another app, the container fires ``DROP_FILES`` (newline-
  separated UTF-8 paths) or ``DROP_TEXT``. While a drag or drop callback is
  running, you can also inspect ``flux_drag_data()`` for custom clipboard
  formats.
- **Starting drags**: Attach ``drag_text`` or newline-separated ``drag_files``
  to a container; dragging it initiates a native Windows drag operation and
  fires ``DRAG_COMPLETED`` when finished.

Where to attach drag-and-drop on UI elements:

- **Declarative**: Wrap an element with ``xtk_dragdrop`` in
  :doc:`/declarative/basics`.
- **Imperative**: Set ``.drop`` / ``.dragtext`` / ``.dragfiles`` and subscribe
  with ``xtk_container_ondropfiles`` / ``ondroptext`` in
  :doc:`/imperative/transactions_and_events`.
