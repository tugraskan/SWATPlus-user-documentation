---
description: "Mass in soil lateral flow (soil --> stream)"
---

# latq_seo4, latq_seo3, latq_born

**Code reference:** `hcsb_d(j)%cs(ics)%latq` ([writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_cs_output.f90#L53)).

**Printed header value:** `latq_seo4`, `latq_seo3`, `latq_born` ([header names](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cs_module.f90#L200-L202)). The legend line reads `latq:         kg/ha   mass in soil lateral flow            (soil --> stream)` ([legend](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_const.f90#L201)).

This group holds one value for each constituent slot, `ics = 1` to `cs_db%num_cs`, in the order `seo4`, `seo3`, `boron`. `cs_lch` accumulates lateral-flow constituent loss across all soil layers (`cosurfcs * flat` in layer 1 and `cocs * flat` in deeper layers, capped at each layer's remaining dissolved mass) and `hru_control` copies `latqcs` to `hcsb_d`. Monthly and yearly outputs report totals (omitting an incomplete final month in `_yr` and `_aa`); average-annual output divides by `time%nbyr` rather than `time%yrs_prt`. CSV copies write the same values with `G0.6` formatting. [Lateral-flow leaching](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cs_lch.f90#L121-L130), [HRU copy](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_control.f90#L822)

**Type:** real (`500e15.4` in `.txt`; `G0.6` in `.csv`). **Unit:** kg/ha (`kg/ha/yr` in `_aa.txt`).

[Back to the output table](../hru.md).
