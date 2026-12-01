---
description: "Nitrogen added to plant biomass via fixation"
---

# fixn

**Code reference:** `hnb_d(j)%fixn` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L88), [HRU assignment](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_control.f90#L783), [writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_output.f90#L73)).

**Printed header value:** `fixn` ([header](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L374)).

This is the 7th of the 19 values of the nutrient-balance record. `pl_nup` calls `pl_nfix` when `pldb(idp)%nfix_co > 1.e-6`, computing fixation from unmet N demand `uno3l`, soil water, soil nitrate, and growth stage, capped at `uno3l` and `bsn_prm%nfixmx`. Because `fixn` is a module scalar overwritten by each fixing plant call and copied once at the end of `hru_control`, multi-plant HRUs overwrite rather than sum `fixn`, and a non-fixing plant call with unmet demand re-adds the prior `fixn` into `nplnt(j)`. [Daily reset](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/varinit.f90#L98), [Fixation calculation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/pl_nfix.f90#L47-L87), [Uptake call and addition](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/pl_nup.f90#L91-L100).

**Type:** real (declared `real`, format `f17.3`). **Unit:** kg N/ha (`_day`, `_mon`, `_yr`); kg N/ha/year (`_aa`, units line prints `kgha`).

[Back to the output table](../hru.md).
