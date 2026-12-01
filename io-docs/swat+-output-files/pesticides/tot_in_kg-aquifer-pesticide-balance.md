---
description: "Total incoming routed recharge pesticide mass entering the aquifer (kg)."
---

# tot_in_kg

**Code reference:** `aqupst_d(j)%pest(ipest)%tot_in` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_pesticide_module.f90#L6); [daily input assignment](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_1d_control.f90#L313-L370)).

Total daily pesticide mass entering the 1-D aquifer from routed recharge hydrographs (`obcs(icmd)%hin(1)%pest(ipest)`). The 1-D control routine executes only when `ob(icmd)%dfn_tot == 0`; `aqupst_d` reports the routed mass directly and adds it to `cs_aqu(iaq)%pest(ipest)` before daily decay and mixing.

**Unit:** `kg` (inline comments in `aqupest_hdr` state `(mg)`, whereas the printed heading and routed hydrographs use `kg`).

Monthly and yearly rows report period totals via `aqupest_div` (which leaves `tot_in` summed rather than divided by days) while resetting `aqupst_y` / `baqupst_y` at year-end, and average-annual rows divide the accumulated yearly totals by `time%yrs_prt` ([division operator](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_pesticide_module.f90#L102-L121)). Monthly sums transfer only on `time%end_mo == 1`, omitting a trailing partial month from `_yr` and `_aa`, and `basin_aqu_pest_*` sums across aquifers ([basin writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_aqu_pest_output.f90#L30-L34)).

[Back to schema](aquifer-pesticide-balance.md).
