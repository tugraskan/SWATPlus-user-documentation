---
description: "Organic-nitrogen component under a mismatched phosphorus heading"
---

# orgp

**Code reference:** `aqu_d(iaq)%orgn` ([declaration and default](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aquifer_module.f90#L47); [mismatched header/unit](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aquifer_module.f90#L123)).

The printed `orgp` position writes `aqu_d%orgn`, not organic phosphorus. Its declaration describes it as static organic nitrogen while annotating its unit as `kg/ha P`, and the printed heading (`orgp`) and unit (`kg/ha_P`) imply phosphorus ([units definition](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aquifer_module.f90#L151)).

**Unit:** unresolved source unit. In SWAT+ dev (`aa4179fe`), `aqu_d%orgn` is never assigned in [`aqu_initial`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_initial.f90#L172-L188), [`aqu_1d_control`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_1d_control.f90#L1-L414), or any other routine, so it remains at its `0.` default and the `orgp` column always outputs `0.000` (consistent with `Osu_1hru` simulation results).

The `+`, `/`, and `*` operators sum, divide, and area-weight `orgn` like an exchange flux ([operators](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aquifer_module.f90#L175-L242)).

[Back to the output table](README.md).
