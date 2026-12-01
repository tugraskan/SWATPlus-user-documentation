---
description: "Flow out of the reservoir"
---

# flo_out

**Code reference:** `res_out_d(j)%flo` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L32)).

Flow out of the reservoir.

**Unit:** m3.

Routed release water volume (capped at available storage plus precipitation; excluding evaporation, seepage, allocation withdrawals, and direct irrigation withdrawals). Monthly and yearly rows sum completed months, and average annual divides yearly outflow volumes by `time%yrs_prt`. Basin rows sum reservoir outflows. [Release cap and record](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_control.f90#L181-L255), [Individual periods](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/reservoir_output.f90#L30-L85), [Basin aggregation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_reservoir_output.f90#L25-L98)

[Back to the output table](README.md).
