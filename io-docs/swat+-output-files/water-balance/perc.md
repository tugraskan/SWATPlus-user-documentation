---
description: "Water percolating below the soil profile"
---

# perc

**Code reference:** `bwb_d%perc` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/output_landscape_module.f90#L12)).

In full HRUs, the field reads water leaving the bottom soil layer, including crack flow when enabled. HRU-LTE reports water drained from its single soil-water store above the percolation threshold and adds it to shallow groundwater. [Calculation and reporting details](README.md#evapotranspiration-and-soil-water)

**Unit:** mm.

[Back to the output table](README.md).
