---
description: Plant type
---

# plnt\_typ

**Code reference:** `hlt_db(i)%plant` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hru_lte_module.f90#L41)).

Plant name, a foreign key referencing the `name` column in [**plants.plt**](../../databases/plants.plt/). The plant record supplies base and optimum temperature, radiation-use efficiency and maximum leaf area index for growth. SWAT+ writes a warning if the name is not found ([`hru_lte_read.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hru_lte_read.f90#L157-L165)).
