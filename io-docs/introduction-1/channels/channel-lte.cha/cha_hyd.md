---
description: Pointer to the channel hydrology and sediment file
---

# cha\_hyd

**Code reference:** `sd_dat(i)%hydc` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/sd_channel_module.f90#L134)).

The pointer to the channel hydrology and sediment file is a foreign key referencing [name](../hyd-sed-lte.cha/name.md) in [**hyd-sed-lte.cha**](../hyd-sed-lte.cha/).

SWAT+ dev (9ad57fee) also matches this same name against records in sed_nut.cha to select the channel's additional sediment and nutrient parameters.
