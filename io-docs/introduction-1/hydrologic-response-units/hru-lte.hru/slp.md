---
description: Land surface slope
---

# slp

**Code reference:** `hlt_db(i)%slope` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hru_lte_module.f90#L18)).

Average land surface slope in m/m. It drives lateral soil flow ([`hru_lte_control.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hru_lte_control.f90#L297-L302)) and the calculated USLE [LS factor](usle_ls.md) ([`hru_lte_read.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hru_lte_read.f90#L237-L242)).
