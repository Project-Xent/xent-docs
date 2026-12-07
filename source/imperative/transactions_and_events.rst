Transactions, Props & Events
============================

All tree mutations and event subscriptions in the imperative API go through ``XtkTxn`` transactions on an ``XtkScene``. Either every operation in a transaction succeeds together, or the scene rolls back untouched.

Working with ``XtkTxn``
-----------------------

Open a transaction with ``xtk_txn_begin(&scene, &txn)`` and commit it with ``xtk_txn_commit(&txn, &diag)``. Inside a transaction, controls are addressed through ``XtkNodeRef`` values:

- ``xtk_ref_existing(ctrl)`` — References an already-committed ``XtkCtrl`` handle (such as ``xtk_scene_root(&scene)``).
- ``xtk_ref_local(local_id)`` — References a control created earlier in the *same* transaction.
- ``xtk_ref_none()`` — Represents an empty anchor (for example, appending at the end of a parent's child list).

Creating, Moving, Reparenting & Destroying Controls
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Create**: Call typed helpers such as ``xtk_button_create(&txn, parent, &props)`` (which append at the end of ``parent``), or call ``xtk_txn_create(&txn, XTK_CTRL_BUTTON, parent, before, patches, count)`` to insert directly before a specific sibling.
- **Reorder within the same parent**: ``xtk_txn_move(&txn, parent, child, before)`` moves ``child`` before ``before`` under ``parent`` (pass ``xtk_ref_none()`` for ``before`` to move to the end).
- **Move to a different parent**: ``xtk_txn_reparent(&txn, child, new_parent, before)`` detaches ``child`` from its old parent and inserts it under ``new_parent`` before ``before``.
- **Destroy**: ``xtk_txn_drop(&txn, target)`` destroys ``target`` and its entire subtree, automatically removing any event subscriptions attached to those controls.

.. code-block:: c

   XtkTxn txn;
   if (!xtk_txn_begin(&scene, &txn)) return false;

   // Move first_card to the end of row_ctrl
   xtk_txn_move(&txn, xtk_ref_existing(row_ctrl), xtk_ref_existing(first_card), xtk_ref_none());

   // Reparent badge_ctrl into another container before anchor_ctrl
   xtk_txn_reparent(
       &txn,
       xtk_ref_existing(badge_ctrl),
       xtk_ref_existing(header_ctrl),
       xtk_ref_existing(anchor_ctrl));

   // Destroy an obsolete subtree
   xtk_txn_drop(&txn, xtk_ref_existing(old_panel_ctrl));

   XtkBatchDiag    diag   = {0};
   XtkBatchResult *result = xtk_txn_commit(&txn, &diag);
   if (!result) {
       fprintf(stderr, "txn failed: error=%d stage=%d op=%u\n",
               (int)diag.error, (int)diag.stage, diag.failed_op);
       return false;
   }
   xtk_batchresult_destroy(result);

Handling Commit Diagnostics & Aborting
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

If you abandon a transaction *before* calling ``xtk_txn_commit``, free its batch buffer with ``xtk_txn_abort(&txn)``.

When ``xtk_txn_commit(&txn, &diag)`` fails, it frees the transaction's batch, rolls back any partial work, fills ``diag``, and returns ``NULL``:

- ``diag.error`` — ``XtkBatchError`` code (such as ``XTK_BATCH_ERR_INVALID_HANDLE`` for a destroyed ``XtkCtrl``, ``XTK_BATCH_ERR_INVALID_PROPERTY`` for an unsupported property/type pair, or ``XTK_BATCH_ERR_BACKEND`` when a control's ``flux_controls_use(&flux_ctrl_*)`` module was not registered).
- ``diag.failed_op`` — Zero-based index of the operation in the batch that failed, or ``UINT32_MAX`` for batch-level errors.
- ``diag.stage`` — ``XtkBatchStage`` (``XTK_BATCH_STAGE_VALIDATE``, ``XTK_BATCH_STAGE_PREFLIGHT``, ``XTK_BATCH_STAGE_PREPARE``, or ``XTK_BATCH_STAGE_COMMIT``).

``Xtk*Props`` Bitmasks & UTF-8 Strings
--------------------------------------

Every typed ``Xtk*Props`` struct in ``<xtk/xtk_controls.h>`` starts with two header fields:

.. code-block:: c

   uint64_t       set;
   XtkChangeStamp stamp;

Only struct fields whose bit is present in ``.set`` are written to the batch; unset fields keep the control's default values (even if non-zero in memory, or zero in a designated initializer). Always combine the matching ``XTK_<GROUP>_<FIELD>_MASK`` constants in ``.set``:

.. code-block:: c

   XtkLocalId box = xtk_textbox_create(
       &txn, parent,
       &(XtkTextBoxProps){
           .set             = XTK_TEXTBOX_W_MASK | XTK_TEXTBOX_PLACEHOLDER_MASK | XTK_TEXTBOX_TEXT_MASK,
           .w               = 280.0f,
           .placeholder     = "Search files",
           .text            = buf,
           .text_len        = (uint32_t)buf_len,
       });

UTF-8 String + ``*_len`` Pairs
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Every string property in an ``Xtk*Props`` struct has a pointer field and a ``uint32_t`` byte-length field (such as ``.text`` + ``.text_len``, ``.placeholder`` + ``.placeholder_len``, ``.icon`` + ``.icon_len``, and ``.tip`` + ``.tip_len``):

- **In** ``Xtk*Props`` **and typed** ``xtk_*_set*`` **setters**: If ``len`` is non-zero, exact ``len`` UTF-8 bytes are copied (the slice does not need a trailing NUL). If ``len`` is ``0`` and the pointer is non-NULL, ``strlen`` is used automatically. The host copies string bytes during the call, so stack buffers can be freed immediately afterward.
- **In low-level** ``xtk_ctrl_setstring`` **and** ``XtkValue`` (``XTK_VALUE_STRING``): ``len`` is always the exact byte length (``0`` means the empty string ``""``).

Reading & Updating Single Properties
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Outside a multi-step ``XtkTxn``, update a single property on a committed ``XtkCtrl`` using its generated setter (for example ``xtk_button_setenabled(&scene, btn, false, (XtkChangeStamp){0})``) or the generic ``xtk_ctrl_set*`` helpers in ``<xtk/xtk_scene.h>``. Read a stored property back with ``xtk_ctrl_get``:

.. code-block:: c

   XtkValueView   val   = {0};
   XtkChangeStamp stamp = {0};
   if (xtk_ctrl_get(&scene, textbox_ctrl, XTK_PROP_TEXT, &val, &stamp)
       && val.kind == XTK_VALUE_STRING) {
       printf("Current text (%u bytes): %.*s\n",
              val.u.string.len, (int)val.u.string.len, val.u.string.data);
   }

Shared Properties Across Controls
---------------------------------

Most ``Xtk*Props`` structs share a common prefix of layout, tooltip, localization, keyboard navigation, and accessibility fields (with mask names prefixed by the struct's group, such as ``XTK_BUTTON_W_MASK`` or ``XTK_CONTAINER_ANAME_MASK``):

.. list-table::
   :header-rows: 1
   :widths: 22 24 54

   * - Field(s)
     - Type
     - Description
   * - ``w``, ``h``
     - ``float``
     - Explicit width and height in DIPs. Pass ``NAN`` via ``xtk_ctrl_setf32`` / ``xtk_txn_set`` to clear back to auto-sizing.
   * - ``grow``, ``shrink``
     - ``float``
     - Flex grow factor (all controls) and flex shrink factor (containers and flex slots).
   * - ``self``
     - ``XentFlexAlign``
     - Cross-axis alignment override on this item (``XENT_FLEX_ALIGN_AUTO``, ``START``, ``END``, ``CENTER``, ``STRETCH``, ``BASELINE``).
   * - ``ml``, ``mt``, ``mr``, ``mb``
     - ``float``
     - Outer left, top, right, and bottom margins in DIPs.
   * - ``tip`` (+ ``tip_len``)
     - ``char const *``
     - Hover tooltip text (register ``&flux_ctrl_tooltip`` if creating standalone tooltip overlays; the ``.tip`` property works on any control).
   * - ``lang`` (+ ``lang_len``)
     - ``char const *``
     - BCP-47 language tag (for example ``"en-US"``, ``"zh-CN"``, ``"ja-JP"``) inherited by DirectWrite text shaping and UI Automation.
   * - ``tabstop``, ``tabindex``, ``tabnav``
     - ``bool``, ``int32_t``, ``XtkTabNav``
     - Overrides whether Tab visits the control, its numeric Tab order, and container Tab cycling (``XTK_TAB_NAV_LOCAL``, ``XTK_TAB_NAV_CYCLE``, ``XTK_TAB_NAV_ONCE``).

Container Flow Direction & Drag-and-Drop Fields
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Controls that use ``XtkContainerProps`` (``container``, ``card``, ``expbody``, ``dialogbody``, ``splitpane``, ``splitbody``) additionally support:

- **Flow direction** (``flow``): ``XENT_DIRECTION_INHERIT``, ``XENT_DIRECTION_LTR``, or ``XENT_DIRECTION_RTL``. Setting ``XTK_PROP_FLOW_DIRECTION`` on ``xtk_scene_root(&scene)`` mirrors the entire window and popups for right-to-left languages.
- **OLE drag and drop** (``drop``, ``dragtext``, ``dragfiles``): Set ``.drop`` to ``XTK_DROP_COPY``, ``XTK_DROP_MOVE``, or ``XTK_DROP_LINK`` to accept drops (subscribe with ``xtk_container_ondraghover``, ``ondropfiles``, ``ondroptext``). Set ``.dragtext`` or ``.dragfiles`` (newline-separated paths) to make the container a drag source (subscribe with ``xtk_container_ondragcompleted``).

Accessibility (``a*``) Fields
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Every standard control includes UI Automation properties directly on its ``Xtk*Props`` struct:

- **Identity & labels**: ``aname`` (AutomationProperties.Name — always set this on icon-only buttons), ``aid`` (AutomationId), ``ahelp`` (HelpText), ``adesc`` (FullDescription), ``actype`` (LocalizedControlType), ``aitem`` (ItemType), ``astatus`` (ItemStatus).
- **Shortcuts**: ``aaccel`` (AcceleratorKey display string), ``akey`` (AccessKey mnemonic, triggers KeyTips on Alt).
- **Landmarks, headings & live regions**: ``alandmark`` (``XtkLandmark``: ``NONE``, ``CUSTOM``, ``FORM``, ``MAIN``, ``NAVIGATION``, ``SEARCH``), ``alandname``, ``aheading`` (``XtkHeadingLevel``: ``NONE``, ``LEVEL1`` .. ``LEVEL9``), ``alive`` (``XtkLiveSetting``: ``XTK_LIVE_OFF``, ``XTK_LIVE_POLITE``, ``XTK_LIVE_ASSERTIVE``), ``aview`` (``XtkAccessView``: ``CONTENT``, ``CONTROL``, ``RAW``).
- **Form & set metadata**: ``arequired``, ``avalid``, ``aperipheral``, ``adialog`` (``bool``); ``apos`` (PositionInSet), ``asize`` (SizeOfSet), ``alevel``, ``aculture`` (``int32_t``).
- **Peer relationships** (target ``aid`` strings): ``alabel`` (LabeledBy), ``adescribed`` (DescribedBy), ``aflowsto``, ``aflowsfrom``, ``acontrols``.

Subscribing to Events & Reading Payloads
----------------------------------------

Event callbacks share a single signature:

.. code-block:: c

   typedef uint32_t (*XtkEventFn)(void *arg, XtkEvent const *event);

The host borrows ``arg`` until the subscription is removed with ``xtk_txn_off(&txn, sub_id)``, the target control is dropped, or the host is destroyed.

Typed ``xtk_*_on*`` vs. Phase Routing with ``xtk_txn_on``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- Generated helpers like ``xtk_button_oninvoke(&txn, target, fn, arg)`` subscribe to ``XTK_EVENT_PHASE_MASK_TARGET`` (and ``xtk_*_onkeydown`` / ``xtk_*_onkeyup`` subscribe to ``XTK_EVENT_PHASE_MASK_TARGET | XTK_EVENT_PHASE_MASK_BUBBLE``).
- Call ``xtk_txn_on(&txn, target, event_id, phases, fn, arg)`` directly when you want to intercept routed events on an ancestor container during ``XTK_EVENT_PHASE_MASK_CAPTURE`` or ``XTK_EVENT_PHASE_MASK_BUBBLE``. Inside ``fn``, ``event->target`` is the originating control, ``event->current_target`` is the control whose listener is running, and ``event->phase`` is the active phase.

Callback return values combine ``XtkEventDisposition`` flags:

- ``XTK_EVENT_CONTINUE`` (``0``) — Leave unhandled and keep routing.
- ``XTK_EVENT_HANDLED`` — Mark handled while allowing remaining listeners to run.
- ``XTK_EVENT_PREVENT_DEFAULT`` — Suppress the host's built-in action (such as key handling and ``WM_CHAR`` text insertion on ``XTK_EVENT_KEY_DOWN``).
- ``XTK_EVENT_STOP_PROPAGATION`` — Stop routing to subsequent capture/target/bubble phases after the current node finishes.
- ``XTK_EVENT_STOP_IMMEDIATE`` — Stop invoking any further listeners, even on the same node.

Reading ``XtkEventPayload``
~~~~~~~~~~~~~~~~~~~~~~~~~~~

Inspect ``event->payload.kind`` and read the matching union member from ``event->payload.u``:

.. list-table::
   :header-rows: 1
   :widths: 30 26 44

   * - ``XtkEventPayloadKind``
     - Union Member
     - Typical Events & Notes
   * - ``XTK_EVENT_PAYLOAD_NONE``
     - *(none)*
     - ``XTK_EVENT_INVOKE``, ``XTK_EVENT_FIT``, ``XTK_EVENT_BACK_REQUESTED``, ``XTK_EVENT_IMAGE_OPENED``, ``XTK_EVENT_IMAGE_FAILED``
   * - ``XTK_EVENT_PAYLOAD_BOOL``
     - ``u.b``
     - ``XTK_EVENT_CHANGE_BOOL``, ``XTK_EVENT_TOGGLE``, ``XTK_EVENT_OPEN``, ``XTK_EVENT_DRAG_HOVER``
   * - ``XTK_EVENT_PAYLOAD_I32``
     - ``u.i32``
     - ``XTK_EVENT_SELECT``, ``XTK_EVENT_CHANGE_I32``, ``XTK_EVENT_CLOSE``, ``XTK_EVENT_VALUE_CHANGED``, ``XTK_EVENT_REORDER``, ``XTK_EVENT_REFRESH``
   * - ``XTK_EVENT_PAYLOAD_F32``
     - ``u.f32``
     - ``XTK_EVENT_CHANGE_F32`` (``Slider``), ``XTK_EVENT_RESIZE`` (``ColumnItem``)
   * - ``XTK_EVENT_PAYLOAD_F64``
     - ``u.f64``
     - ``XTK_EVENT_CHANGE_F64`` (``NumberBox``, ``ScrollBar``)
   * - ``XTK_EVENT_PAYLOAD_STRING``
     - ``u.string.data``, ``u.string.len``
     - ``XTK_EVENT_CHANGE_STRING``, ``XTK_EVENT_SUBMIT_STRING``, ``XTK_EVENT_DROP_FILES``, ``XTK_EVENT_DROP_TEXT``. **Valid only during the callback** — copy if retained.
   * - ``XTK_EVENT_PAYLOAD_QUERY``
     - ``u.query.text``, ``len``, ``index``
     - ``XTK_EVENT_QUERY`` (``AutoSuggestBox``; ``index >= 0`` if a suggestion was picked, ``-1`` if submitted directly). ``text`` is valid only during the callback.
   * - ``XTK_EVENT_PAYLOAD_RATING``
     - ``u.rating.value``, ``count``
     - ``XTK_EVENT_RATING_CHANGED`` (``-1.0`` when cleared)
   * - ``XTK_EVENT_PAYLOAD_INDEX_BOOL``
     - ``u.index_bool.index``, ``value``
     - ``XTK_EVENT_TREE_EXPAND``, ``XTK_EVENT_TREE_SELECT``, ``XTK_EVENT_DATE_SELECT``
   * - ``XTK_EVENT_PAYLOAD_RANGE``
     - ``u.range.start``, ``u.range.end``
     - ``XTK_EVENT_CHANGE_RANGE`` (two-thumb ``Slider``)
   * - ``XTK_EVENT_PAYLOAD_WINDOW``
     - ``u.window.first``, ``last``, ``lanes``
     - ``XTK_EVENT_REALIZE`` (virtualized ``ListView`` / ``GridView`` / ``ItemsView`` / ``ItemsRepeater``)
   * - ``XTK_EVENT_PAYLOAD_SCROLL``
     - ``u.scroll.x``, ``y``, ``max_x``, ``max_y``
     - ``XTK_EVENT_SCROLL`` (``Scroll`` container)
   * - ``XTK_EVENT_PAYLOAD_MOVE``
     - ``u.move.from``, ``u.move.to``
     - ``XTK_EVENT_MOVE`` (``TabView`` drag reorder via ``xtk_tabs_onmove``)
   * - ``XTK_EVENT_PAYLOAD_KEY``
     - ``u.key.code``, ``u.key.mods``
     - ``XTK_EVENT_KEY_DOWN``, ``XTK_EVENT_KEY_UP`` (``XtkKeyCode`` and ``XtkKeyMod`` bitmask)

Keyboard Interception & Tab Drag Reorder Example
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: c

   static uint32_t on_root_keydown(void *arg, XtkEvent const *e) {
       App *app = (App *)arg;
       if ((e->payload.u.key.mods & XTK_KEY_MOD_CTRL) && e->payload.u.key.code == XTK_KEY_CODE_S) {
           save_document(app);
           return XTK_EVENT_HANDLED | XTK_EVENT_PREVENT_DEFAULT;
       }
       return XTK_EVENT_CONTINUE;
   }

   static uint32_t on_tab_move(void *arg, XtkEvent const *e) {
       App    *app  = (App *)arg;
       int32_t from = e->payload.u.move.from;
       int32_t to   = e->payload.u.move.to;
       reorder_model_tabs(app, from, to);
       return XTK_EVENT_HANDLED;
   }

Passing ``XtkChangeStamp`` on Active Inputs
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When a user edits a control (for example typing in a ``TextBox`` or dragging a ``Slider``), ``event->change`` carries a non-zero ``XtkChangeStamp`` identifying that control and an incrementing user revision.

- **Deferred echo of user input**: If you normalize or validate input asynchronously and write back to the *same* control, pass the ``event->change`` stamp you received. If the user typed another character while your work was in flight, the host sees that the stamp's revision is older than the control's latest user edit and drops the stale write instead of clobbering newer text or jumping the caret.
- **Programmatic override**: When your code intentionally replaces an input's value (such as clicking a "Clear" button or loading a file), pass ``(XtkChangeStamp){0}``. A zero stamp always applies. Note that ``source`` and ``revision`` in ``XtkChangeStamp`` must either both be ``0`` or both be non-zero.

Imperative Motion with ``<fluxent/flux_motion.h>``
--------------------------------------------------

To animate controls directly on the Fluxent host, include ``<fluxent/flux_motion.h>``. Grab ``FluxStore *store = flux_app_store(app)`` and ``XentCtx *ctx = flux_app_ctx(app)``, and cast any committed ``XtkCtrl`` handle to ``(XentNodeId)ctrl``:

.. code-block:: c

   #include <fluxent/flux_motion.h>

   FluxStore *store = flux_app_store(app);
   XentCtx   *ctx   = flux_app_ctx(app);
   XentNodeId node  = (XentNodeId)card_ctrl;

   // 1. Implicit property animations (animate subsequent opacity, transform, or brush changes)
   flux_motion_set_implicit(store, node, &(FluxImplicitCfg){
       .enabled_mask       = FLUX_MOTION_PROP_OPACITY | FLUX_MOTION_PROP_TRANSLATE_X | FLUX_MOTION_PROP_SCALE_X | FLUX_MOTION_PROP_SCALE_Y,
       .opacity_duration   = 0.16,
       .transform_duration = 0.25,
       .brush_duration     = 0.20,
   });
   flux_motion_set_translation(store, node, 120.0f, 0.0f);
   flux_motion_set_scale(store, node, 1.05f, 1.05f);
   flux_motion_set_opacity(store, node, 0.85f);

   // 2. Enter / exit / reorder theme transitions on dynamically added, dropped, or moved items
   flux_motion_set_theme_transition(store, (XentNodeId)item_ctrl, FLUX_THEME_TRANSITION_ADD_DELETE);

   // 3. Connected element transition across view changes
   flux_motion_connected_prepare(store, ctx, "album-art", (XentNodeId)thumb_ctrl, &(FluxConnectedCfg){
       .kind              = FLUX_CONNECTED_GRAVITY,
       .is_shadow_enabled = true,
   });
   // ... commit transaction creating detail_art_ctrl and optional coordinated detail_panel_ctrl ...
   XentNodeId coords[1] = {(XentNodeId)detail_panel_ctrl};
   flux_motion_connected_start(store, ctx, "album-art", (XentNodeId)detail_art_ctrl, coords, 1u);

   // Cancel an unused prepared key if navigation is aborted:
   flux_motion_connected_cancel(store, "album-art");

You can also set ``XTK_PROP_STYLE_*``, ``XTK_PROP_MOTION_IMPLICIT``, ``XTK_PROP_MOTION_ENTER_EXIT``, and ``XTK_PROP_CONNECTED_*`` through ``xtk_txn_set`` when batching visual updates inside an ``XtkTxn``. See :doc:`/guides/motion_and_transitions` for transition curves, reduced-motion respect, and ``Frame`` page transitions.
