---
description: "Mass in outside source irrigation (outside --> soil)"
---

# irwo_seo4, irwo_seo3, irwo_born

**Code reference:** `hcsb_d(j)%cs(ics)%irwo` ([writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_cs_output.f90#L61)).

**Printed header value:** `irwo_seo4`, `irwo_seo3`, `irwo_born` ([header names](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cs_module.f90#L236-L238)). The legend line reads `irwo:         kg/ha   mass in outside source irrigation    (outside --> soil)` ([legend](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_const.f90#L210)).

This group holds one value for each constituent slot, `ics = 1` to `cs_db%num_cs`, in the order `seo4`, `seo3`, `boron`. Because `hru_cs_output` omits `gwup` after `perc`, `irwo` values are written under the `irgw_*` headings (columns 40–42 when `num_cs = 3`). The only assignment to `hcsb_d%irwo` is in `cs_irrig`, whose call in `wallo_pou_deliv` is commented out (and whose internal loop runs `1, 0`), so this group remains `0.` on the active execution path. [Disabled irrigation call](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/wallo_pou_deliv.f90#L75-L78), [cs_irrig outside branch](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cs_irrig.f90#L180-L195)

**Type:** real (`500e15.4` in `.txt`; `G0.6` in `.csv`). **Unit:** kg/ha (`kg/ha/yr` in `_aa.txt`).

[Back to the output table](../hru.md).
