==============
AutoSuggestBox
==============

``xtk_suggest_create`` combines a text box, a popup list of dynamically filtered suggestions, and a query button. Register ``flux_controls_use(&flux_ctrl_suggest)``.

Basic Usage
-----------

Populate initial suggestions with ``xtk_txn_setitems`` and filter them live with ``xtk_ctrl_setitems`` inside ``xtk_suggest_onchange``:

.. code-block:: c

   static char const *const kAllCities[] = {"Austin", "Berlin", "Boston", "Tokyo"};

   static uint32_t on_search_typed(void *user, XtkEvent const *e) {
       SearchCtx *ctx = user;
       char const *q = e->payload.u.string.data;
       uint32_t qlen = e->payload.u.string.len;

       char const *matches[4];
       int n = 0;
       for (int i = 0; i < 4; i++) {
           if (qlen == 0 || strncmp(kAllCities[i], q, qlen) == 0) {
               matches[n++] = kAllCities[i];
           }
       }
       xtk_ctrl_setitems(&ctx->scene, ctx->suggest_ctrl, matches, n);
       return XTK_EVENT_HANDLED;
   }

   XtkLocalId box = xtk_suggest_create(txn, parent, &(XtkSuggestProps){
       .set = XTK_SUGGEST_PLACEHOLDER_MASK | XTK_SUGGEST_ICON_MASK | XTK_SUGGEST_W_MASK,
       .placeholder = "Search cities",
       .icon = "Search",
       .w = 280.0f,
   });
   xtk_txn_setitems(txn, xtk_ref_local(box), kAllCities, 4);
   xtk_suggest_onchange(txn, xtk_ref_local(box), on_search_typed, ctx);

Common Patterns
---------------

Handling suggestion selection and Enter queries
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Subscribe to ``xtk_suggest_onselect`` for clicks on a dropdown row, and ``xtk_suggest_onquery`` for pressing Enter or clicking the trailing search icon:

.. code-block:: c

   static uint32_t on_suggestion_picked(void *user, XtkEvent const *e) {
       (void)user;
       int32_t idx = e->payload.u.i32; // Index into current items array
       (void)idx;
       return XTK_EVENT_HANDLED;
   }

   static uint32_t on_query_submitted(void *user, XtkEvent const *e) {
       (void)user;
       char const *text = e->payload.u.query.text;
       uint32_t len = e->payload.u.query.len;
       int32_t chosen = e->payload.u.query.index; // -1 if submitted without picking an item
       (void)text; (void)len; (void)chosen;
       return XTK_EVENT_HANDLED;
   }

   xtk_suggest_onselect(txn, xtk_ref_local(box), on_suggestion_picked, ctx);
   xtk_suggest_onquery(txn, xtk_ref_local(box), on_query_submitted, ctx);

Props & Events
--------------

``xtk_suggest_create`` accepts ``XtkSuggestProps`` (``XTK_SUGGEST_*_MASK``). Suggestion strings are attached via ``xtk_txn_setitems`` or ``xtk_ctrl_setitems``. For shared layout and accessibility fields, see :doc:`/imperative/transactions_and_events`.

.. list-table::
   :header-rows: 1
   :widths: 30 22 48

   * - Field / Setter
     - Type
     - Description
   * - ``text`` / ``xtk_suggest_settext``
     - ``char const *``
     - Current text in the input field.
   * - ``placeholder`` / ``xtk_suggest_setplaceholder``
     - ``char const *``
     - Hint string shown when ``text`` is empty.
   * - ``icon`` / ``xtk_suggest_seticon``
     - ``char const *``
     - Trailing query button glyph name (for example ``"Search"`` or ``"Forward"``).
   * - ``enabled`` / ``xtk_suggest_setenabled``
     - ``bool``
     - Enables or disables typing and popup suggestions.

.. list-table::
   :header-rows: 1
   :widths: 34 24 42

   * - Event Hook
     - Payload
     - Description
   * - ``xtk_suggest_onchange``
     - ``STRING`` (``u.string``)
     - Fires when the user edits the input text.
   * - ``xtk_suggest_onselect``
     - ``I32`` (``u.i32``)
     - Fires with the zero-based index of the clicked suggestion item.
   * - ``xtk_suggest_onquery``
     - ``QUERY`` (``u.query``)
     - Fires on Enter or query-icon click with ``text``, ``len``, and ``index``.
