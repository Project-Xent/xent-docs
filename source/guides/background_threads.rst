Background Threads
==================

UI controls, ``XtkScene``, and ``FluxWindow`` run on the main window thread—never
mutate UI controls directly from a worker thread. When running network calls,
file I/O, or heavy calculations in the background, send results back to the UI
thread with ``FluxApp``'s thread-safe posting functions.

Posting Messages (Declarative Apps)
-----------------------------------

From any worker thread, ``flux_app_post`` enqueues an ``XtkMsg`` and wakes the
event loop so ``update()`` runs on the main thread:

.. code-block:: c

   #include <fluxent/flux_app.h>
   #include <string.h>

   /* Send an integer, float, or bool payload */
   flux_app_post(app, xtk_msg_i(MSG_PROGRESS, 75));

   /* Copy and send a UTF-8 string (safe to free buffer immediately) */
   char const *line = "Download finished";
   flux_app_poststring(app, xtk_msg(MSG_DONE), line, (uint32_t) strlen(line));

Inside ``update(void *model, XtkMsg msg)``, read the copied string from
``(char const *) msg.ptr``.

Running a Callback on the UI Thread (Imperative Apps)
-----------------------------------------------------

Use ``flux_app_invoke`` to schedule a function ``fn(ctx)`` to execute on the
window thread:

.. code-block:: c

   typedef struct JobResult {
       MyApp *ui;
       int    rows_loaded;
   } JobResult;

   static void apply_on_ui(void *arg) {
       JobResult *res = arg;
       /* Safe to open an XtkTxn or call xtk_*_set* here */
       update_status_label(res->ui, res->rows_loaded);
       free(res);
   }

   /* Called from a background thread: */
   JobResult *res = malloc(sizeof(*res));
   *res = (JobResult) {.ui = ui, .rows_loaded = 1200};
   if (!flux_app_invoke(ui->app, apply_on_ui, res)) {
       free(res);
   }

.. note::

   ``flux_app_invoke`` borrows ``ctx`` until ``fn`` runs on the window thread, so
   allocate ``ctx`` on the heap (or keep it alive in shared state) rather than
   passing a worker-thread stack variable.
