---
description: "GIS identifier of the SWAT-DEG channel or fixed basin identifier."
---

# gis_id

**Code reference:** `ob(iob)%gis_id` in `sd_chanbud_*` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L355), [writes](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_chanbud_output.f90#L19-L68)); constant `"     1"` in `basin_sd_chanbud_*` ([`basin_chanbud_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_chanbud_output.f90#L23-L68)).

In `sd_chanbud_*`, `gis_id` is the GIS object identifier from `chandeg.con` (`ob(iob)%gis_id`). In `basin_sd_chanbud_*`, the basin writer prints `1`.

**Unit:** None (`n/a`; blank in `.csv` units row and omitted by list-directed `.txt` units output).

[Back to the channel nutrient and sediment budget schema](channel-nutrient-sediment-budget.md).
