---
description: "Total mass in soil profile"
---

# sl_seo4, sl_seo3, sl_born

**Code reference:** `hcsb_d(j)%cs(ics)%soil` ([writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_cs_output.f90#L50)).

**Printed header value:** `sl_seo4`, `sl_seo3`, `sl_born` ([header names](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cs_module.f90#L188-L190)). The legend line above the column names reads `sl:           kg/ha   total mass in soil profile` ([legend](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_const.f90#L198)).

This group holds one value for each constituent slot, `ics = 1` to `cs_db%num_cs`, and the legend line names the first three as `seo4`, `seo3`, and `boron`. Although the [`cs_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cs_module.f90#L187) header comment describes this group as "(solution; sorbed)", `hru_control` sums only dissolved soil-water mass (`cs_soil(j)%ly(jj)%cs(ics)`) across layers and excludes sorbed mass (`srbd`). Monthly and yearly outputs divide daily sums by calendar month length and `time%day_end_yr` (omitting an incomplete final month in `_yr` and `_aa`); average-annual output divides by `time%nbyr`, leaving `_aa` values as sums of daily dissolved mass per configured year. CSV copies write the same values with `G0.6` formatting. [Comment](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cs_module.f90#L187), [profile sum](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_control.f90#L808-L818), [monthly](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_cs_output.f90#L121-L126), [yearly](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_cs_output.f90#L223-L228), [average annual](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_cs_output.f90#L303-L304)

**Type:** real (`500e15.4` in `.txt`; `G0.6` in `.csv`). **Unit:** kg/ha (`kg/ha/yr` in `_aa.txt` legend; `kg/ha` in `_aa.csv`).

[Back to the output table](../hru.md).
