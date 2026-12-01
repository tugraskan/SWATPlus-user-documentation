---
description: "Water remaining in the lateral routing store"
---

# laglatq

**Code reference:** `bwb_d%laglatq` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L43)).

Daily full-HRU rows read the water left in the lateral routing store (`bss(1,j)`) after releasing that day's lateral flow. HRU-LTE reports zero. Monthly and yearly rows sum daily store depths (`mm*days`), and the average-annual row divides those sums by `time%yrs_prt` (`/`), reporting `(sum of daily store depths) / yrs_prt` rather than mean daily storage. [Calculation and reporting details](README.md#water-held-in-routing-stores), [Division operator](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L1130).

**Unit:** Printed as `mm` (daily storage in mm; `mm*days` in `_mon`/`_yr` and `mm*days/yr` in `_aa`).

[Back to the output table](README.md).
