---
description: "Nitrogen added to plant biomass via fixation"
---

# fixn

**Code reference:** `bnb_d%fixn` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L88)), `hnb_d(j)%fixn` ([HRU assignment](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_control.f90#L783)).

`pl_nup` calls `pl_nfix` when the plant fixation coefficient `pldb(idp)%nfix_co` exceeds `1.e-6`. Fixation depends on unmet N demand `uno3l`, soil water factor `fxw`, soil nitrate factor `fxn`, and growth stage factor `fxg`, capped by `uno3l` and `bsn_prm%nfixmx`. The printed diagnostic stores the final daily value of the module-level scalar `fixn` at the end of `hru_control`: a later fixing plant overwrites `fixn` instead of summing across plants, and a non-fixing plant call (`nfix_co <= 1.e-6`) with unmet demand re-adds the preceding `fixn` scalar to `nplnt(j)`. [Daily initialization](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/varinit.f90#L98), [Fixation calculation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/pl_nfix.f90#L47-L87), [Uptake call and addition](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/pl_nup.f90#L91-L100).

**Unit:** kg N/ha for daily, monthly, and yearly rows; kg N/ha/year for average-annual rows (units line prints `kgha`).

See [spatial and time aggregation](README.md#spatial-and-time-aggregation) for how daily values are combined.

[Back to the output table](README.md).
