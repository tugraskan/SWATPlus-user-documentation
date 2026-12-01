---
description: "Mass in outside source irrigation (outside --> soil)"
---

# irwo_seo4, irwo_seo3, irwo_born

**Code reference:** `ru_hru_csb_d(iru)%cs(ics)%irwo` ([writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_cs_output.f90#L58)).

**Printed header value:** `irwo_seo4`, `irwo_seo3`, `irwo_born` ([header names](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/constituent_mass_module.f90#L549-L551)). The legend line reads `irwo:         kg      mass in outside source irrigation (outside --> soil)` ([legend](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_const.f90#L748)).

This group holds one value for each constituent slot, `ics = 1` to `cs_db%num_cs`. `ru_control` sums `hcsb_d(hru_num)%cs(ics)%irwo * hru(hru_num)%area_ha` when an HRU element routes `ihtypno == 1`. Because HRU `irwo` is disabled (`cs_irrig` commented out), this group remains `0.` on the active execution path. [RU landscape sum](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_control.f90#L197-L209), [HRU irwo](../hru/irwo.md)

**Type:** real (`500e15.4` in `.txt`; `G0.6` in `.csv`). **Unit:** kg (`kg/yr` in `_aa.txt`).

[Back to the output table](../routing-unit.md).
