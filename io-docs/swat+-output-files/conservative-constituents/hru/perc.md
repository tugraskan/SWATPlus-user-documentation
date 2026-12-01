---
description: "Mass in deep percolation (soil --> aquifer)"
---

# perc_seo4, perc_seo3, perc_born

**Code reference:** `hcsb_d(j)%cs(ics)%perc` ([writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_cs_output.f90#L57)).

**Printed header value:** `perc_seo4`, `perc_seo3`, `perc_born` ([header names](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cs_module.f90#L216-L218)). The legend line reads `perc:         kg/ha   mass in deep percolation             (soil --> aquifer)` ([legend](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_const.f90#L205)).

This group holds one value for each constituent slot, `ics = 1` to `cs_db%num_cs`, in the order `seo4`, `seo3`, `boron`. `cs_lch` routes percolating constituent mass (`cocs * prk`, capped at each layer's remaining dissolved mass) from layer to layer and assigns the bottom layer's `perccslyr` to `perccs(j,ics)`, which `hru_control` copies to `hcsb_d`. Monthly and yearly outputs report totals (omitting an incomplete final month in `_yr` and `_aa`); average-annual output divides by `time%nbyr` rather than `time%yrs_prt`. CSV copies write the same values with `G0.6` formatting. [Percolation leaching](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cs_lch.f90#L132-L141), [HRU copy](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_control.f90#L827)

**Type:** real (`500e15.4` in `.txt`; `G0.6` in `.csv`). **Unit:** kg/ha (`kg/ha/yr` in `_aa.txt`).

[Back to the output table](../hru.md).
