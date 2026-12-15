---
description: >-
  This file references several other files, which initialize nutrients and
  constituents in soils.
---

# soil\_plant.ini

[`soil_plant_init.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/soil_plant_init.f90#L21-L56) reads `soil_plant.ini` (listed as `soil_plant_ini` on the `init` row of [**file.cio**](../../master-file-file.cio.md)), and [`hru_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hru_read.f90#L80-L128) matches each record's pointers against the constituent initialization tables for every HRU. The trailing `cs` column is read only when [event](../../basin-1/codes.bsn/event.md) (`bsn_cc%nam1`) in [**codes.bsn**](../../basin-1/codes.bsn/) is nonzero ([`soil_plant_init.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/soil_plant_init.f90#L46-L52)).

| **Field** | **Description** | **Type** | **Unit** | **Default** | **Range** |
| --------- | --------------- | -------- | -------- | ----------- | --------- |
| [name](name-soil_plant.ini.md) | Name of the soil and plant initialization | string |  |  |  |
| [sw\_frac](sw_frac.md) | Intended initial soil-water fraction (read but not applied; `sw_init` in `parameters.bsn` controls initial water) | real |  |  |  |
| [nutrients](nutrients.md) | Pointer to the nutrient initialization file | string |  |  |  |
| [pest](pest.md) | Pointer to the pesticide initialization file | string |  |  |  |
| [path](path.md) | Pointer to the pathogen initialization file | string |  |  |  |
| [salt](salt.md) | Pointer to the salt initialization file | string |  |  |  |
| [hmet](hmet.md) | Intended pointer to the heavy-metal initialization file (read and crosswalked, but not used in simulation) | string |  |  |  |
| [cs](cs.md) | Pointer to the constituent soil initialization in `cs_hru.ini`; read only when `event` in `codes.bsn` is nonzero | string |  |  |  |

{% hint style="warning" %}
In SWAT+ dev (`5d5a7a53`), heavy-metal (`hmet`) initialization is parsed and crosswalked into memory but never used in simulation calculations, whereas pathogen (`path`) initialization sets the starting HRU soil and plant pathogen values ([`pathogen_init.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/pathogen_init.f90#L72-L83)). The daily HRU pathogen routines take their parameters from each pathogen's own pathogens.pth record ([`path_ls_process.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/path_ls_process.f90#L33)); dev before `f1fcdc5` used the `path` record number there as well.
{% endhint %}
