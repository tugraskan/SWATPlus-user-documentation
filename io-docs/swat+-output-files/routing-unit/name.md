---
description: "Routing unit object name (ob(iob)%name)"
---

# name

**Code reference:** `ob(iob)%name` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L337); [`ru_output.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/ru_output.f90#L16-L61)).

`name` reports the routing unit object name stored in `ob(iob)%name` for object index `iob = sp_ob1%ru + iru - 1` (populated from `rout_unit.con` / `rout_unit.def`).

This identifier column has no physical unit (blank in `.csv` units headers; collapsed out of `.txt` units headers).

[Back to the output table](README.md).
