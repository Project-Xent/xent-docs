========
Progress
========

``xtk_progress_create`` renders a horizontal determinate or indeterminate progress bar, while ``xtk_progressring_create`` renders a circular activity spinner or radial progress arc. Register ``flux_controls_use(&flux_ctrl_progress)`` or ``flux_controls_use(&flux_ctrl_progressring)``.

Basic Usage
-----------

Both controls accept ``XtkProgressProps`` (``XTK_PROGRESS_*_MASK``):

.. code-block:: c

   XtkLocalId bar = xtk_progress_create(txn, parent, &(XtkProgressProps){
       .set = XTK_PROGRESS_MIN_MASK | XTK_PROGRESS_MAX_MASK |
              XTK_PROGRESS_VALUE_MASK | XTK_PROGRESS_W_MASK,
       .min = 0.0f,
       .max = 100.0f,
       .value = 42.0f,
       .w = 260.0f,
   });

Common Patterns
---------------

Paused, error, and indeterminate bars
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Switch ``state`` to ``XTK_PROGRESS_PAUSED`` (caution yellow) or ``XTK_PROGRESS_ERROR`` (error red) when a job stalls, or set ``indeterminate = true`` when total work is unknown:

.. code-block:: c

   xtk_progress_setstate(scene, bar_ctrl, XTK_PROGRESS_PAUSED, (XtkChangeStamp){0});

   // Indeterminate bar
   xtk_progress_create(txn, parent, &(XtkProgressProps){
       .set = XTK_PROGRESS_INDETERMINATE_MASK | XTK_PROGRESS_W_MASK,
       .indeterminate = true,
       .w = 260.0f,
   });

ProgressRing spinner and determinate ring
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Set ``w`` and ``h`` to control the ring diameter, ``indeterminate = true`` for an animated spinner, and ``active = false`` to stop and hide the ring when idle:

.. code-block:: c

   XtkLocalId ring = xtk_progressring_create(txn, parent, &(XtkProgressProps){
       .set = XTK_PROGRESS_INDETERMINATE_MASK | XTK_PROGRESS_ACTIVE_MASK |
              XTK_PROGRESS_W_MASK | XTK_PROGRESS_H_MASK,
       .indeterminate = true,
       .active = true,
       .w = 32.0f,
       .h = 32.0f,
   });

   // Stop spinner when task completes
   xtk_progressring_setactive(scene, ring_ctrl, false, (XtkChangeStamp){0});

Props & Events
--------------

``xtk_progress_create`` and ``xtk_progressring_create`` share ``XtkProgressProps`` (``XTK_PROGRESS_*_MASK``) and expose no custom events. For shared layout and accessibility fields, see :doc:`/imperative/transactions_and_events`.

.. list-table::
   :header-rows: 1
   :widths: 36 20 44

   * - Field / Setter
     - Type
     - Description
   * - ``min``, ``max``, ``value``
     - ``float``
     - Range bounds (defaults ``0.0f..100.0f``) and current progress value.
   * - ``indeterminate`` / ``setindeterminate``
     - ``bool``
     - Plays continuous indeterminate animation instead of a ``value`` fraction.
   * - ``state`` / ``setstate``
     - ``XtkProgressState``
     - ``XTK_PROGRESS_NORMAL``, ``XTK_PROGRESS_PAUSED``, or ``XTK_PROGRESS_ERROR``.
   * - ``active`` / ``xtk_progressring_setactive``
     - ``bool``
     - Starts or stops rendering on ``ProgressRing`` (``true`` by default).
   * - ``pl``, ``pt``, ``pr``, ``pb``, ``border_width``
     - ``float``
     - Track inset padding and border thickness overrides on ``ProgressBar``.
