---
description: "Routing unit object type (ob(iob)%typ)"
---

# type

**Code reference:** `ob(iob)%typ` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L336); [`ru_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_output.f90#L16-L61)).

`type` reports the SWAT+ object type string stored in `ob(iob)%typ` for `iob = sp_ob1%ru + iru - 1`, which is `"ru"` for routing units.

This identifier column has no physical unit (blank in `.csv` units headers; collapsed out of `.txt` units headers).

[Back to the output table](README.md).
