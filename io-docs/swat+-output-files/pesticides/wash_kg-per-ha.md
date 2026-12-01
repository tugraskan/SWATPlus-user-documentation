---
description: "Pesticide washed off plant foliage to surface soil (last qualifying plant) in HRU output (kg/ha)."
---

# wash_kg/ha

**Code reference:** `hpestb_d(j)%pest(ipest)%wash` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_ls_pesticide_module.f90#L19); [wash-off assignment](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/pest_washp.f90#L26-L39)).

Pesticide washed from the last qualifying plant in the daily wash-off loop. Each qualifying plant transfers `wash_off * pl_on` into surface soil layer 1, and each assignment overwrites `hpestb_d(j)%pest(k)%wash` rather than summing across plants.

**Unit:** `kg/ha`.

Monthly and yearly rows report period totals (omitting a trailing partial month in `_yr` and `_aa`), and average-annual rows divide the accumulated total by `time%yrs_prt` ([division operator](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_ls_pesticide_module.f90#L164); [averaging operator](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_ls_pesticide_module.f90#L189)). In `basin_ls_pest_*`, values are unweighted HRU sums and `bpestb_y` is not reset at year-end ([period rules](hru-landscape-pesticide-balance.md#reporting-periods)).

[Back to schema](hru-landscape-pesticide-balance.md).
