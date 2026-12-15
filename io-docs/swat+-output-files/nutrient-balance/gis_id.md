---
description: "Object ID in GIS"
---

# gis_id

**Code reference:** `"       1"` in `basin_output` ([writer](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/basin_output.f90#L80)), `ob(iob)%gis_id` in `lsu_output` ([writer](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/lsu_output.f90#L55-L104)) and `hru_output` ([writer](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hru_output.f90#L37-L73)).

GIS object identifier: `"       1"` for basin rows, `ob(sp_ob1%ru + ilsu - 1)%gis_id` for landscape-unit rows (note that if `sp_ob1%ru == 0`, `iob` resolves to `ob(0)`), and `ob(sp_ob1%hru + j - 1)%gis_id` for HRU rows.

**Unit:** n/a (identifier).

[Back to the output table](README.md).
