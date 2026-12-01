---
description: "Mass transferred via sorption (soil --> sorbed mass)"
---

# sorb_seo4, sorb_seo3, sorb_born

**Code reference:** `ru_hru_csb_d(iru)%cs(ics)%sorb` ([writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_cs_output.f90#L64)).

**Printed header value:** `sorb_seo4`, `sorb_seo3`, `sorb_born` ([header names](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/constituent_mass_module.f90#L573-L575)). The legend line reads `sorb:         kg      mass transferred via sorption     (soil --> sorbed mass)` ([legend](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_const.f90#L754)).

This group holds one value for each constituent slot, `ics = 1` to `cs_db%num_cs`. It is the last group of the row. `ru_control` sums `hcsb_d(hru_num)%cs(ics)%sorb * hru(hru_num)%area_ha` across HRU elements that route `ihtypno == 1` (`tot`), without multiplying by `ru_elem%frac`. Monthly and yearly outputs report accumulated totals (omitting an incomplete final month in `_yr` and `_aa`); average-annual output divides by `time%nbyr` rather than `time%yrs_prt`. CSV copies write the same values with `G0.6` formatting. [RU landscape sum](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_control.f90#L197-L221), [HRU sorb](../hru/sorb.md)

**Type:** real (`500e15.4` in `.txt`; `G0.6` in `.csv`). **Unit:** kg (`kg/yr` in `_aa.txt`).

[Back to the output table](../routing-unit.md).
