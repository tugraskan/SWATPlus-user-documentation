---
description: "GIS identifier of the SWAT-DEG channel or fixed basin identifier."
---

# gis_id

**Code reference:** `ob(iob)%gis_id` in `sd_chanbud_*` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L357), [writes](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/sd_chanbud_output.f90#L19-L68)); constant `"     1"` in `basin_sd_chanbud_*` ([`basin_chanbud_output.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/basin_chanbud_output.f90#L23-L68)).

In `sd_chanbud_*`, `gis_id` is the GIS object identifier from `chandeg.con` (`ob(iob)%gis_id`). In `basin_sd_chanbud_*`, the basin writer prints `1`.

**Unit:** None (`n/a`; blank in `.csv` units row and omitted by list-directed `.txt` units output).

[Back to the channel nutrient and sediment budget schema](channel-nutrient-sediment-budget.md).
