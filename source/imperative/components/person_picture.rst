=============
PersonPicture
=============

``xtk_avatar_create`` renders a circular user or group avatar displaying a profile photo, explicit or auto-derived initials, or a fallback silhouette, with an optional corner count or glyph badge. Register ``flux_controls_use(&flux_ctrl_avatar)``.

Basic Usage
-----------

Set ``w`` and ``h`` to the avatar diameter in DIPs. When ``src`` and ``initials`` are unset, ``PersonPicture`` automatically derives initials from ``.text`` (display name):

.. code-block:: c

   XtkLocalId av = xtk_avatar_create(txn, parent, &(XtkAvatarProps){
       .set = XTK_AVATAR_TEXT_MASK | XTK_AVATAR_W_MASK | XTK_AVATAR_H_MASK,
       .text = "Grace Hopper",
       .w = 48.0f,
       .h = 48.0f,
   });

Common Patterns
---------------

Profile photo with notification badge
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Pass an ``XtkResource`` from ``flux_image_respath`` as ``.src`` and attach either ``badgevalue`` (numeric count) or ``badgeglyph`` (status icon):

.. code-block:: c

   XtkResource photo = flux_image_respath("assets/user.png");

   xtk_avatar_create(txn, parent, &(XtkAvatarProps){
       .set = XTK_AVATAR_SRC_MASK | XTK_AVATAR_TEXT_MASK |
              XTK_AVATAR_BADGEVALUE_MASK | XTK_AVATAR_BADGETEXT_MASK |
              XTK_AVATAR_W_MASK | XTK_AVATAR_H_MASK,
       .src = photo,
       .text = "Alan Turing",
       .badgevalue = 3,
       .badgetext = "3 unread messages",
       .w = 64.0f,
       .h = 64.0f,
   });

Team or group avatar
~~~~~~~~~~~~~~~~~~~~

Set ``group = true`` to render the multi-person group glyph when no photo or initials are set:

.. code-block:: c

   xtk_avatar_create(txn, parent, &(XtkAvatarProps){
       .set = XTK_AVATAR_GROUP_MASK | XTK_AVATAR_TEXT_MASK |
              XTK_AVATAR_W_MASK | XTK_AVATAR_H_MASK,
       .group = true,
       .text = "Core Runtime Team",
       .w = 48.0f,
       .h = 48.0f,
   });

Props & Events
--------------

``xtk_avatar_create`` accepts ``XtkAvatarProps`` (``XTK_AVATAR_*_MASK``) and exposes no custom events. Note that the control token is ``avatar`` (``xtk_avatar_create`` / ``xtk_avatar_set*`` / ``&flux_ctrl_avatar``). For shared layout and accessibility fields, see :doc:`/imperative/transactions_and_events`.

.. list-table::
   :header-rows: 1
   :widths: 34 20 46

   * - Field / Setter
     - Type
     - Description
   * - ``text`` / ``xtk_avatar_settext``
     - ``char const *``
     - Display name used for accessibility and automatic initials derivation.
   * - ``initials`` / ``xtk_avatar_setinitials``
     - ``char const *``
     - Explicit 1–3 character initials override when ``src`` is unset.
   * - ``src`` / ``xtk_avatar_setsrc``
     - ``XtkResource``
     - Circular profile photo resource from ``flux_image_respath``.
   * - ``group`` / ``xtk_avatar_setgroup``
     - ``bool``
     - Displays the group silhouette icon when ``src`` and ``initials`` are unset.
   * - ``badgevalue`` / ``xtk_avatar_setbadgevalue``
     - ``int32_t``
     - Numeric count rendered in the corner badge (``> 0``).
   * - ``badgeglyph`` / ``xtk_avatar_setbadgeglyph``
     - ``char const *``
     - Named glyph rendered in the corner badge when ``badgevalue == 0``.
   * - ``badgeimage`` / ``xtk_avatar_setbadgeimage``
     - ``XtkResource``
     - Custom image resource rendered inside the corner badge.
   * - ``badgetext`` / ``xtk_avatar_setbadgetext``
     - ``char const *``
     - Screen-reader announcement text describing the corner badge.
