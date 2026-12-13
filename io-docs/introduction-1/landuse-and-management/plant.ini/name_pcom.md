---
description: Plant community name
---

# name (plant.ini)

**Code reference:** `pcomdb(icom)%name` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/plant_data_module.f90#L138), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/readpcom.f90#L62)).

Character string (`len=40`, struct default `"frsd_frsd"`) identifying the plant community. This primary key is referenced by [plnt\_com](../landuse.lum/plnt_com.md) in [**landuse.lum**](../landuse.lum/README.md) ([`landuse_read.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/landuse_read.f90#L63)) and by `pcom` operations in `management.sch` ([`read_mgtops.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/read_mgtops.f90#L45)). All names in `plant.ini` must be unique.
