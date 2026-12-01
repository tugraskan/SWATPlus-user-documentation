---
description: "Mass in tile drainage (soil --> stream)"
---

# tile_seo4, tile_seo3, tile_born

**Code reference:** `hcsb_d(j)%cs(ics)%tile` ([writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_cs_output.f90#L56)).

**Printed header value:** `tile_seo4`, `tile_seo3`, `tile_born` ([header names](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cs_module.f90#L212-L214)). The legend line reads `tile:         kg/ha   mass in tile drainage                (soil --> stream)` ([legend](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_const.f90#L204)).

This group holds one value for each constituent slot, `ics = 1` to `cs_db%num_cs`, in the order `seo4`, `seo3`, `boron`. When the current soil layer contains the tile drain (`hru(j)%lumv%ldrain == jj`), `cs_lch` computes `tilecs(j,ics) = min(cocs * qtile, cs_soil%cs)`, deducts it from the layer, and `hru_control` copies `tilecs` to `hcsb_d`. Monthly and yearly outputs report totals (omitting an incomplete final month in `_yr` and `_aa`); average-annual output divides by `time%nbyr` rather than `time%yrs_prt`. CSV copies write the same values with `G0.6` formatting. [Tile leaching](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cs_lch.f90#L113-L118), [HRU copy](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_control.f90#L826)

**Type:** real (`500e15.4` in `.txt`; `G0.6` in `.csv`). **Unit:** kg/ha (`kg/ha/yr` in `_aa.txt`).

[Back to the output table](../hru.md).
