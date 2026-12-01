---
description: "Maximum total plant biomass"
---

# bm_max

**Code reference:** `bpw_d%bm_max` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L218)).

Daily full-HRU rows use the current biomass. Monthly and yearly rows use the highest daily biomass in that period. `hru_output` saves `bm_max_a` before the daily `Max` update and restores it at every year end (`time%end_yr == 1`), so a new simulation peak occurring on any year-end day (including the final day of the simulation) is lost from `hru_pw_aa`. [Daily updates](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_output.f90#L43-L51), [year-end restoration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_output.f90#L170-L181), [average-annual write](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_output.f90#L287-L296).

HRU-LTE leaves this field at zero. LSU and basin daily rows use weighted sums of their contributing daily values. Longer LSU and basin periods average those daily values.

**Unit:** kg/ha.

[Back to the plant and weather schema](plant-weather-output.md).
