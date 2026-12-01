---
description: "Mass transferred via reaction (soil --> transferred)"
---

# rctn_seo4, rctn_seo3, rctn_born

**Code reference:** `hcsb_d(j)%cs(ics)%rctn` ([writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_cs_output.f90#L66)).

**Printed header value:** `rctn_seo4`, `rctn_seo3`, `rctn_born` ([header names](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cs_module.f90#L256-L258)). The legend line reads `rctn:         kg/ha   mass transferred via reaction        (soil --> transferred)` ([legend](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_const.f90#L215)).

This group holds one value for each constituent slot, `ics = 1` to `cs_db%num_cs`, in the order `seo4`, `seo3`, `boron`. Because `hru_cs_output` omits `gwup` after `perc`, `rctn` values are written under the `uptk_*` headings (columns 55–57 when `num_cs = 3`). `cs_rctn_hru` integrates coupled selenate-selenite-nitrate redox kinetics in each soil layer using `se_reactions_soil` and records profile `mass_after - mass_before` for selenate (`cs(1)`) and selenite (`cs(2)`); boron (`cs(3)`) has no reaction assignment and remains `0.`. Monthly and yearly outputs report totals (omitting an incomplete final month in `_yr` and `_aa`); average-annual output divides by `time%nbyr`. CSV copies write the same values with `G0.6` formatting. [Soil reaction](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cs_rctn_hru.f90#L50-L125), [rate laws](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/se_reactions_soil.f90#L47-L80)

**Type:** real (`500e15.4` in `.txt`; `G0.6` in `.csv`). **Unit:** kg/ha (`kg/ha/yr` in `_aa.txt`).

[Back to the output table](../hru.md).
