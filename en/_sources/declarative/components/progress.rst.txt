ProgressBar & ProgressRing
==========================

Show determinate completion percentages or indeterminate background activity with ``xtk_progress`` (register ``flux_controls_use(&flux_ctrl_progress)``) and ``xtk_progressring`` (register ``flux_controls_use(&flux_ctrl_progressring)``).

Basic Usage
-----------

.. code-block:: c

   XtkEl *bar  = xtk_progress(ui, (XtkProgressDesc){.value = m->percent});
   XtkEl *ring = xtk_progressring(ui, (XtkProgressDesc){.value = m->percent});

Common Patterns
---------------

Indeterminate Activity and Paused / Error States
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Set ``.indeterminate = true`` when total duration is unknown. ``xtk_progress`` also supports ``XTK_PROGRESS_PAUSED`` and ``XTK_PROGRESS_ERROR`` visual states in both determinate and indeterminate modes:

.. code-block:: c

   XtkEl *bars = xtk_column(
       ui,
       (XtkStackDesc){.gap = 12, .align = XENT_FLEX_ALIGN_STRETCH},
       xtk_kids(
           xtk_progress(ui, (XtkProgressDesc){.indeterminate = true}),
           xtk_progress(ui, (XtkProgressDesc){.value = 65.0f, .state = XTK_PROGRESS_PAUSED}),
           xtk_progress(ui, (XtkProgressDesc){.value = 65.0f, .state = XTK_PROGRESS_ERROR})
       )
   );

Sizing and Stopping ``ProgressRing``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Resize a ``ProgressRing`` with ``xtk_sized``, and set ``.inactive = true`` to stop spinning and hide an indeterminate ring without unmounting its layout slot:

.. code-block:: c

   XtkEl *spinner = xtk_sized(
       xtk_progressring(
           ui,
           (XtkProgressDesc){
               .indeterminate = true,
               .inactive      = !m->is_loading,
           }
       ),
       24.0f,
       24.0f
   );

Descriptor Fields
-----------------

Both ``xtk_progress(ui, desc)`` and ``xtk_progressring(ui, desc)`` accept ``XtkProgressDesc``:

.. list-table::
   :header-rows: 1
   :widths: 22 24 54

   * - Field
     - Type
     - Description
   * - ``value``
     - ``float``
     - Current progress value within ``[min, max]``.
   * - ``min``, ``max``
     - ``float``
     - Range bounds (``max`` defaults to ``100.0f`` when left at ``0.0f``).
   * - ``indeterminate``
     - ``bool``
     - Plays continuous indeterminate animation instead of a percentage fill.
   * - ``state``
     - ``XtkProgressState``
     - ``XTK_PROGRESS_NORMAL`` (default), ``XTK_PROGRESS_PAUSED``, or ``XTK_PROGRESS_ERROR`` (``xtk_progress``).
   * - ``inactive``
     - ``bool``
     - Halts and hides ``xtk_progressring`` when ``true``.
   * - ``padding``
     - ``XentInsets``
     - Optional track padding on ``xtk_progress``.
   * - ``border_width``
     - ``float``
     - Optional track border thickness on ``xtk_progress``.

See :doc:`/declarative/basics` for attaching ``XtkAutomation`` live-region or status descriptions.
