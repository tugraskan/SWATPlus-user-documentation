---
description: "Use/treatment name with variant-specific positions"
---

# name

**Code references:** `om_use_name(iuse)` and `om_treat_name(itrt)` ([name arrays](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/water_allocation_module.f90#L217-L218)). These arrays are populated from `om_use.wal` and `om_treat.wal` ([use names](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/om_use_read.f90#L40-L44), [treatment names](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/om_treat_read.f90#L39-L43)) and indexed by the object loop counters `iuse` (`1..wuses`) and `itrt` (`1..wtps`) rather than `wuse(iuse)%name` and `wtp(itrt)%name`; if `wuses` or `wtps` exceeds the number of records in `om_use.wal` / `om_treat.wal`, the write indexes out of bounds. The field has no physical unit.

| File/row | Actual name position |
| --- | ---: |
| Daily use TXT | 5 |
| Other use TXT and all use CSV | 4 |
| Daily treatment TXT | 6 |
| Other treatment TXT and all treatment CSV | 5 |

The common printed header puts `name` at position 5 for every variant. Treatment writes identifier **before** name; use writes name **before** identifier. All CSV and monthly/yearly/AA TXT omit `jday`, producing 23 values under 24 headings.

See the [water-use](water-use.md) and [water-treatment](water-treatment.md) row variants and CSV routing defects. These identifiers select a process diagnostic, not a POU/POD child index or an effluent flow record.

[Back to the water-use schema](water-use.md) · [Back to the water-treatment schema](water-treatment.md).
