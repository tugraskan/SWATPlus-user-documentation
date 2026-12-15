---
description: "Salt concentration in channel outflow"
---

# hco3_conc

**Code reference:** `chsalt_d(iru)%salt(isalt)%conc` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/ch_salt_module.f90#L15)).

This heading reports salt concentration in the channel outflow. The model divides the outgoing salt mass by outgoing water volume and converts to g/m3. [Daily calculation](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/sd_channel_control3.f90#L483)

**Unit:** g/m3.

See [reporting periods](channel-salt.md#reporting-periods) for how daily concentrations are combined.

[Back to schema](channel-salt.md).
