---
description: "Mass in surface water irrigation (channel --> soil)"
---

# irsw_seo4, irsw_seo3, irsw_born

**Code reference:** `hcsb_d(j)%cs(ics)%irsw` ([writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_cs_output.f90#L59)).

**Printed header value:** `irsw_seo4`, `irsw_seo3`, `irsw_born` ([header names](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cs_module.f90#L228-L230)). The legend line reads `irsw:         kg/ha   mass in surfac water irrigation      (channel --> soil)` ([legend](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_const.f90#L208)). The legend spells "surfac" in the source.

This group holds one value for each constituent slot, `ics = 1` to `cs_db%num_cs`, in the order `seo4`, `seo3`, `boron`. Because `hru_cs_output` omits `gwup` after `perc`, `irsw` values are written under the `wtsp_*` headings (columns 34–36 when `num_cs = 3`). The only assignment to `hcsb_d%irsw` is in `cs_irrig`, whose call in `wallo_pou_deliv` is commented out (and whose internal loop runs `1, 0`), so this group remains `0.` on the active execution path. [Disabled irrigation call](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/wallo_pou_deliv.f90#L75-L78), [cs_irrig loop](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cs_irrig.f90#L47-L50), [reservoir branch](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cs_irrig.f90#L85), [channel branch](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cs_irrig.f90#L148), [diversion branch](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cs_irrig.f90#L173)

**Type:** real (`500e15.4` in `.txt`; `G0.6` in `.csv`). **Unit:** kg/ha (`kg/ha/yr` in `_aa.txt`).

[Back to the output table](../hru.md).
