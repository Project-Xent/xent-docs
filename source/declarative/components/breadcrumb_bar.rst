BreadcrumbBar
=============

``xtk_breadcrumb`` displays the trail of ancestor folders or pages leading to the current location, collapsing leading items into an ellipsis flyout when space is tight — register ``flux_controls_use(&flux_ctrl_breadcrumb)``.

Basic Usage
-----------

.. code-block:: c

   XtkEl *path_bar = xtk_breadcrumb(
       ui,
       (XtkBreadcrumbDesc){
           .items = m->path_segments,
           .nitem = m->path_depth,
           .click = xtk_msg(MSG_CRUMB_CLICK),
       }
   );

Common Patterns
---------------

Truncating the Trail on Crumb Click
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Every segment in a ``BreadcrumbBar`` (including items chosen from the ``...`` overflow menu) posts ``.click`` with its zero-based index in ``msg.i``:

.. code-block:: c

   case MSG_CRUMB_CLICK:
       if (msg.i >= 0 && msg.i < m->path_depth) {
           m->path_depth = msg.i + 1;
       }
       break;

Automatic Ellipsis Overflow
~~~~~~~~~~~~~~~~~~~~~~~~~~~

Constrain the bar's width with ``xtk_sized`` (or place it inside a flex row) so leading segments collapse automatically into an interactive ``...`` button that opens a flyout menu of hidden ancestors:

.. code-block:: c

   XtkEl *compact_trail = xtk_sized(
       xtk_breadcrumb(
           ui,
           (XtkBreadcrumbDesc){
               .items = folders,
               .nitem = folder_count,
               .click = xtk_msg(MSG_CRUMB_CLICK),
           }
       ),
       320.0f,
       NAN
   );

Descriptor Fields
-----------------

.. list-table::
   :header-rows: 1
   :widths: 20 26 54

   * - Field
     - Type
     - Description
   * - ``items``
     - ``char const *const *``
     - Array of ``nitem`` UTF-8 path segment strings from root to current location.
   * - ``nitem``
     - ``int``
     - Number of segments in ``items``.
   * - ``disabled``
     - ``bool``
     - Disables crumb and overflow clicks when ``true``.
   * - ``click``
     - ``XtkMsg``
     - Posted when any visible or overflow crumb is activated; ``msg.i`` is its zero-based index.
   * - ``version``
     - ``XtkModelVer``
     - Optional ``{ptr, revision}`` token for persistent ``items`` arrays.

See :doc:`navigation_view` for top-level app navigation and :doc:`/declarative/basics` for shared wrappers.
