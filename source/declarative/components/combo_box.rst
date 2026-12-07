ComboBox
========

``xtk_combo`` presents a compact drop-down button that opens a scrollable list of options, with optional inline text entry — register ``flux_controls_use(&flux_ctrl_combo)``.

Basic Usage
-----------

.. code-block:: c

   static char const *const kFormats[] = {"PNG", "JPEG", "WebP", "SVG"};

   XtkEl *picker = xtk_combo(
       ui,
       "Select a format",
       (XtkComboDesc){
           .items  = kFormats,
           .nitem  = 4,
           .sel    = m->format_index,
           .select = xtk_msg(MSG_FORMAT),
       }
   );

Common Patterns
---------------

Editable ComboBox
~~~~~~~~~~~~~~~~~

Set ``.editable = true`` to let users either pick a predefined item (posting ``msg.i`` to ``.select``) or type any custom value and press ``Enter`` (posting a temporary ``char const *`` in ``msg.ptr`` to ``.submit``):

.. code-block:: c

   static char const *const kPresets[] = {"50%", "100%", "150%", "200%"};

   XtkEl *zoom = xtk_combo(
       ui,
       "Zoom level",
       (XtkComboDesc){
           .items    = kPresets,
           .nitem    = 4,
           .sel      = m->zoom_sel,
           .editable = true,
           .content  = m->zoom_custom,
           .select   = xtk_msg(MSG_ZOOM_PRESET),
           .submit   = xtk_msg(MSG_ZOOM_CUSTOM),
       }
   );

Caching Large Static Option Lists
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When ``items`` points to a long static or model-owned array (such as installed font families), attach ``.version = {.ptr = kFonts, .revision = 1}`` so ``xtk_combo`` skips duplicating and diffing the string array on subsequent frames.

Descriptor Fields
-----------------

The ``placeholder`` argument to ``xtk_combo(ui, placeholder, desc)`` is displayed when ``sel < 0`` (and ``content`` is empty in editable mode).

.. list-table::
   :header-rows: 1
   :widths: 20 26 54

   * - Field
     - Type
     - Description
   * - ``items``
     - ``char const *const *``
     - Array of ``nitem`` UTF-8 option strings.
   * - ``nitem``
     - ``int``
     - Number of entries in ``items``.
   * - ``sel``
     - ``int``
     - Zero-based selected item index, or ``-1`` when nothing is selected.
   * - ``editable``
     - ``bool``
     - Turns the combo box into a hybrid text box + dropdown list when ``true``.
   * - ``content``
     - ``char const *``
     - Optional text displayed in editable mode.
   * - ``select``
     - ``XtkMsg``
     - Posted when an item is chosen from the list; ``msg.i`` is the zero-based index.
   * - ``submit``
     - ``XtkMsg``
     - Posted on ``Enter`` in editable mode; ``msg.ptr`` holds the submitted ``char const *``.
   * - ``version``
     - ``XtkModelVer``
     - Optional ``{ptr, revision}`` token for persistent ``items`` arrays.

See :doc:`/declarative/basics` for shared sizing and accessibility wrappers.
