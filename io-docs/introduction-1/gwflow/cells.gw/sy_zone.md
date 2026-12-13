---
description: "Zone for specific yield"
---

# Sy_zone

**Code reference:** `Sy_zone` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L89), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L453)).

Zone number, that is the line position in [zones.gw](../zones.gw/README.md). The cell takes `aquifer_Sy` from this zone ([`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L463)). It can differ from `K_zone`. A number larger than the number of zones is not checked.
