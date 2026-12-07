Declarative Basics
==================

Xent's declarative API builds native desktop interfaces from three pieces: a plain C struct for state (``Model``), a function that applies events to that state (``update``), and a function that describes the current UI from that state (``view``).

Include ``<fluxent/fluxent.h>`` (which pulls in ``<xtk/xtk.h>``), register the control modules your app uses, and pass your model and functions to ``flux_run``.

A Minimal Counter
-----------------

.. code-block:: c

   #include <fluxent/fluxent.h>
   #include <math.h>

   enum {
       MSG_INC = 1,
       MSG_DEC,
       MSG_RESET,
   };

   typedef struct Model {
       int count;
   } Model;

   static void update(void *model, XtkMsg msg) {
       Model *m = model;
       switch (msg.tag) {
       case MSG_INC:   m->count++; break;
       case MSG_DEC:   m->count--; break;
       case MSG_RESET: m->count = 0; break;
       default:        break;
       }
   }

   static XtkEl *view(XtkUi *ui, void *model) {
       Model const *m = model;
       return xtk_column(
           ui,
           (XtkStackDesc){.gap = 16, .padding = {32, 32, 32, 32}},
           xtk_kids(
               xtk_text(ui, "Counter", (XtkTextDesc){.size = 28, .weight = XTK_FONT_SEMI_BOLD}),
               xtk_text(ui, xtk_fmt(ui, "Value: %d", m->count), (XtkTextDesc){.size = 20}),
               xtk_row(
                   ui,
                   (XtkStackDesc){.gap = 8, .align = XENT_FLEX_ALIGN_CENTER},
                   xtk_kids(
                       xtk_sized(xtk_button(ui, "-", (XtkButtonDesc){.click = xtk_msg(MSG_DEC)}), 48, NAN),
                       xtk_sized(xtk_button(ui, "+", (XtkButtonDesc){
                           .style = XTK_BUTTON_ACCENT,
                           .click = xtk_msg(MSG_INC),
                       }), 48, NAN),
                       xtk_button(ui, "Reset", (XtkButtonDesc){
                           .style = XTK_BUTTON_SUBTLE,
                           .click = xtk_msg(MSG_RESET),
                       })
                   )
               )
           )
       );
   }

   int WINAPI WinMain(HINSTANCE hInst, HINSTANCE hPrev, LPSTR cmdLine, int showCmd) {
       (void)hInst; (void)hPrev; (void)cmdLine; (void)showCmd;

       flux_controls_use(&flux_ctrl_container);
       flux_controls_use(&flux_ctrl_text);
       flux_controls_use(&flux_ctrl_button);

       static Model model = {0};
       FluxAppCfg cfg = {
           .title    = L"Counter",
           .width    = 480,
           .height   = 320,
           .backdrop = FLUX_BACKDROP_MICA,
       };
       return flux_run(&cfg, &model, update, view);
   }

How the Loop Works
~~~~~~~~~~~~~~~~~~

1. ``flux_run`` creates the window, calls ``view(ui, &model)`` once to mount the initial control tree, and starts the Win32 message loop.
2. When the user interacts with a control, it posts an ``XtkMsg`` to the runtime queue instead of invoking a callback directly.
3. On the next frame, the runtime drains queued messages through ``update(&model, msg)``, calls ``view(ui, &model)`` once, and updates only the native controls whose descriptors changed.

Register only the modules you need with ``flux_controls_use(&flux_ctrl_*)`` to keep binaries small, or call ``flux_controls_all()`` during prototyping to register every built-in control.

Messages and Payloads
---------------------

``XtkMsg`` is a small value struct defined in ``<xtk/xtk_msg.h>``:

.. code-block:: c

   typedef struct XtkMsg {
       int32_t tag;
       int32_t i;
       float   f;
       double  d;
       bool    b;
       void   *ptr;
   } XtkMsg;

A ``tag`` of ``0`` means "unbound" — leaving an ``XtkMsg`` field zero-initialized on a descriptor disables that event subscription. Always start your application message enum at ``1``.

Two inline helpers cover the most common cases:

- ``xtk_msg(MSG_SAVE)`` — sets ``.tag = MSG_SAVE`` with zeroed payload fields.
- ``xtk_msg_i(MSG_REMOVE_ITEM, index)`` — sets ``.tag`` and ``.i = index``.

For any other static payload, write a compound literal such as ``(XtkMsg){.tag = MSG_DET_REORDER, .d = col}``.

When an event fires, the control copies your bound ``XtkMsg`` and writes its event value into the matching payload field while preserving any other fields you pre-filled:

.. list-table::
   :header-rows: 1
   :widths: 22 24 54

   * - Payload Field
     - C Type
     - Controls That Write It
   * - ``msg.b``
     - ``bool``
     - ``CheckBox`` (2-state), ``RadioButton``, ``ToggleSwitch``, ``Expander``, ``SplitView``, ``CommandBar``, ``AppBarToggleButton``, ``ToggleSplitButton`` (``.toggle``)
   * - ``msg.i``
     - ``int32_t``
     - ``ListView``, ``ComboBox`` (``.select``), ``TabView`` (``.select``, ``.close``), ``NavigationView``, ``RadioButtons``, ``BreadcrumbBar``, ``SelectorBar``, ``DatePicker``, ``TimePicker``, ``ColorPicker``, ``ContentDialog``, ``TeachingTip`` (``.close``), ``CheckBox`` (3-state ``.change_state``)
   * - ``msg.f``
     - ``float``
     - ``Slider`` (``.change``), ``ColItem`` (``.resize``)
   * - ``msg.d``
     - ``double``
     - ``NumberBox``, ``ScrollBar``, ``RatingControl`` (also writes star count to ``msg.i``)
   * - ``msg.ptr``
     - ``char const *``
     - ``TextBox``, ``PasswordBox``, ``AutoSuggestBox`` (``.on_text``, ``.query``), editable ``ComboBox`` (``.submit``), ``xtk_dragdrop`` (``.drop_text``, ``.drop_files``)
   * - Paired fields
     - Mixed
     - Range ``Slider`` writes start to ``msg.f`` and end to ``msg.d``; ``TabView`` (``.move``) writes ``from`` to ``msg.i`` and ``to`` to ``msg.d``; ``TreeView`` (``.select``, ``.expand``) and ``CalendarView`` write index/date to ``msg.i`` and state to ``msg.b``; ``xtk_scroll`` writes ``y`` to ``msg.f``, ``max_y`` to ``msg.d``, and at-bottom to ``msg.b``.

.. warning::

   String pointers delivered in ``msg.ptr`` live only for the duration of the ``update()`` call. Copy the string with ``strdup`` or ``snprintf`` into your ``Model`` if you need to keep it.

Per-Frame Strings and Dynamic Children
--------------------------------------

``XtkUi`` owns a fast arena that resets at the start of every frame. Use it to format labels or build variable-length child lists inside ``view()`` without manual ``free()`` calls:

- ``xtk_fmt(ui, "Items: %d (%.1f%%)", count, pct)`` — ``printf``-style string allocated in the frame arena.
- ``xtk_strdup(ui, temp_buf)`` — copies a stack or temporary C string into the frame arena.
- ``xtk_kids(a, b, c)`` — builds a sentinel-terminated ``XtkEl *[]`` child list on the stack. Any ``NULL`` entries are skipped automatically, so ``cond ? xtk_text(...) : NULL`` works directly for conditional UI.
- ``xtk_children_alloc(ui, count)`` — allocates an array of ``count + 1`` ``XtkEl *`` slots in the frame arena with ``slots[count]`` pre-set to ``XTK_END``:

.. code-block:: c

   XtkEl **rows = xtk_children_alloc(ui, m->item_count);
   for (int i = 0; i < m->item_count; i++) {
       rows[i] = xtk_keyed_u64(
           xtk_text(ui, m->items[i].title, (XtkTextDesc){0}),
           m->items[i].id
       );
   }
   return xtk_column(ui, (XtkStackDesc){.gap = 8}, rows);

Posting Messages from Background Work
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

To push updates from worker threads, timers, or window callbacks when you hold a ``FluxApp *`` (captured in ``FluxAppCfg.on_start``), use ``flux_app_post(app, msg)`` or ``flux_app_poststring(app, msg, text, len)``. Both are thread-safe and wake the UI loop to run ``update()`` on the window thread.

Element Wrappers
----------------

Every ``xtk_*`` control builder returns an ``XtkEl *``. You can wrap any ``XtkEl *`` to attach keys, keyboard filters, tab order, locale, drag-and-drop, or accessibility metadata.

Keys (``xtk_keyed`` and ``xtk_keyed_u64``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

By default, sibling elements are matched across frames by their position and control type. When items can be inserted, removed, or reordered, attach a stable key so controls keep their focus, selection, and animations:

.. code-block:: c

   XtkEl *by_str = xtk_keyed(ui, xtk_fmt(ui, "bar-%d", id), el);
   XtkEl *by_id  = xtk_keyed_u64(el, item->id);

All siblings under a given parent must either all have keys or all be unkeyed, and sibling keys must be unique.

Keyboard Filters (``xtk_on_keydown`` and ``xtk_on_keyup``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Attach a key filter to intercept key presses on a focused control or anywhere inside a container subtree (events bubble from target to ancestors):

.. code-block:: c

   static bool editor_keys(void *ctx, XtkKeyEvent const *ev, XtkMsg *out_msg) {
       (void)ctx;
       if (ev->code == XTK_KEY_CODE_S && (ev->mods & XTK_KEY_MOD_CTRL)) {
           *out_msg = xtk_msg(MSG_SAVE);
           return true;
       }
       if (ev->code == XTK_KEY_CODE_ESCAPE) {
           *out_msg = xtk_msg(MSG_CANCEL);
           return true;
       }
       return false;
   }

   XtkEl *box = xtk_on_keydown(
       xtk_textbox(ui, "Write here...", (XtkTextBoxDesc){.content = m->draft, .change = xtk_msg(MSG_EDIT)}),
       editor_keys,
       NULL
   );

- ``ev->code`` is an ``XtkKeyCode`` (``XTK_KEY_CODE_ENTER``, ``XTK_KEY_CODE_ESCAPE``, ``XTK_KEY_CODE_A``–``Z``, ``XTK_KEY_CODE_F1``–``F12``, arrow keys, etc.).
- ``ev->mods`` is a bitmask of ``XtkKeyMod`` (``XTK_KEY_MOD_SHIFT``, ``XTK_KEY_MOD_CTRL``, ``XTK_KEY_MOD_ALT``, ``XTK_KEY_MOD_META``, ``XTK_KEY_MOD_REPEAT``).
- Writing a non-zero ``out_msg->tag`` posts that message to ``update()``.
- Returning ``true`` consumes the key, stops bubbling, and suppresses the control's default key handling.

Tab Focus Order (``xtk_tabstop``, ``xtk_tabindex``, ``xtk_tabnav``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Control keyboard Tab traversal across elements and focus groups:

.. code-block:: c

   XtkEl *skip_me = xtk_tabstop(xtk_button(ui, "Auxiliary", (XtkButtonDesc){0}), false);
   XtkEl *first   = xtk_tabindex(xtk_textbox(ui, "Username", (XtkTextBoxDesc){0}), 1);
   XtkEl *toolbar = xtk_tabnav(
       xtk_row(ui, (XtkStackDesc){.gap = 4}, xtk_kids(btn_a, btn_b, btn_c)),
       XTK_TAB_NAV_ONCE
   );

``XtkTabNav`` accepts three modes on containers:

- ``XTK_TAB_NAV_LOCAL`` (default) — Tab visits every focusable child in order, then leaves the container.
- ``XTK_TAB_NAV_CYCLE`` — Tab wraps around inside the container instead of leaving it.
- ``XTK_TAB_NAV_ONCE`` — Tab enters the container once, and the next Tab moves past the container.

Language Tag (``xtk_lang``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~

Set a BCP-47 language tag on an element with ``xtk_lang(ui, el, "ja")``. The tag is inherited down the entire subtree so DirectWrite selects locale-appropriate CJK/script glyphs and UI Automation reports the matching culture:

.. code-block:: c

   XtkEl *ja_card = xtk_lang(
       ui,
       xtk_card(ui, (XtkStackDesc){0}, xtk_kids(
           xtk_text(ui, "日本語のテキスト描画", (XtkTextDesc){.size = 16})
       )),
       "ja"
   );

Drag and Drop (``xtk_dragdrop``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

``xtk_dragdrop`` wraps a single child element in a container (requires ``flux_controls_use(&flux_ctrl_container)``) that acts as an OLE drop target, a drag source, or both:

.. code-block:: c

   XtkEl *drop_zone = xtk_dragdrop(
       ui,
       (XtkDragDropDesc){
           .drop       = XTK_DROP_COPY,
           .hover      = xtk_msg(MSG_DD_HOVER),
           .drop_files = xtk_msg(MSG_DD_FILES),
           .drop_text  = xtk_msg(MSG_DD_TEXT),
       },
       xtk_card(ui, (XtkStackDesc){.padding = {24, 24, 24, 24}}, xtk_kids(
           xtk_text(ui, m->hovering ? "Release to drop" : "Drop files or text here", (XtkTextDesc){0})
       ))
   );

   XtkEl *drag_source = xtk_dragdrop(
       ui,
       (XtkDragDropDesc){
           .drag_text = "Snippet from Xent",
           .dragged   = xtk_msg(MSG_DD_DONE),
       },
       xtk_card(ui, (XtkStackDesc){0}, xtk_kids(
           xtk_text(ui, "Drag me into another app", (XtkTextDesc){0})
       ))
   );

- ``.drop`` sets the accepted ``XtkDropOperation`` (``XTK_DROP_NONE``, ``XTK_DROP_COPY``, ``XTK_DROP_MOVE``, ``XTK_DROP_LINK``).
- ``.hover`` posts ``msg.b = true`` on drag enter and ``false`` on leave.
- ``.drop_files`` posts newline-separated UTF-8 file paths in ``msg.ptr``; ``.drop_text`` posts UTF-8 text in ``msg.ptr``.
- ``.drag_text`` / ``.drag_files`` turn the element into a drag source; ``.dragged`` posts the resulting ``XtkDropOperation`` in ``msg.i`` when the drag finishes.

Accessibility Metadata (``xtk_automation``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Standard controls expose their label, role, and state to Windows UI Automation automatically. Use ``xtk_automation`` when an element has no visible text (such as an icon-only button) or needs landmarks, live-region announcements, or validation flags:

.. code-block:: c

   XtkEl *mail_btn = xtk_automation(
       ui,
       xtk_button(ui, NULL, (XtkButtonDesc){.icon = "Mail", .click = xtk_msg(MSG_MAIL)}),
       &(XtkAutomation){
           .name        = "Compose mail",
           .id          = "ComposeMailButton",
           .accelerator = "Ctrl+N",
       }
   );

Common ``XtkAutomation`` fields include ``.name``, ``.id``, ``.help``, ``.description``, ``.accelerator``, ``.access_key``, ``.landmark`` (``XTK_LANDMARK_MAIN``, ``XTK_LANDMARK_NAVIGATION``, ``XTK_LANDMARK_SEARCH``, ``XTK_LANDMARK_FORM``), ``.live`` (``XTK_LIVE_POLITE``, ``XTK_LIVE_ASSERTIVE``), ``.heading`` (``XTK_HEADING_LEVEL1``–``9``), ``.required``, and ``.invalid``.

Skipping Unchanged Subtrees
---------------------------

On large screens with hundreds of controls, you can skip rebuilding subtrees whose inputs have not changed. Every region takes a non-zero ``uint64_t id`` that must be unique among active regions in the window:

- ``xtk_static_region(ui, id, build_fn, ctx)`` — calls ``build_fn(ui, ctx)`` on the first frame and reuses the mounted subtree forever.
- ``xtk_memo_region(ui, id, revision, build_fn, ctx)`` — skips ``build_fn`` whenever ``revision`` matches the previous frame's ``revision``. Bump a counter in ``Model`` when that slice of state changes.
- ``xtk_sub_region(ui, id, build_fn, ctx)`` — skips ``build_fn`` until explicitly marked dirty with ``xtk_rt_invalidate_region(rt, id)``.

.. code-block:: c

   static XtkEl *build_sidebar(XtkUi *ui, void *ctx) {
       Model const *m = ctx;
       return xtk_column(ui, (XtkStackDesc){.gap = 8}, xtk_kids(
           xtk_text(ui, m->workspace_name, (XtkTextDesc){.weight = XTK_FONT_SEMI_BOLD})
       ));
   }

   XtkEl *sidebar = xtk_memo_region(ui, 1u, m->sidebar_rev, build_sidebar, (void *)m);

Custom Reusable Components (``XtkCompType``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When you need a stateful custom widget encapsulated behind typed props (defined in ``<xtk/xtk_component.h>``), define an ``XtkCompType`` whose ``control->id`` is at least ``XTK_CTRL_ID_COMPONENT_BASE`` (``0x80000000u``), register it on the host inside ``FluxAppCfg.on_start``, and instantiate it in ``view()`` with ``xtk_component``:

.. code-block:: c

   #include <fluxent/flux_host.h>
   #include <xtk/xtk_component.h>

   static void on_start(FluxApp *app, void *user) {
       (void)user;
       flux_host_registercomp(flux_app_host(app), &kSparklineComp);
   }

   // Inside view():
   SparklineProps props = {.samples = m->cpu_history, .count = 60};
   XtkEl *chart = xtk_component(ui, &kSparklineComp, &props);

``XtkCompOps`` provides transactional lifecycle hooks (``prepare_mount``, ``commit_mount``, ``prepare_update``, ``commit_update``, ``abort``, ``event``, and ``unmount``) so component state updates atomically alongside built-in controls.

Declarative Hot Reload
----------------------

During development, you can compile ``update`` and ``view`` into a reloadable DLL while a lightweight host executable keeps your ``Model`` and window alive across edits.

In your view module (compiled into ``my_app_view.dll``), export the module descriptor with ``XTK_HOT_MODULE`` from ``<xtk/xtk_hot.h>``:

.. code-block:: c

   #include <fluxent/fluxent.h>
   #include <xtk/xtk_hot.h>

   #define MODEL_VERSION 1u

   XTK_HOT_MODULE(Model, MODEL_VERSION, XTK_HOT_UNLOADABLE, update, view)

- Bump ``MODEL_VERSION`` whenever you change ``Model``'s fields; if ``sizeof(Model)``, ``alignof(Model)``, or ``MODEL_VERSION`` differs from the running host, the loader prints a console notice and keeps running the previous DLL instead of corrupting memory.
- Pass ``XTK_HOT_UNLOADABLE`` (or ``0u`` to keep old DLLs mapped) if ``Model`` does not hold function or static-string pointers into the DLL image.
- If your module defines custom ``XtkCompType`` types, export them with ``XTK_HOT_MODULE_COMPS(Model, MODEL_VERSION, flags, update, view, comps, comp_count)`` so live component instances remount automatically on reload.
- Use ``XTK_HOT_EXPORT_MODULE`` when you also need ``.on_load`` (which receives ``FluxApp *`` as ``void *host``) or ``.on_unload`` hooks to rebuild module-local globals.

In your host executable, include ``<fluxent/flux_hot.h>`` (available when linking against ``xent_dev``) and call ``flux_run_hot``:

.. code-block:: c

   #include <fluxent/flux_hot.h>

   FluxAppCfg app = {.title = L"My App", .width = 960, .height = 640, .backdrop = FLUX_BACKDROP_MICA};
   FluxHotCfg hot = {
       .module    = L"my_app_view.dll",
       .watch     = L"C:/path/to/my_app/src",
       .build_dir = L"C:/path/to/my_app",
       .build     = L"xmake build -y my_app_view",
   };
   return flux_run_hot(&app, &hot, &model);

You can also trigger a reload programmatically from any thread (for example, from a keyboard shortcut) by calling ``flux_hot_reload()``. See :doc:`/guides/hot_reload` for the full ``--hot=y`` Xmake target setup.
