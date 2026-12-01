---
description: "Area of the reservoir"
---

# area

**Code reference:** `res_wat_d(j)%area_ha` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/water_body_module.f90#L8)).

Area of the reservoir.

**Unit:** ha.

The controller reports the surface area updated from storage after the day's water balance. The basin daily value sums reservoir areas. Monthly area divides the sum of daily areas by calendar month length, yearly area divides the sum of completed monthly means by `12.` (understating partial years), and average annual divides the yearly areas by `time%yrs_prt`. [Area update](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_control.f90#L202-L206), [Individual aggregation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/reservoir_output.f90#L31-L85), [Basin aggregation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_reservoir_output.f90#L27-L98)

[Back to the output table](README.md).
