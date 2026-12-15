---
description: "Water stress accumulated over the reporting period"
---

# strsw

**Code reference:** `hpw_d(j)%strsw` ([daily calculation](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hru_control.f90#L457-L478); [period operators](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/output_landscape_module.f90#L1323-L1383)).

The daily value sums `1 - stress factor` over plants that are growing, not dormant, and have not exceeded their heat-unit requirement. It then divides by the number of eligible plants when that number is positive.

HRU-LTE reports `1 - ws` from the actual-to-potential evapotranspiration factor. If the growing branch is skipped, the default water factor gives a printed stress of 1. [HRU-LTE assignments](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hru_lte_control.f90#L409-L414)

**Unit:** stress-days. Daily values represent one day's stress contribution; monthly and yearly values sum those contributions. The average-annual operator divides by reporting years. These are fractional stress contributions accumulated over days, rather than a count of days that crossed a stress threshold.

[Back to the plant and weather schema](plant-weather-output.md).
