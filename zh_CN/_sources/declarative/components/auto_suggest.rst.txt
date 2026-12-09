AutoSuggestBox
==============

``xtk_suggest`` pairs a text input with a live suggestion popup and an optional query icon button — register ``flux_controls_use(&flux_ctrl_suggest)``.

Basic Usage
-----------

.. code-block:: c

   char const *matches[8];
   int count = filter_cities(ui, m->query_text, matches, 8);

   XtkEl *search = xtk_sized(
       xtk_suggest(
           ui,
           "Search cities...",
           (XtkAutoSuggestDesc){
               .content     = m->query_text,
               .suggestions = matches,
               .nitem       = count,
               .query_icon  = "Search",
               .on_text     = xtk_msg(MSG_SEARCH_TEXT),
               .query       = xtk_msg(MSG_SEARCH_SUBMIT),
               .on_chosen   = xtk_msg(MSG_SEARCH_CHOSEN),
           }
       ),
       320.0f,
       NAN
   );

Common Patterns
---------------

Handling Text, Chosen Item, and Query Submission
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Typing posts ``.on_text`` with ``msg.ptr`` so your model can update ``query_text`` and supply filtered ``suggestions`` on the next frame. Arrow keys preview items in the popup, and pressing ``Enter`` or clicking the query button posts ``.query``:

.. code-block:: c

   case MSG_SEARCH_TEXT:
       snprintf(m->query_text, sizeof(m->query_text), "%s", msg.ptr ? (char const *)msg.ptr : "");
       break;
   case MSG_SEARCH_CHOSEN:
       m->chosen_index = msg.i;
       break;
   case MSG_SEARCH_SUBMIT:
       snprintf(m->submitted, sizeof(m->submitted), "%s", msg.ptr ? (char const *)msg.ptr : "");
       break;

Versioned Suggestion Lists
~~~~~~~~~~~~~~~~~~~~~~~~~~

When ``suggestions`` points to a persistent array owned by your model rather than per-frame stack strings, set ``.version = {.ptr = m->suggestions, .revision = m->suggestions_rev}`` (with non-zero ``revision``) to avoid copying strings on frames where the list did not change.

Descriptor Fields
-----------------

The ``placeholder`` argument to ``xtk_suggest(ui, placeholder, desc)`` is displayed when ``content`` is empty.

.. list-table::
   :header-rows: 1
   :widths: 22 24 54

   * - Field
     - Type
     - Description
   * - ``content``
     - ``char const *``
     - Current UTF-8 text in the input box.
   * - ``suggestions``
     - ``char const *const *``
     - Array of ``nitem`` UTF-8 suggestion strings shown in the dropdown popup.
   * - ``nitem``
     - ``int``
     - Number of entries in ``suggestions``.
   * - ``query_icon``
     - ``char const *``
     - Optional trailing button icon name (commonly ``"Search"``).
   * - ``disabled``
     - ``bool``
     - Disables typing and the query button when ``true``.
   * - ``on_text``
     - ``XtkMsg``
     - Posted when the user edits text; ``msg.ptr`` holds the temporary UTF-8 string.
   * - ``query``
     - ``XtkMsg``
     - Posted on ``Enter``, suggestion click, or query button click; ``msg.ptr`` is the query text and ``msg.i`` is the chosen suggestion index (or ``-1``).
   * - ``on_chosen``
     - ``XtkMsg``
     - Posted when a suggestion is highlighted/chosen; ``msg.i`` is its zero-based index.
   * - ``version``
     - ``XtkModelVer``
     - Optional ``{ptr, revision}`` token for persistent ``suggestions`` arrays.

See :doc:`navigation_view` for placing an ``AutoSuggestBox`` in ``XTK_NAV_SLOT_SEARCH``.
