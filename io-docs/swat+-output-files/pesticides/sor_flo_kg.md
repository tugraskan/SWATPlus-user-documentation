---
description: "Sorbed pesticide leaving with groundwater flow (always zero in 1-D aquifer output) (kg)."
---

# sor_flo_kg

**Code reference:** `aqupst_d(j)%pest(ipest)%sor_flo` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_pesticide_module.f90#L8); [output assignment](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_1d_control.f90#L373)).

Hardcoded placeholder for sorbed groundwater pesticide export. In [`aqu_1d_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_1d_control.f90#L371-L373), all groundwater pesticide export is treated as dissolved (`frsol = 1`), so `sor_flo` is explicitly assigned `0.` on every step and remains `0.` across daily, monthly, yearly, average-annual, and basin outputs.

**Unit:** `kg`.

See [sol_flo_kg](sol_flo_kg.md) and [sol_perc_kg](sol_perc_kg.md) for active groundwater and seepage pesticide exports.

[Back to schema](aquifer-pesticide-balance.md).
