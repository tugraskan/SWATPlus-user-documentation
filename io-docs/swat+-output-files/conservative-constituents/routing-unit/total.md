---
description: "Total constituent mass out"
---

# total_seo4, total_seo3, total_born

**Code reference:** `rucsb_d(iru)%hd(1)%cs(ics)` ([writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_cs_output.f90#L49)).

**Printed header value:** `total_seo4`, `total_seo3`, `total_born` ([header names](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/constituent_mass_module.f90#L513-L515)). The legend line reads `total:        kg      mass = perc + surq + latq + tile` ([legend](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_const.f90#L739)).

The source comment in the routine calls `hd(1)` the total constituent out. In `ru_control`, `rucsb_d(iru)%hd(1)` sums `ef * obcs(iob)%hd(1)` across HRU elements belonging to routing unit `iru` (excluding upstream loads routed into the RU via `hin_sur`, `hin_lat`, and `hin_til`). Because `hru_hyds` sets HRU `hd(1)` to `surq + sedm + urbq + wetq + latq + tile`, the reported `total` equals `surq + latq + tile` (matching the header comment in [`constituent_mass_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/constituent_mass_module.f90#L512)) and **excludes** `perc` despite the `.txt` legend line. Monthly and yearly outputs report accumulated totals (omitting an incomplete final month in `_yr` and `_aa`); average-annual output divides by `time%nbyr` rather than `time%yrs_prt`. CSV copies write the same values with `G0.6` formatting. [Routine comment](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_cs_output.f90#L22), [header comment](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/constituent_mass_module.f90#L512), [RU expansion](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_control.f90#L110-L147), [RU hydrograph copy](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_control.f90#L191-L196), [HRU total](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_hyds.f90#L183-L186) This group holds one value for each constituent slot, `ics = 1` to `cs_db%num_cs`.

**Type:** real (`500e15.4` in `.txt`; `G0.6` in `.csv`). **Unit:** kg (`kg/yr` in `_aa.txt`; `_aa.csv` line 2 prints `all values in kg`).

[Back to the output table](../routing-unit.md).
