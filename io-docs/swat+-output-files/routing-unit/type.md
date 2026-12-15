---
description: "Routing unit object type (ob(iob)%typ)"
---

# type

**Code reference:** `ob(iob)%typ` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L338); [`ru_output.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/ru_output.f90#L16-L61)).

`type` reports the SWAT+ object type string stored in `ob(iob)%typ` for `iob = sp_ob1%ru + iru - 1`, which is `"ru"` for routing units.

This identifier column has no physical unit (blank in `.csv` units headers; collapsed out of `.txt` units headers).

[Back to the output table](README.md).
