---
description: "Number of source objects providing manure to this allocation object"
---

# src\_obs

**Code reference:** `mallo(imro)%src_obs` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/manure_allocation_module.f90#L60), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/manure_allocation_read.f90#L51)).

Integer count (default `0`) of manure source objects in the allocation block. It allocates `mallo(imro)%src` and `withdr` arrays and controls reading source rows in [`manure_allocation_read.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/manure_allocation_read.f90#L56-L88) as well as source loops in [`manure_source_output.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/manure_source_output.f90#L14) and [`manure_demand_output.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/manure_demand_output.f90#L16).
