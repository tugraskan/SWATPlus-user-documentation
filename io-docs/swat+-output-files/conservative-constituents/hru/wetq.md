---
description: "Mass in wetland runoff (wetland --> stream)"
---

# wetq_seo4, wetq_seo3, wetq_born

**Code reference:** `hcsb_d(j)%cs(ics)%wetq` ([writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_cs_output.f90#L55)).

**Printed header value:** `wetq_seo4`, `wetq_seo3`, `wetq_born` ([header names](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cs_module.f90#L208-L210)). The legend line reads `wetq:         kg/ha   mass in wetland runoff               (wetland --> stream)` ([legend](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_const.f90#L203)).

This group holds one value for each constituent slot, `ics = 1` to `cs_db%num_cs`, in the order `seo4`, `seo3`, `boron`. For wetland HRUs (`hru(ihru)%dbs%surf_stor > 0`) with `wet(ihru)%flo > 1.` m³, `wet_cs` sets `wetqcs` to wetland outflow mass divided by HRU area (and `hru_hyds` includes `wetqcs` in the HRU surface-runoff hydrograph `hd(3)`). `hru_control` copies `wetqcs` to `hcsb_d`. Monthly and yearly outputs report totals (omitting an incomplete final month in `_yr` and `_aa`); average-annual output divides by `time%nbyr` rather than `time%yrs_prt`. CSV copies write the same values with `G0.6` formatting. [Wetland outflow transfer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/wet_cs.f90#L151-L152), [HRU copy](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_control.f90#L824), [hydrograph sum](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_hyds.f90#L101)

**Type:** real (`500e15.4` in `.txt`; `G0.6` in `.csv`). **Unit:** kg/ha (`kg/ha/yr` in `_aa.txt`).

[Back to the output table](../hru.md).
