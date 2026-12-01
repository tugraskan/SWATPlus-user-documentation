---
description: "Phosphorus in fertilizer and manure applications"
---

# fertp

**Code reference:** `bnb_d%fertp` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L87)).

Total mineral and organic phosphorus added during the day by fertilizer applications (`pl_fert`), manure applications including grazing manure (`pl_manure` via `manu` or `pl_graze`), and direct wetland fertilization (`pl_fert_wet`). Grazing manure P is therefore counted in both `grzp` and `fertp`. [Fertilizer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/pl_fert.f90#L144-L147), [Manure](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/pl_manure.f90#L179-L182), [Grazing](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/pl_graze.f90#L91-L95), [Wetland](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/pl_fert_wet.f90#L71-L77).

**Unit:** kg P/ha for daily, monthly, and yearly rows; kg P/ha/year for average-annual rows (units line prints `kgha`).

See [spatial and time aggregation](README.md#spatial-and-time-aggregation) for how daily values are combined.

[Back to the output table](README.md).
