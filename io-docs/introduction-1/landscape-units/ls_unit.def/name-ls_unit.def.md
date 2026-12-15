---
description: Name of the Landscape Unit
---

# name (ls\_unit.def)

**Code reference:** `lsu_out(i)%name` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/calibration_data_module.f90#L194), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/lsu_read_elements.f90#L70)).

Name of the Landscape Unit (`character(len=16)`, struct default `"basin"`). SWAT+ writes `lsu_out(ilsu)%name` to daily, monthly, yearly, and average-annual LSU output files (`lsunit_wb_*`, `lsunit_nb_*`, `lsunit_ls_*`, `lsunit_pw_*`) in [`lsu_output.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/lsu_output.f90#L95-L279), and does not use it in physical calculations.
