---
description: "Mass fraction of the fertilizer that is mineral nitrogen (sum of NO3 and NH3)"
---

# fminn

**Code reference:** `manure_om(it)%fminn` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/fertilizer_data_module.f90#L40)).

Mineral N fraction, in kg N per kg. [fnh3n](fnh3n.md) splits it between ammonium and nitrate ([`pl_manure.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/pl_manure.f90#L84-L85), [`pl_manure.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/pl_manure.f90#L167-L168)).
