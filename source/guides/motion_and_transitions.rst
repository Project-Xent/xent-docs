Motion & Transitions
====================

Xent provides four kinds of native animations so UI state changes and page
switches feel smooth without manual frame timers.

1. Implicit Property Transitions
--------------------------------

When you animate a visual property—opacity, translation, scale, rotation,
background color, border color, or corner radius—changing that property from one
value to another tweens smoothly over the duration you choose instead of jumping
in a single frame.

Good fits: expanding cards, hover/selection highlights, sliding drawers, and
toggling visual states.

2. Enter & Exit Theme Transitions
---------------------------------

Theme transitions play automatically when an element mounts into or unmounts
from the UI tree:

- ``ENTRANCE`` — Subtle slide-and-fade when a section appears.
- ``ADD_DELETE`` / ``REORDER`` — List or grid items entering, leaving, or
  shifting position.
- ``CONTENT`` — Swapping content inside an existing container.
- ``POPUP`` — Floating surfaces and overlays.

3. Page Transitions (``Frame``)
-------------------------------

Wrap your active route or ``NavigationView`` page inside a ``Frame`` control and
give each route an integer ``page_key``. Whenever ``page_key`` changes,
``Frame`` animates between the outgoing and incoming pages:

- ``ENTRANCE`` — Default fade-and-rise for top-level navigation.
- ``SLIDE_RIGHT`` / ``SLIDE_LEFT`` — Lateral slide for sibling tabs or top nav
  items (reverses automatically when ``is_back`` is true).
- ``DRILL_IN`` — Zoom-in for master-to-detail navigation.
- ``SUPPRESS`` — Instant switch with no animation.

4. Connected Animations
-----------------------

Tag an element on Page A (for example, an album thumbnail) and an element on
Page B (the full header banner) with the same string key, such as
``"album-cover"``. When navigating from Page A to Page B, the visual flies
smoothly from the source bounds to the destination bounds:

- ``GRAVITY`` — Natural arc with slight dip (recommended for cards and media).
- ``DIRECT`` — Straight line between source and destination.
- ``BASIC`` — Cross-fade and scale.

Respecting System Reduced Motion
--------------------------------

``fluxent`` checks the Windows *"Animation effects"* accessibility setting
automatically. When the user turns OS animations off, transitions skip
interpolation and snap directly to their target state. You can check or override
this setting in code via ``<fluxent/flux_theme.h>``:

.. code-block:: c

   #include <fluxent/flux_theme.h>

   bool enabled = flux_animations_enabled();

Where to Write It
-----------------

- **Declarative**: Attach ``xtk_style``, ``xtk_motion``, and ``xtk_connected`` in
  :doc:`/declarative/layout_and_motion`, and wrap pages with
  :doc:`/declarative/components/frame`.
- **Imperative**: Configure ``flux_motion_*`` in
  :doc:`/imperative/transactions_and_events`, and use
  :doc:`/imperative/components/frame` for page transitions.
