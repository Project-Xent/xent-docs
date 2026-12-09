PersonPicture
=============

``xtk_avatar`` renders a circular avatar showing a profile photo, initials derived from a display name, explicit initials, or a person/group placeholder glyph, with an optional corner badge — register ``flux_controls_use(&flux_ctrl_avatar)``.

Basic Usage
-----------

.. code-block:: c

   XtkEl *user = xtk_avatar(
       ui,
       (XtkPersonPictureDesc){
           .display_name = "Ada Lovelace",
           .size         = 48.0f,
       }
   );

Common Patterns
---------------

Photo, Explicit Initials, and Group Mode
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

``xtk_avatar`` picks its primary content in priority order: ``.image`` (loaded via ``flux_image_respath``), explicit ``.initials``, initials extracted automatically from ``.display_name``, a group icon when ``.is_group = true``, or a single-person silhouette:

.. code-block:: c

   XtkEl *avatars = xtk_row(
       ui,
       (XtkStackDesc){.gap = 16, .align = XENT_FLEX_ALIGN_CENTER},
       xtk_kids(
           xtk_avatar(ui, (XtkPersonPictureDesc){
               .display_name = "Grace Hopper",
               .image        = flux_image_respath("assets/grace.png"),
               .size         = 48.0f,
           }),
           xtk_avatar(ui, (XtkPersonPictureDesc){.initials = "AT", .size = 48.0f}),
           xtk_avatar(ui, (XtkPersonPictureDesc){.is_group = true, .size = 48.0f})
       )
   );

Numeric, Glyph, and Image Badges
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Attach a status or unread indicator on the bottom-right corner using ``.badge_number``, ``.badge_glyph``, or ``.badge_image``, and describe the badge for screen readers with ``.badge_text``:

.. code-block:: c

   XtkEl *unread = xtk_avatar(
       ui,
       (XtkPersonPictureDesc){
           .display_name = "Alan Turing",
           .badge_number = m->unread_messages,
           .badge_text   = "unread messages",
           .size         = 64.0f,
       }
   );

   XtkEl *status = xtk_avatar(
       ui,
       (XtkPersonPictureDesc){
           .display_name = "Katherine Johnson",
           .badge_glyph  = "Mail",
           .size         = 64.0f,
       }
   );

Descriptor Fields
-----------------

.. list-table::
   :header-rows: 1
   :widths: 22 22 56

   * - Field
     - Type
     - Description
   * - ``display_name``
     - ``char const *``
     - Full name used for automatic initials and UI Automation accessible naming.
   * - ``initials``
     - ``char const *``
     - Explicit initials override displayed when ``image`` is unset.
   * - ``image``
     - ``XtkResource``
     - Optional profile image handle from ``flux_image_respath``.
   * - ``size``
     - ``float``
     - Avatar diameter in DIPs (defaults to ``96.0f`` when ``<= 0.0f``).
   * - ``is_group``
     - ``bool``
     - Displays the multi-person group glyph when no photo or initials are present.
   * - ``badge_number``
     - ``int32_t``
     - Positive count shown in a numeric corner badge (``0`` hides the number badge).
   * - ``badge_glyph``
     - ``char const *``
     - Optional Fluent icon name or UTF-8 glyph shown in the corner badge.
   * - ``badge_image``
     - ``XtkResource``
     - Optional image resource shown inside the corner badge.
   * - ``badge_text``
     - ``char const *``
     - Accessible description of the badge content for UI Automation (for example ``"messages"``).
