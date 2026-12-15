---
description: "Temperature in the storage, inflow and outflow blocks"
---

# temp_stor, temp_in, temp_out

**Code reference:** `res(j)%temp` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L51)).

The headings `temp_stor`, `temp_in` and `temp_out` at positions 29, 47, and 65 are the final numeric values in the storage, inflow, and outflow records ([storage](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L588), [inflow](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L610), [outflow](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L632)). SWAT+ dev before `14bb35b` (including `aa4179fe`) printed `null` for all three. Their physical unit is degrees Celsius. The units row prints an empty entry for each.

Storage temperature is the value in the storage record on the reporting date. The inflow value is inherited from the incoming hydrograph. The controller leaves the reported release temperature at zero. For aggregated records, the hydrograph addition operator weights temperature by water volume. The average-annual division leaves the aggregated temperature unchanged. [Oxygen and temperature values](README.md#oxygen-and-temperature-values), [Temperature weighting](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L1339), [Hydrograph division](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L1469)

[Back to the output table](README.md).
