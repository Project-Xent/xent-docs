HyperlinkButton
===============

``xtk_link`` renders an accent-colored link button that opens a URI through the OS shell or posts an application message — register ``flux_controls_use(&flux_ctrl_link)``.

Basic Usage
-----------

.. code-block:: c

   XtkEl *docs_link = xtk_link(
       ui,
       "Project Xent on GitHub",
       (XtkHyperlinkDesc){
           .url = "https://github.com/Project-Xent",
       }
   );

Common Patterns
---------------

In-App Navigation Link
~~~~~~~~~~~~~~~~~~~~~~

Leave ``.url = NULL`` and bind ``.click`` when you want hyperlink styling that triggers an internal state change instead of launching an external browser:

.. code-block:: c

   XtkEl *privacy_link = xtk_link(
       ui,
       "View privacy settings",
       (XtkHyperlinkDesc){
           .click = xtk_msg_i(MSG_NAVIGATE, PAGE_PRIVACY),
       }
   );

Disabled Link
~~~~~~~~~~~~~

Set ``.disabled = true`` to prevent navigation and render the link in its disabled theme brush:

.. code-block:: c

   XtkEl *offline = xtk_link(
       ui,
       "Open cloud dashboard",
       (XtkHyperlinkDesc){
           .url      = "https://example.com",
           .disabled = !m->online,
       }
   );

Descriptor Fields
-----------------

The ``label`` argument to ``xtk_link(ui, label, desc)`` sets the visible link text.

.. list-table::
   :header-rows: 1
   :widths: 20 20 60

   * - Field
     - Type
     - Description
   * - ``url``
     - ``char const *``
     - Optional URI opened via the system default handler when clicked.
   * - ``disabled``
     - ``bool``
     - Disables pointer and keyboard activation when ``true``.
   * - ``click``
     - ``XtkMsg``
     - Optional message posted to ``update()`` when activated.

See :doc:`/declarative/basics` for shared accessibility and focus wrappers.
