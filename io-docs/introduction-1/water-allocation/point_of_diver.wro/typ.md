---
description: "Type of POD source object"
---

# typ

**Code reference:** `pod(ipod)%typ` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/water_allocation_module.f90#L104), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/water_allocation_read.f90#L212,L220)).

10-character source object type code (default: `""`). At read time ([`water_allocation_read.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/water_allocation_read.f90#L227-L248)), `osrc`, `res`, `cha`, `hru`, `aqu`, `can`, and `wtow` attach `wallo_pod` to the corresponding source object. During simulation ([`wallo_start_day.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/wallo_start_day.f90#L120), [`wallo_withdraw.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/wallo_withdraw.f90#L43-L129)), withdrawals dispatch on `unl` (unlimited), `osrc`, `wtow`, `cha`, `can`, `res`, `aqu`, and `gwf` (empty branch in main `6f515368` and dev `9ad57fee`).
