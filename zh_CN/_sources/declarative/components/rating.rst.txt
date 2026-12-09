RatingControl
=============

``xtk_rating`` renders an interactive star rating strip with hover preview or a read-only fractional star display — register ``flux_controls_use(&flux_ctrl_rating)``.

Basic Usage
-----------

.. code-block:: c

   // Initialize m->rating = -1.0 for "unset"
   XtkEl *rate = xtk_rating(
       ui,
       (XtkRatingDesc){
           .value            = m->rating,
           .is_clear_enabled = true,
           .caption          = "Your review",
           .change           = xtk_msg(MSG_RATE),
       }
   );

Common Patterns
---------------

Clearing Back to Unset vs. Placeholder Preview
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A negative ``.value`` (such as ``-1.0``) represents an unset rating. You can show a muted average via ``.placeholder_value`` until the user sets their own score, and allow re-clicking the current star to clear back to ``-1.0`` when ``.is_clear_enabled = true``:

.. code-block:: c

   // Inside update():
   case MSG_RATE:
       m->rating = msg.d; // -1.0 when cleared, otherwise 1.0..max_rating
       break;

   // Inside view():
   XtkEl *with_placeholder = xtk_rating(
       ui,
       (XtkRatingDesc){
           .value             = m->rating,
           .placeholder_value = 4.2,
           .is_clear_enabled  = true,
           .change            = xtk_msg(MSG_RATE),
       }
   );

Read-Only Fractional Average
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Set ``.is_read_only = true`` to display a non-interactive fractional fill alongside a summary caption:

.. code-block:: c

   XtkEl *summary = xtk_rating(
       ui,
       (XtkRatingDesc){
           .value        = 4.5,
           .is_read_only = true,
           .caption      = "154 ratings",
       }
   );

Descriptor Fields
-----------------

.. list-table::
   :header-rows: 1
   :widths: 24 20 56

   * - Field
     - Type
     - Description
   * - ``value``
     - ``double``
     - Current rating (``1.0``..``max_rating``), or ``-1.0`` when unset.
   * - ``max_rating``
     - ``int``
     - Total number of stars (defaults to ``5`` when ``<= 0``).
   * - ``placeholder_value``
     - ``double``
     - Muted fractional star fill displayed while ``value`` is unset (``< 0``).
   * - ``initial_set_value``
     - ``int``
     - Default star value selected when engaging an unset control with keyboard input.
   * - ``is_clear_enabled``
     - ``bool``
     - Allows clicking the current rating or swiping left to clear back to ``-1.0``.
   * - ``is_read_only``
     - ``bool``
     - Disables hover preview and user changes when ``true``.
   * - ``caption``
     - ``char const *``
     - Optional trailing caption text rendered beside the stars.
   * - ``change``
     - ``XtkMsg``
     - Posted when the user commits or clears a rating; ``msg.d`` is the new rating (or ``-1.0``) and ``msg.i`` is ``max_rating``.

See :doc:`/declarative/basics` for shared accessibility and layout wrappers.
