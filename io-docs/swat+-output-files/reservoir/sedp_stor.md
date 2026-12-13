---
description: "Sediment phosphorus storage in the reservoir"
---

# sedp_stor

**Code reference:** `res(j)%sedp` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hydrograph_module.f90#L37)).

Sediment-bound organic phosphorus remaining in the reservoir on the reporting date. Incoming hydrographs, initialization, allocation transfers, irrigation withdrawals, seasonal/annual settling (`psetlr`), release export, and low-volume resets (`wbody%flo < 1.e-6`) all change this mass. [Nutrient settling and export](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/res_nutrient.f90#L35-L142)

**Unit:** kg.

The writer reports the current end-of-period storage snapshot in all four periods (`res(j)%sedp` or basin sum `bres%sedp`). [Individual period writes](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/reservoir_output.f90#L20-L85), [Basin aggregation](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/basin_reservoir_output.f90#L22-L97)

[Back to the output table](README.md).
