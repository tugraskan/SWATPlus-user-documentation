---
description: "Organic nitrogen storage in the reservoir"
---

# orgn_stor

**Code reference:** `res(j)%orgn` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hydrograph_module.f90#L36)).

Organic nitrogen remaining in the reservoir on the reporting date. Incoming hydrographs, initialization, allocation transfers, irrigation withdrawals, seasonal/annual settling (`nsetlr`), release export, and low-volume resets (`wbody%flo < 1.e-6`) all change this mass. [Nutrient settling and export](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/res_nutrient.f90#L35-L141)

**Unit:** kg.

The writer reports the current end-of-period storage snapshot in all four periods (`res(j)%orgn` or basin sum `bres%orgn`). [Individual period writes](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/reservoir_output.f90#L20-L85), [Basin aggregation](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/basin_reservoir_output.f90#L22-L97)

[Back to the output table](README.md).
