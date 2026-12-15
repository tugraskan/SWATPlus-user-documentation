---
description: Benthic oxygen demand rate in the channel at 20ºC
---

# ben\_bod

**Code reference:** `ch_nut(ich)%rk4` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/channel_data_module.f90#L125)).

Enter this field in mg O2/m2*day. After reading it, SWAT+ divides the value by the number of routing time steps per day to obtain the value used for each routing step.
