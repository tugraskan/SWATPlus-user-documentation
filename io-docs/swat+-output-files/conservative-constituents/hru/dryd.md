---
description: "Mass in dry deposition (outside --> soil)"
---

# dryd_seo4, dryd_seo3, dryd_born

**Code reference:** `hcsb_d(j)%cs(ics)%dryd` ([writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_cs_output.f90#L63)).

**Printed header value:** `dryd_seo4`, `dryd_seo3`, `dryd_born` ([header names](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cs_module.f90#L244-L246)). The legend line reads `dryd:         kg/ha   mass in dry deposition               (outside --> soil)` ([legend](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_const.f90#L212)).

This group holds one value for each constituent slot, `ics = 1` to `cs_db%num_cs`, in the order `seo4`, `seo3`, `boron`. Because `hru_cs_output` omits `gwup` after `perc`, `dryd` values are written under the `rain_*` headings (columns 46–48 when `num_cs = 3`). When `cs_atmo == "y"`, `cs_rain` divides the monthly, yearly, or average-annual dry deposition rate (`drymo / month_days`, `dryyr / 365`, or `dry / 365`) into `hcsb_d%dryd` and adds it to layer 1 soil solution. Monthly and yearly outputs report totals (omitting an incomplete final month in `_yr` and `_aa`); average-annual output divides by `time%nbyr`. CSV copies write the same values with `G0.6` formatting. [Atmospheric flag](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_control.f90#L576-L578), [dry deposition](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cs_rain.f90#L45-L81)

**Type:** real (`500e15.4` in `.txt`; `G0.6` in `.csv`). **Unit:** kg/ha (`kg/ha/yr` in `_aa.txt`).

[Back to the output table](../hru.md).
