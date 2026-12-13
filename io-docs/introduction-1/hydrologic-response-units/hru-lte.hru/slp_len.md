---
description: Land surface slope length
---

# slp\_len

**Code reference:** `hlt_db(i)%slopelen` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hru_lte_module.f90#L19)).

Slope length in m. Lateral soil flow is inversely proportional to it ([`hru_lte_control.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hru_lte_control.f90#L300)), and it is used to calculate the USLE [LS factor](usle_ls.md) ([`hru_lte_read.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hru_lte_read.f90#L241-L242)).
