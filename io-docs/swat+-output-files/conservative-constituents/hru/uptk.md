---
description: "Mass in plant uptake (soil --> outside)"
---

# uptk_seo4, uptk_seo3, uptk_born

**Code reference:** `hcsb_d(j)%cs(ics)%uptk` ([writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_cs_output.f90#L65)).

**Printed header value:** `uptk_seo4`, `uptk_seo3`, `uptk_born` ([header names](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cs_module.f90#L252-L254)). The legend line reads `uptk:         kg/ha   mass in plant uptake                 (soil --> outside)` ([legend](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_const.f90#L214)).

This group holds one value for each constituent slot, `ics = 1` to `cs_db%num_cs`, in the order `seo4`, `seo3`, `boron`. Because `hru_cs_output` omits `gwup` after `perc`, `uptk` values are written under the `fert_*` headings (columns 52–54 when `num_cs = 3`). Although `cs_uptake` defines root-zone constituent uptake into `hcsb_d%uptk`, no subroutine in this source revision calls `cs_uptake` (only an `external` declaration exists in `proc_read`), so this group remains `0.` on the active execution path. [Uptake routine](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cs_uptake.f90#L65-L78), [uncalled declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/proc_read.f90#L15)

**Type:** real (`500e15.4` in `.txt`; `G0.6` in `.csv`). **Unit:** kg/ha (`kg/ha/yr` in `_aa.txt`).

[Back to the output table](../hru.md).
