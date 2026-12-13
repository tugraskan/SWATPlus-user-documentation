---
description: "Nitrite nitrogen storage in the reservoir"
---

# no2_stor

**Code reference:** `res(j)%no2` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hydrograph_module.f90#L42)).

Nitrite nitrogen remaining in the reservoir on the reporting date. Incoming hydrographs, initialization, allocation transfers, irrigation withdrawals, soluble N settling (`nsolr`, `soln_stl_fr`), release export, and low-volume resets (`wbody%flo < 1.e-6`) all change this mass. [Nutrient settling and export](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/res_nutrient.f90#L35-L146)

**Unit:** kg.

The writer reports the current end-of-period storage snapshot in all four periods (`res(j)%no2` or basin sum `bres%no2`). [Individual period writes](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/reservoir_output.f90#L20-L85), [Basin aggregation](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/basin_reservoir_output.f90#L22-L97)

[Back to the output table](README.md).
