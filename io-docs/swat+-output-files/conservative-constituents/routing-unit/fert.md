---
description: "Mass in applied fertilizer (outside --> soil)"
---

# fert_seo4, fert_seo3, fert_born

**Code reference:** `ru_hru_csb_d(iru)%cs(ics)%fert` ([writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_cs_output.f90#L61)).

**Printed header value:** `fert_seo4`, `fert_seo3`, `fert_born` ([header names](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/constituent_mass_module.f90#L561-L563)). The legend line reads `fert:         kg      mass in applied fertilizer        (outside --> soil)` ([legend](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_const.f90#L751)).

This group holds one value for each constituent slot, `ics = 1` to `cs_db%num_cs`. `ru_control` sums `hcsb_d(hru_num)%cs(ics)%fert * hru(hru_num)%area_ha` across HRU elements that route `ihtypno == 1` (`tot`), without multiplying by `ru_elem%frac`. Because dry-field `fert` is commented out in `mgt_sched`, this sum reflects `manu` applications (plus any unprinted warm-up carryover). Monthly and yearly outputs report accumulated totals (omitting an incomplete final month in `_yr` and `_aa`); average-annual output divides by `time%nbyr` rather than `time%yrs_prt`. CSV copies write the same values with `G0.6` formatting. [RU landscape sum](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_control.f90#L197-L215), [HRU fert](../hru/fert.md)

**Type:** real (`500e15.4` in `.txt`; `G0.6` in `.csv`). **Unit:** kg (`kg/yr` in `_aa.txt`).

[Back to the output table](../routing-unit.md).
