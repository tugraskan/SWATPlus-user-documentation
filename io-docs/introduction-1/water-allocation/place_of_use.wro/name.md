---
description: "Name of the place of use"
---

# name

**Code reference:** `pou(ipou)%name` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/water_allocation_module.f90#L68), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/water_allocation_read.f90#L69)).

25-character name identifying the place of use (default: `""`). Written to the daily, monthly, yearly, and average-annual POU totals files (`wallo_met_day`, `wallo_met_mon`, `wallo_met_yr`, `wallo_met_aa`) in [`wallo_pou_output.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/wallo_pou_output.f90#L29-L42).
