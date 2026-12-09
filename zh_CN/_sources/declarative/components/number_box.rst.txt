NumberBox
=========

``xtk_number`` provides a numeric text box with range clamping, step buttons, mouse-wheel stepping, and Up/Down arrow support — register ``flux_controls_use(&flux_ctrl_number)``.

Basic Usage
-----------

.. code-block:: c

   // Inside update():
   case MSG_QTY:
       m->quantity = msg.d;
       break;

   // Inside view():
   XtkEl *qty = xtk_number(
       ui,
       (XtkNumberDesc){
           .min    = 0.0,
           .max    = 100.0,
           .step   = 1.0,
           .value  = m->quantity,
           .change = xtk_msg(MSG_QTY),
       }
   );

Common Patterns
---------------

Fractional Step Without Spin Buttons
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Set ``.hide_spin = true`` for compact numeric fields where users type directly or step with the arrow keys:

.. code-block:: c

   XtkEl *scale_input = xtk_sized(
       xtk_number(
           ui,
           (XtkNumberDesc){
               .min       = 0.25,
               .max       = 4.0,
               .step      = 0.25,
               .value     = m->zoom_scale,
               .hide_spin = true,
               .change    = xtk_msg(MSG_ZOOM_SCALE),
           }
       ),
       120.0f,
       NAN
   );

Unbounded Range
~~~~~~~~~~~~~~~

When both ``.min`` and ``.max`` are left at ``0.0``, ``xtk_number`` defaults to the full ``double`` range (``-DBL_MAX``..``DBL_MAX``) with ``.step = 1.0``. To clamp between ``0.0`` and a positive ``max``, set ``.max`` explicitly (or set a negative ``.min`` when ``.max`` is ``0.0``).

Descriptor Fields
-----------------

.. list-table::
   :header-rows: 1
   :widths: 20 20 60

   * - Field
     - Type
     - Description
   * - ``min``, ``max``
     - ``double``
     - Minimum and maximum allowed values (unbounded when both are ``0.0``).
   * - ``step``
     - ``double``
     - Increment applied by spin buttons, arrow keys, and mouse wheel (defaults to ``1.0`` when ``0.0``).
   * - ``value``
     - ``double``
     - Current numeric value.
   * - ``disabled``
     - ``bool``
     - Disables input and spin buttons when ``true``.
   * - ``hide_spin``
     - ``bool``
     - Hides the inline increment/decrement buttons when ``true``.
   * - ``change``
     - ``XtkMsg``
     - Posted when a new value is committed or stepped; ``msg.d`` holds the ``double`` value.

See :doc:`/declarative/basics` for shared accessibility and layout wrappers.
