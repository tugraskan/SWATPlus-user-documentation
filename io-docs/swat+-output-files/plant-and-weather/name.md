---
description: "Name of the object or SWAT+ setup (basin outputs)"
---

# name

**Code reference:** `ob(iob)%name` ([HRU](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hru_output.f90#L90); [HRU-LTE](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hru_lte_output.f90#L44)), `lsu_out(ilsu)%name` ([LSU](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/lsu_output.f90#L118)), `bsn%name` ([Basin](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/basin_module.f90#L10)).

Name of the object (`ob(iob)%name` for HRUs and HRU-LTEs, `lsu_out(ilsu)%name` for LSUs) or SWAT+ setup (`bsn%name` for basin outputs).

This field has no physical unit in the output table.

The same printed heading can appear in daily, monthly, yearly, and average-annual variants of this family. The reporting interval changes the row period; this page does not infer a total-versus-average rule beyond what the family output and source establish.

[Back to the plant and weather schema](plant-weather-output.md).
