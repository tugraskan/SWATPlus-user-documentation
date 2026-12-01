---
description: "Mass in rainfall (outside --> soil)"
---

# rain_seo4, rain_seo3, rain_born

**Code reference:** `hcsb_d(j)%cs(ics)%rain` ([writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_cs_output.f90#L62)).

**Printed header value:** `rain_seo4`, `rain_seo3`, `rain_born` ([header names](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cs_module.f90#L240-L242)). The legend line reads `rain:         kg/ha   mass in rainfall                     (outside --> soil)` ([legend](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_const.f90#L211)).

This group holds one value for each constituent slot, `ics = 1` to `cs_db%num_cs`, in the order `seo4`, `seo3`, `boron`. Because `hru_cs_output` omits `gwup` after `perc`, `rain` values are written under the `irwo_*` headings (columns 43–45 when `num_cs = 3`). When `cs_atmo == "y"`, `cs_rain` calculates `0.01 * conc * w%precip` (mg/L × mm to kg/ha) using the active monthly, yearly, or average-annual atmospheric deposition record and adds it to layer 1 soil solution. Monthly and yearly outputs report totals (omitting an incomplete final month in `_yr` and `_aa`); average-annual output divides by `time%nbyr`. CSV copies write the same values with `G0.6` formatting. [Atmospheric flag](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_control.f90#L576-L578), [rainfall deposition](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cs_rain.f90#L45-L81)

**Type:** real (`500e15.4` in `.txt`; `G0.6` in `.csv`). **Unit:** kg/ha (`kg/ha/yr` in `_aa.txt`).

[Back to the output table](../hru.md).
