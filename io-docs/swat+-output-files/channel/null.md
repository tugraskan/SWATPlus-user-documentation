---
description: "Numeric hydrograph temperature slots"
---

# null

**Code reference:** `hyd_output%temp` ([hydrograph declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L49); [storage header](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L586); [inflow header](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L608); [outflow header](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L630); [individual writes](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_output.f90#L33-L115); [basin writes](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_sdchannel_output.f90#L34-L95)).

The `channel_sd_*` and `basin_sd_cha_*` headers print `null` three times (`temp_stor`, `temp_in`, `temp_out`). Each slot prints a numeric `%temp` component rather than acting as a separator:

| Position | Individual component | Source and aggregation behavior |
| --- | --- | --- |
| After `grv_stor` | `ch_stor(ichan)%temp` | Updated with `ht1%temp` in [`ch_temp`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ch_temp.f90#L449-L451); all four intervals print instantaneous end-of-period storage because `ch_stor_m/y/a` accumulation is commented out ([commented accumulators](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_output.f90#L18)) |
| After `grv_in` | `ch_in_d(ichan)%temp` | Flow-weighted via `hydout_add` ([inlet snapshot](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_control3.f90#L110); [addition operator](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L1358-L1362)) and preserved on division by `hydout_div_const` ([division operator](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L1499)) |
| After `grv_out` | `ch_out_d(ichan)%temp` | Set from `ch_temp` ([outlet assignment](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ch_temp.f90#L449-L451)), flow-weighted in `hydout_add`, and preserved in `hydout_div_const` |

**Unit:** deg C in the hydrograph type; the printed units row leaves all three slots blank ([units row 1](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L839); [units row 3](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L864)), so `.csv` retains three empty fields while list-directed `.txt` collapses them out. Distinct from column 66 (`water_temp`).

[Back to the SD channel general schema](sd-channel-general.md).
