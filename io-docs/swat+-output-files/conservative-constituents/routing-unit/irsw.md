---
description: "Mass in surface water irrigation (channel --> soil)"
---

# irsw_seo4, irsw_seo3, irsw_born

**Code reference:** `ru_hru_csb_d(iru)%cs(ics)%irsw` ([writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_cs_output.f90#L56)).

**Printed header value:** `irsw_seo4`, `irsw_seo3`, `irsw_born` ([header names](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/constituent_mass_module.f90#L541-L543)). The legend line reads `irsw:         kg      mass in surfac water irrigation   (channel --> soil)` ([legend](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_const.f90#L746)). The legend spells "surfac" in the source.

This group holds one value for each constituent slot, `ics = 1` to `cs_db%num_cs`. `ru_control` sums `hcsb_d(hru_num)%cs(ics)%irsw * hru(hru_num)%area_ha` when an HRU element routes `ihtypno == 1`. Because HRU `irsw` is disabled (`cs_irrig` commented out), this group remains `0.` on the active execution path. [RU landscape sum](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_control.f90#L197-L205), [HRU irsw](../hru/irsw.md)

**Type:** real (`500e15.4` in `.txt`; `G0.6` in `.csv`). **Unit:** kg (`kg/yr` in `_aa.txt`).

[Back to the output table](../routing-unit.md).
