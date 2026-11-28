---
description: This file contains pre-defined grazing operations.
---

# graze.ops

This file defines pre-defined grazing operations read by [`mgt_read_grazeops.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/mgt_read_grazeops.f90#L29-L65) and applied daily during active grazing in [`pl_graze.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/pl_graze.f90#L1-L99). Each operation removes plant biomass at a specified daily rate and allows simultaneous deposition of manure. On SWAT+ dev a `graz` operation in management.sch stores its record for the HRU ([`mgt_sched.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/mgt_sched.f90#L444)), and each grazing day loads that HRU's record ([`hru_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_control.f90#L378)). In SWAT+ main the record was kept in one shared variable, so every HRU that was grazing used the most recently scheduled `graz` record.

{% hint style="warning" %}
The parameter values of the pre-defined grazing operations are very rough estimates. If grazing is relevant in a watershed, the user should research their own values based on the stocking rate and type of animal.
{% endhint %}

| **Field** | **Description** | **Type** | **Unit** | **Default** | **Range** |
| --------- | --------------- | -------- | -------- | ----------- | --------- |
| [name](name_graze.md) | Grazing operation name | string | n/a | n/a | n/a |
| [fert](fertnm.md) | Manure record for manure deposited during grazing: a manure\_db.frt name on SWAT+ dev (a fertilizer.frt name on main) | string | n/a | n/a | n/a |
| [bm\_eat](eat.md) | Dry weight of biomass removed by grazing daily | real | (kg/ha)/day | 0.0 | 0.0-500.0 |
| [bm\_tramp](tramp.md) | Intended daily dry biomass removal by trampling (calculated trampling fraction is reset to zero in main 6f515368 and dev aa4179fe) | real | (kg/ha)/day | 0.0 | 0.0-500.0 |
| [man\_amt](manure.md) | Dry weight of manure deposited daily | real | (kg/ha)/day | 0.0 | 0.0-500.0 |
| [grz\_bm\_min](bio_min.md) | Minimum plant biomass for grazing to occur | real | kg/ha | 0.0 | 0.0-5000.0 |
