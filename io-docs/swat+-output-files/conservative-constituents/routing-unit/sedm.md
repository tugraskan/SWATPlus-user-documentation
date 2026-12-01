---
description: "Mass in sediment runoff (soil --> stream)"
---

# sedm_seo4, sedm_seo3, sedm_born

**Code reference:** `ru_hru_csb_d(iru)%cs(ics)%sedm` ([writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_cs_output.f90#L54)).

**Printed header value:** `sedm_seo4`, `sedm_seo3`, `sedm_born` ([header names](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/constituent_mass_module.f90#L533-L535)). The legend line reads `sedm:         kg      mass in sediment runoff           (soil --> stream)` ([legend](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_const.f90#L744)).

This group holds one value for each constituent slot, `ics = 1` to `cs_db%num_cs`. `ru_control` sums `hcsb_d(hru_num)%cs(ics)%sedm * hru(hru_num)%area_ha` when an HRU element routes `ihtypno == 1`. Because HRU `sedm` has no active writer in this source revision, this group remains `0.` on the active execution path. [RU landscape sum](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_control.f90#L197-L201), [HRU sedm](../hru/sedm.md)

**Type:** real (`500e15.4` in `.txt`; `G0.6` in `.csv`). **Unit:** kg (`kg/yr` in `_aa.txt`).

[Back to the output table](../routing-unit.md).
