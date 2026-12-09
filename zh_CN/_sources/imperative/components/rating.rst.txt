======
Rating
======

``xtk_rating_create`` displays a row of interactive or read-only rating stars with optional placeholder averages and caption text. Register ``flux_controls_use(&flux_ctrl_rating)``.

Basic Usage
-----------

.. code-block:: c

   static uint32_t on_rated(void *user, XtkEvent const *e) {
       (void)user;
       double score = e->payload.u.rating.value; // -1.0 when cleared
       (void)score;
       return XTK_EVENT_HANDLED;
   }

   XtkLocalId stars = xtk_rating_create(txn, parent, &(XtkRatingProps){
       .set = XTK_RATING_MAX_MASK | XTK_RATING_VALUE_MASK | XTK_RATING_TEXT_MASK,
       .max = 5.0,
       .value = 4.0,
       .text = "Your rating",
   });
   xtk_rating_onrating(txn, xtk_ref_local(stars), on_rated, NULL);

Common Patterns
---------------

Community average placeholder with swipe-to-clear
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Set ``value = -1.0`` (unrated by the current user) alongside ``placeholder`` to show a muted community average until the user picks their own score, and enable ``clear = true`` so clicking the active star clears the user's rating back to ``-1.0``:

.. code-block:: c

   XtkLocalId avg = xtk_rating_create(txn, parent, &(XtkRatingProps){
       .set = XTK_RATING_MAX_MASK | XTK_RATING_VALUE_MASK |
              XTK_RATING_PLACEHOLDER_MASK | XTK_RATING_CLEAR_MASK |
              XTK_RATING_TEXT_MASK,
       .max = 5.0,
       .value = -1.0,
       .placeholder = 4.3,
       .clear = true,
       .text = "4.3 (128 reviews)",
   });

Read-only summary stars
~~~~~~~~~~~~~~~~~~~~~~~

Set ``readonly = true`` when rendering ratings inside product cards or list items:

.. code-block:: c

   xtk_rating_create(txn, parent, &(XtkRatingProps){
       .set = XTK_RATING_VALUE_MASK | XTK_RATING_READONLY_MASK,
       .value = 4.5,
       .readonly = true,
   });

Props & Events
--------------

``xtk_rating_create`` accepts ``XtkRatingProps`` (``XTK_RATING_*_MASK``). For shared layout and accessibility fields, see :doc:`/imperative/transactions_and_events`.

.. list-table::
   :header-rows: 1
   :widths: 32 20 48

   * - Field / Setter
     - Type
     - Description
   * - ``value`` / ``xtk_rating_setvalue``
     - ``double``
     - User's active rating, or ``-1.0`` when unset.
   * - ``max`` / ``xtk_rating_setmax``
     - ``double``
     - Total number of stars (defaults to ``5.0``).
   * - ``placeholder`` / ``xtk_rating_setplaceholder``
     - ``double``
     - Muted fallback score rendered when ``value < 0.0``.
   * - ``text`` / ``xtk_rating_settext``
     - ``char const *``
     - Caption displayed beside the stars.
   * - ``initial`` / ``xtk_rating_setinitial``
     - ``int32_t``
     - Initial star value highlighted when starting keyboard/swipe input from unset.
   * - ``clear`` / ``xtk_rating_setclear``
     - ``bool``
     - Allows clearing the rating back to ``-1.0``.
   * - ``readonly`` / ``xtk_rating_setreadonly``
     - ``bool``
     - Disables user edits while displaying fractional star fills.

.. list-table::
   :header-rows: 1
   :widths: 34 24 42

   * - Event Hook
     - Payload
     - Description
   * - ``xtk_rating_onrating``
     - ``RATING`` (``u.rating``)
     - Fires with ``u.rating.value`` (``-1.0`` if cleared) and ``u.rating.count``.
