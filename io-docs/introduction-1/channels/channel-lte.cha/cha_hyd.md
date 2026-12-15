---
description: Pointer to the channel hydrology and sediment file
---

# cha\_hyd

**Code reference:** `sd_dat(i)%hydc` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/sd_channel_module.f90#L134)).

The pointer to the channel hydrology and sediment file is a foreign key referencing [name](../hyd-sed-lte.cha/name.md) in [**hyd-sed-lte.cha**](../hyd-sed-lte.cha/).

SWAT+ dev (5d5a7a53) also matches this same name against records in sed_nut.cha to select the channel's additional sediment and nutrient parameters.
