=========
Hyperlink
=========

``xtk_link_create`` renders an accent-colored hyperlink button that opens a URI or runs an in-app callback. Register ``flux_controls_use(&flux_ctrl_link)``.

Basic Usage
-----------

When ``.url`` is set, activating the link launches the URI through the operating system shell and also fires any subscribed ``xtk_link_oninvoke`` handler:

.. code-block:: c

   XtkLocalId docs = xtk_link_create(txn, parent, &(XtkLinkProps){
       .set = XTK_LINK_TEXT_MASK | XTK_LINK_URL_MASK,
       .text = "Read the documentation",
       .url = "https://example.com/docs",
   });

Common Patterns
---------------

In-app navigation link
~~~~~~~~~~~~~~~~~~~~~~

Omit ``.url`` and subscribe to ``xtk_link_oninvoke`` when a link navigates to another page or opens a dialog inside your app:

.. code-block:: c

   static uint32_t on_view_license(void *user, XtkEvent const *e) {
       (void)e;
       AppState *st = user;
       xtk_dialog_setopen(&st->scene, st->license_dialog, true, (XtkChangeStamp){0});
       return XTK_EVENT_HANDLED;
   }

   XtkLocalId link = xtk_link_create(txn, parent, &(XtkLinkProps){
       .set = XTK_LINK_TEXT_MASK,
       .text = "View license terms",
   });
   xtk_link_oninvoke(txn, xtk_ref_local(link), on_view_license, state);

Updating link target at runtime
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Use ``xtk_link_settext`` and ``xtk_link_seturl`` to point an existing link control at a different destination:

.. code-block:: c

   xtk_link_settext(scene, link_ctrl, "Open release notes", 0, (XtkChangeStamp){0});
   xtk_link_seturl(scene, link_ctrl, "https://example.com/releases", 0, (XtkChangeStamp){0});

Props & Events
--------------

``xtk_link_create`` accepts ``XtkLinkProps`` (``XTK_LINK_*_MASK``). For shared layout and accessibility fields, see :doc:`/imperative/transactions_and_events`.

.. list-table::
   :header-rows: 1
   :widths: 28 24 48

   * - Field / Setter
     - Type
     - Description
   * - ``text`` / ``xtk_link_settext``
     - ``char const *``
     - Visible link label.
   * - ``url`` / ``xtk_link_seturl``
     - ``char const *``
     - Optional external URI opened via the OS shell when invoked.
   * - ``enabled`` / ``xtk_link_setenabled``
     - ``bool``
     - Enables or disables pointer and keyboard activation.

.. list-table::
   :header-rows: 1
   :widths: 34 22 44

   * - Event Hook
     - Payload
     - Description
   * - ``xtk_link_oninvoke``
     - ``NONE``
     - Fires when the link is clicked or activated via keyboard.
