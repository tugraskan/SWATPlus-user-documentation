---
description: "Mass in groundwater irrigation (aquifer --> soil)"
---

# irgw_seo4, irgw_seo3, irgw_born

**Code reference:** `hcsb_d(j)%cs(ics)%irgw` ([writer](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hru_cs_output.f90#L60)).

**Printed header value:** `irgw_seo4`, `irgw_seo3`, `irgw_born` ([header names](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/cs_module.f90#L232-L234)). The legend line reads `irgw:         kg/ha   mass in groundwater irrigation       (aquifer --> soil)` ([legend](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/header_const.f90#L209)).

This group holds one value for each constituent slot, `ics = 1` to `cs_db%num_cs`, in the order `seo4`, `seo3`, `boron`. Because `hru_cs_output` omits `gwup` after `perc`, `irgw` values are written under the `irsw_*` headings (columns 37–39 when `num_cs = 3`). Assignments to `hcsb_d%irgw` exist only in `cs_irrig` (whose call in `wallo_pou_deliv` is commented out, with `irrig_nsource = 0`) and `gwflow_pump_allo` (which has no active caller because `case ("gwf")` in `wallo_withdraw` is empty), so this group remains `0.` on the active execution path. [Disabled irrigation call](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/wallo_pou_deliv.f90#L75-L78), [cs_irrig aquifer branch](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/cs_irrig.f90#L90-L113), [GWFlow pump assignment](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_pump_allo.f90#L168-L174), [empty gwf branch](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/wallo_withdraw.f90#L127-L128)

**Type:** real (`500e15.4` in `.txt`; `G0.6` in `.csv`). **Unit:** kg/ha (`kg/ha/yr` in `_aa.txt`).

[Back to the output table](../hru.md).
