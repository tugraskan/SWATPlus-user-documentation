---
description: Switch for the optional last column of plants.plt and soil_plant.ini
---

# event

**Code reference:** `bsn_cc%nam1` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/basin_module.f90#L24), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/basin_read_cc.f90#L24)).

Selects the NAM input variants of [**plants.plt**](../../databases/plants.plt/) ([`plant_parm_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/plant_parm_read.f90#L75-L95)) and [**soil\_plant.ini**](../../initialization/soil_plant.ini/) ([`soil_plant_init.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/soil_plant_init.f90#L46-L53)). Despite its legacy `event` column name, this flag does not control sub-daily event routing in SWAT+ dev (`5d5a7a53`).

| Value | Effect |
| ----- | ------ |
| 0 (default) | Every **plants.plt** line must have 58 columns, and **soil\_plant.ini** is read without a `cs` column |
| any other value | A **plants.plt** line that fails the 58-column read is tried as the older 55-column NAM layout (no lignin columns), and **soil\_plant.ini** is read with a `cs` column |

The plant class used by `pl_class` calibration conditions comes from the plants.plt [vclass](../../databases/plants.plt/vclass.md) column whatever this flag is set to. Before swatplus #387 (`6cdf52a`), this flag instead made SWAT+ read an extra plant-class column after the description.
