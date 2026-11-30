---
description: "Routing unit object name (ob(iob)%name)"
---

# name

**Code reference:** `ob(iob)%name` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L335); [`ru_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_output.f90#L16-L61)).

`name` reports the routing unit object name stored in `ob(iob)%name` for object index `iob = sp_ob1%ru + iru - 1` (populated from `rout_unit.con` / `rout_unit.def`).

This identifier column has no physical unit (blank in `.csv` units headers; collapsed out of `.txt` units headers).

[Back to the output table](README.md).
