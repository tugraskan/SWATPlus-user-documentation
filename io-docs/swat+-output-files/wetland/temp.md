---
description: "Temperature in the storage, inflow and outflow blocks"
---

# temp_stor, temp_in, temp_out

The headings `temp_stor`, `temp_in` and `temp_out` end the storage, inflow, and outflow blocks (SWAT+ dev before `14bb35b`, including `aa4179fe`, printed `null` for all three). The writer supplies `wet(j)%temp`, `wet_in_d(j)%temp`, and `wet_out_d(j)%temp` respectively for daily output, with the matching period accumulators for inflow and outflow at longer intervals.

**Code reference:** compare the header declarations ([storage](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L588), [inflow](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L610), [outflow](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L632)) and [record writer](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/wetland_output.f90#L20).

The printed unit is blank (an empty field between commas in `.csv`, omitted by list-directed spacing in `.txt`). The numeric component is declared in degrees Celsius. Storage and inflow values are inherited or mixed from input hydrographs. The controller leaves the outflow temperature at zero. [Oxygen and temperature values](README.md#oxygen-and-temperature-values)

[Back to the output table](README.md).
