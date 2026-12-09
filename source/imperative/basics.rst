Imperative Basics
=================

The imperative C API builds and mutates retained native controls directly through ``XtkScene`` and ``XtkTxn``. Include ``<fluxent/fluxent.h>``, ``<fluxent/flux_app.h>``, ``<fluxent/flux_host.h>``, and ``<xtk/xtk_controls.h>``.

App, Host & Scene Lifecycle
---------------------------

An imperative ``fluxent`` application connects three objects:

1. **Control modules** — Register only the controls your binary uses with ``flux_controls_use(&flux_ctrl_*)`` (or call ``flux_controls_all()`` while prototyping). Composite modules pull in their required sub-controls automatically. Exclude unused modules to keep your executable small.
2. ``FluxApp`` — Owns the native Win32 window, Direct2D/DirectWrite/DirectComposition swap chain, input router, and message loop. Create it with ``flux_app_create`` and start the event loop with ``flux_app_run``.
3. ``XtkHost`` **and** ``XtkScene`` — ``flux_app_attachhost(app)`` creates and binds a retained host to the window. ``xtk_scene_fromhost(host)`` returns the ``XtkScene`` value used by every transaction and property setter.

On shutdown, clear any ``flux_app_onframe`` callback, destroy the host with ``flux_host_destroy``, and destroy the app with ``flux_app_destroy``.

Complete Counter Example
------------------------

.. code-block:: c

   #include <fluxent/fluxent.h>
   #include <fluxent/flux_app.h>
   #include <fluxent/flux_host.h>
   #include <xtk/xtk_controls.h>

   #include <stdio.h>

   typedef struct Counter {
       FluxApp *app;
       XtkScene scene;
       XtkCtrl  label;
       int      count;
       bool     dirty;
   } Counter;

   static XtkCtrl resolve_ctrl(XtkBatchResult const *res, XtkLocalId local) {
       if (!res || local == XTK_LOCAL_INVALID) return XTK_CTRL_INVALID;
       for (uint32_t i = 0; i < res->control_count; i++) {
           if (res->controls[i].local == local) return res->controls[i].control;
       }
       return XTK_CTRL_INVALID;
   }

   static uint32_t set_count(Counter *c, int next) {
       c->count = next;
       c->dirty = true;
       flux_app_redraw(c->app);
       return XTK_EVENT_HANDLED;
   }

   static uint32_t on_dec(void *arg, XtkEvent const *e) {
       (void)e;
       Counter *c = (Counter *)arg;
       return set_count(c, c->count - 1);
   }

   static uint32_t on_inc(void *arg, XtkEvent const *e) {
       (void)e;
       Counter *c = (Counter *)arg;
       return set_count(c, c->count + 1);
   }

   static uint32_t on_reset(void *arg, XtkEvent const *e) {
       (void)e;
       return set_count((Counter *)arg, 0);
   }

   static void on_frame(void *arg) {
       Counter *c = (Counter *)arg;
       if (!c->dirty) return;
       c->dirty = false;

       char buf[32];
       int  len = snprintf(buf, sizeof(buf), "Value: %d", c->count);
       xtk_text_settext(&c->scene, c->label, buf, (uint32_t)len, (XtkChangeStamp){0});
   }

   static bool build_ui(Counter *c) {
       XtkTxn txn;
       if (!xtk_txn_begin(&c->scene, &txn)) return false;

       XtkNodeRef root = xtk_ref_existing(xtk_scene_root(&c->scene));
       XtkNodeRef col  = xtk_ref_local(xtk_container_create(
           &txn, root,
           &(XtkContainerProps){
               .set   = XTK_CONTAINER_DIR_MASK | XTK_CONTAINER_GROW_MASK | XTK_CONTAINER_ITEMS_MASK
                      | XTK_CONTAINER_GAP_MASK | XTK_CONTAINER_PL_MASK | XTK_CONTAINER_PT_MASK
                      | XTK_CONTAINER_PR_MASK | XTK_CONTAINER_PB_MASK,
               .dir   = XTK_STACK_COLUMN,
               .grow  = 1.0f,
               .items = XENT_FLEX_ALIGN_START,
               .gap   = 16.0f,
               .pl    = 32.0f,
               .pt    = 32.0f,
               .pr    = 32.0f,
               .pb    = 32.0f,
           }));

       xtk_text_create(
           &txn, col,
           &(XtkTextProps){
               .set        = XTK_TEXT_TEXT_MASK | XTK_TEXT_FONTSIZE_MASK | XTK_TEXT_FONTWEIGHT_MASK,
               .text       = "Counter",
               .fontsize   = 28.0f,
               .fontweight = XTK_FONT_SEMI_BOLD,
           });

       XtkLocalId label = xtk_text_create(
           &txn, col,
           &(XtkTextProps){
               .set      = XTK_TEXT_TEXT_MASK | XTK_TEXT_FONTSIZE_MASK,
               .text     = "Value: 0",
               .fontsize = 20.0f,
           });

       XtkNodeRef row = xtk_ref_local(xtk_container_create(
           &txn, col,
           &(XtkContainerProps){
               .set   = XTK_CONTAINER_DIR_MASK | XTK_CONTAINER_ITEMS_MASK | XTK_CONTAINER_GAP_MASK,
               .dir   = XTK_STACK_ROW,
               .items = XENT_FLEX_ALIGN_CENTER,
               .gap   = 8.0f,
           }));

       XtkLocalId dec = xtk_button_create(
           &txn, row,
           &(XtkButtonProps){.set = XTK_BUTTON_TEXT_MASK | XTK_BUTTON_W_MASK, .text = "-", .w = 48.0f});
       xtk_button_oninvoke(&txn, xtk_ref_local(dec), on_dec, c);

       XtkLocalId inc = xtk_button_create(
           &txn, row,
           &(XtkButtonProps){
               .set   = XTK_BUTTON_TEXT_MASK | XTK_BUTTON_W_MASK | XTK_BUTTON_STYLE_MASK,
               .text  = "+",
               .w     = 48.0f,
               .style = XTK_BUTTON_ACCENT,
           });
       xtk_button_oninvoke(&txn, xtk_ref_local(inc), on_inc, c);

       XtkLocalId rst = xtk_button_create(
           &txn, row,
           &(XtkButtonProps){
               .set   = XTK_BUTTON_TEXT_MASK | XTK_BUTTON_STYLE_MASK,
               .text  = "Reset",
               .style = XTK_BUTTON_SUBTLE,
           });
       xtk_button_oninvoke(&txn, xtk_ref_local(rst), on_reset, c);

       XtkBatchResult *result = xtk_txn_commit(&txn, NULL);
       if (!result) return false;
       c->label = resolve_ctrl(result, label);
       xtk_batchresult_destroy(result);
       return c->label != XTK_CTRL_INVALID;
   }

   int WINAPI WinMain(HINSTANCE hInst, HINSTANCE hPrev, LPSTR cmdLine, int showCmd) {
       (void)hInst;
       (void)hPrev;
       (void)cmdLine;
       (void)showCmd;

       flux_controls_use(&flux_ctrl_container);
       flux_controls_use(&flux_ctrl_text);
       flux_controls_use(&flux_ctrl_button);

       Counter c = {.label = XTK_CTRL_INVALID};
       c.app = flux_app_create(&(FluxAppCfg){
           .title    = L"Counter",
           .width    = 480,
           .height   = 320,
           .backdrop = FLUX_BACKDROP_MICA,
       });
       if (!c.app) return 1;

       XtkHost *host = flux_app_attachhost(c.app);
       int      rc   = 1;
       if (host) {
           c.scene = xtk_scene_fromhost(host);
           flux_app_onframe(c.app, on_frame, &c);
           if (build_ui(&c)) rc = flux_app_run(c.app);
           flux_app_onframe(c.app, NULL, NULL);
           flux_host_destroy(host);
       }
       flux_app_destroy(c.app);
       return rc;
   }

Resolving ``XtkLocalId`` into ``XtkCtrl`` Handles
-------------------------------------------------

Inside a transaction, ``xtk_*_create`` does not touch the live control tree yet. Instead, it appends a create operation and returns a temporary ``XtkLocalId`` token valid only inside that ``XtkTxn``:

- While the transaction is still open, wrap the token with ``xtk_ref_local(id)`` to attach child controls or subscribe to events on the pending control.
- When ``xtk_txn_commit`` succeeds, it returns an ``XtkBatchResult *`` mapping every ``XtkLocalId`` to its permanent ``XtkCtrl`` handle (``result->controls``) and every ``XtkSubRef`` subscription token to its ``XtkSubId`` (``result->subscriptions``).
- Extract the ``XtkCtrl`` handles you need to mutate later, then free the result immediately with ``xtk_batchresult_destroy(result)``. Controls you never update again (such as static labels or layout wrappers) do not need to be saved.

.. code-block:: c

   XtkBatchResult *result = xtk_txn_commit(&txn, NULL);
   if (!result) return false;

   for (uint32_t i = 0; i < result->control_count; i++) {
       if (result->controls[i].local == label_local) {
           state->label_ctrl = result->controls[i].control;
       }
   }
   for (uint32_t i = 0; i < result->subscription_count; i++) {
       if (result->subscriptions[i].token == sub_ref) {
           state->sub_id = result->subscriptions[i].id;
       }
   }
   xtk_batchresult_destroy(result);

Once you have a live ``XtkCtrl``, update individual properties with typed setters like ``xtk_text_settext`` or ``xtk_button_setenabled``, or pass ``xtk_ref_existing(ctrl)`` inside a later ``XtkTxn`` to group multiple edits into one commit.

Coalescing Updates per Frame
----------------------------

Input callbacks (mouse drags, text edits, scroll wheel ticks, or queued worker-thread messages) can fire multiple times before the next display vsync. Updating controls immediately inside every callback can repeat formatting and layout work unnecessarily.

Use ``flux_app_onframe`` and ``flux_app_redraw`` to coalesce updates once per frame:

1. Register a frame callback once during startup with ``flux_app_onframe(app, on_frame, &state)``. ``FluxApp`` borrows ``&state`` until you clear the callback or destroy the app.
2. In your ``XtkEventFn`` callbacks, update your C structs, set a dirty flag (or push a pending message), and call ``flux_app_redraw(app)``.
3. Before rendering the next frame, ``FluxApp`` invokes ``on_frame(&state)`` on the window thread. Flush all pending property writes there in one pass (either with typed ``xtk_*_set*`` setters or a single ``XtkTxn``).

Imperative Page Hot Reload
--------------------------

During development, you can split imperative pages into a reloadable DLL so editing page layout or callbacks updates the running window without losing application state.

In the page DLL, implement three lifecycle callbacks and export the module descriptor with ``XTK_HOT_PAGE`` from ``<xtk/xtk_hot.h>``:

- ``page_build(scene, txn, slot, model, out_page)`` — Allocates per-page state (such as callback context structs and ``XtkLocalId`` slots), builds controls under ``slot`` inside ``txn``, and stores the page pointer in ``*out_page``. Do not subscribe to events on controls outside the subtree created under ``slot``.
- ``page_adopt(page, result)`` — Runs after ``txn`` commits; resolves ``XtkLocalId`` tokens from ``result`` into live ``XtkCtrl`` handles.
- ``page_release(page)`` — Frees the per-page allocations created in ``page_build`` after the old page's controls are dropped or if a build fails.

.. code-block:: c

   // page_module.c (compiled into app_page.dll)
   #include "app_state.h"
   #include <xtk/xtk_controls.h>
   #include <xtk/xtk_hot.h>
   #include <stdlib.h>

   typedef struct PageCtx {
       AppState  *app;
       XtkLocalId label_local;
   } PageCtx;

   static bool page_build(XtkScene *scene, XtkTxn *txn, XtkNodeRef slot, void *model, void **out_page) {
       (void)scene;
       PageCtx *p = (PageCtx *)calloc(1, sizeof(*p));
       if (!p) return false;
       p->app   = (AppState *)model;
       *out_page = p;

       p->label_local = xtk_text_create(
           txn, slot,
           &(XtkTextProps){.set = XTK_TEXT_TEXT_MASK, .text = "Hot-reloaded imperative page"});
       return p->label_local != XTK_LOCAL_INVALID;
   }

   static void page_adopt(void *page, XtkBatchResult const *result) {
       PageCtx *p = (PageCtx *)page;
       for (uint32_t i = 0; i < result->control_count; i++) {
           if (result->controls[i].local == p->label_local) {
               p->app->live_label = result->controls[i].control;
           }
       }
   }

   static void page_release(void *page) {
       free(page);
   }

   XTK_HOT_PAGE(AppState, 1u, 0u, page_build, page_adopt, page_release)

In the host executable, include ``<fluxent/flux_hot.h>`` (available when linking ``xent_dev``) and manage the hot session around a persistent container or ``Frame`` slot:

.. code-block:: c

   // host.c (compiled with --hot=y)
   #include <fluxent/flux_hot.h>

   FluxHotCfg hot_cfg = {
       .module    = L"app_page.dll",
       .watch     = L"C:/path/to/project/src",
       .build_dir = L"C:/path/to/project",
       .build     = L"xmake build -y app_page",
   };
   FluxHot *hot = flux_hot_page_open(app, &scene, page_slot_ctrl, &hot_cfg, &state);

   // Force a page rebuild when navigating between pages in the host:
   flux_hot_page_rebuild(hot);

   // Clean up before flux_host_destroy:
   flux_hot_page_close(hot);

When a source file under ``watch`` changes, the loader rebuilds ``module``, drops only the root controls previously created directly under ``slot``, runs the new ``page_build`` + ``page_adopt``, and calls ``page_release`` on the previous page instance. See :doc:`/guides/hot_reload` for configuring ``--hot=y`` targets in ``xmake.lua`` and linking ``xent_dev``.
