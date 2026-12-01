---
description: "Mass transferred via sorption (soil --> sorbed mass)"
---

# sorb_seo4, sorb_seo3, sorb_born

**Code reference:** `hcsb_d(j)%cs(ics)%sorb` ([writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_cs_output.f90#L67)).

**Printed header value:** `sorb_seo4`, `sorb_seo3`, `sorb_born` ([header names](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cs_module.f90#L260-L262)). The legend line reads `sorb:         kg/ha   mass transferred via sorption        (soil --> sorbed mass)` ([legend](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_const.f90#L216)).

This group holds one value for each constituent slot, `ics = 1` to `cs_db%num_cs`, in the order `seo4`, `seo3`, `boron`. Because `hru_cs_output` omits `gwup` after `perc`, `sorb` values are written under the `rctn_*` headings (columns 58–60 when `num_cs = 3`). `cs_sorb_hru` computes linear equilibrium partitioning ($K_d$) across soil layers for `ics = 1..3` and records `(mass_before - mass_after) / area_ha` (a positive value indicates net transfer from solution to sorbed phase). Monthly and yearly outputs report totals (omitting an incomplete final month in `_yr` and `_aa`); average-annual output divides by `time%nbyr`. CSV copies write the same values with `G0.6` formatting. [Sorption balance](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cs_sorb_hru.f90#L95-L214)

**Type:** real (`500e15.4` in `.txt`; `G0.6` in `.csv`). **Unit:** kg/ha (`kg/ha/yr` in `_aa.txt`).

[Back to the output table](../hru.md).
