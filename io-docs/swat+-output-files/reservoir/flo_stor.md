---
description: "Flow storage in the reservoir"
---

# flo_stor

**Code reference:** `res(j)%flo` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hydrograph_module.f90#L34)).

Flow storage in the reservoir.

**Unit:** m3.

Stored water volume on the reporting date. Monthly, yearly, and average-annual rows still print the instantaneous current storage record `res(j)`. The basin row sums the reservoirs' current stored volumes. Direct allocation transfers and HRU/paddy irrigation withdrawals also modify stored volume outside the routed inflow/outflow columns. [Individual period writes](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/reservoir_output.f90#L20-L85), [Basin aggregation](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/basin_reservoir_output.f90#L21-L39), [Water balance](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/res_control.f90#L178-L199)

[Back to the output table](README.md).
