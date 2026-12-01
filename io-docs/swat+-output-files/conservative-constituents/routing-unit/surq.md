---
description: "Mass in surface runoff (soil --> stream)"
---

# surq_seo4, surq_seo3, surq_born

**Code reference:** `rucsb_d(iru)%hd(3)%cs(ics)` ([writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_cs_output.f90#L51)).

**Printed header value:** `surq_seo4`, `surq_seo3`, `surq_born` ([header names](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/constituent_mass_module.f90#L521-L523)). The legend line reads `surq:         kg      mass in surface runoff            (soil --> stream)` ([legend](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_const.f90#L741)).

The routine comment calls `hd(3)` surface runoff. In `ru_control`, `rucsb_d(iru)%hd(3)` sums `ef * obcs(iob)%hd(3)` across HRU elements belonging to routing unit `iru` (so it includes `surqcs + sedmcs + urbqcs + wetqcs` from `hru_hyds`, and excludes upstream `hin_sur` routed from other objects). Monthly and yearly outputs report accumulated totals (omitting an incomplete final month in `_yr` and `_aa`); average-annual output divides by `time%nbyr` rather than `time%yrs_prt`. CSV copies write the same values with `G0.6` formatting. This group holds one value for each constituent slot, `ics = 1` to `cs_db%num_cs`. [Routine comment](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_cs_output.f90#L24), [RU expansion](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_control.f90#L110-L147), [RU hydrograph copy](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_control.f90#L191-L196), [HRU surface hydrograph](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_hyds.f90#L101)

**Type:** real (`500e15.4` in `.txt`; `G0.6` in `.csv`). **Unit:** kg (`kg/yr` in `_aa.txt`).

[Back to the output table](../routing-unit.md).
