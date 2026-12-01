---
description: "Sediment phosphorus storage in the reservoir"
---

# sedp_stor

**Code reference:** `res(j)%sedp` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L35)).

Sediment-bound organic phosphorus remaining in the reservoir on the reporting date. Incoming hydrographs, initialization, allocation transfers, irrigation withdrawals, seasonal/annual settling (`psetlr`), release export, and low-volume resets (`wbody%flo < 1.e-6`) all change this mass. [Nutrient settling and export](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_nutrient.f90#L35-L142)

**Unit:** kg.

The writer reports the current end-of-period storage snapshot in all four periods (`res(j)%sedp` or basin sum `bres%sedp`). [Individual period writes](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/reservoir_output.f90#L20-L85), [Basin aggregation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_reservoir_output.f90#L22-L97)

[Back to the output table](README.md).
