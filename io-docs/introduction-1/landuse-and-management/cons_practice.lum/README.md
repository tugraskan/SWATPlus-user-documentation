---
description: >-
  This file lists the USLE P values and slope lengths for various conservation
  practices.
---

# cons\_practice.lum

This file defines conservation-practice USLE P factors and maximum slope lengths read by [`cons_prac_read.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/cons_prac_read.f90#L25-L47). In SWAT+ dev (`9ad57fee`), [slp\_len\_max](slp_len_max.md) is read and stored in a temporary variable `sl_len`, but does not alter the HRU USLE `LS` factor ([`plant_init.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/plant_init.f90#L376-L379)).

| **Field** | **Description** | **Type** | **Unit** | **Default** | **Range** |
| --------- | --------------- | -------- | -------- | ----------- | --------- |
| [name](name_consp.md) | Name of the conservation practice | string | n/a | n/a | n/a |
| [usle\_p](usle_p.md) | USLE P factor | real | none | 1.0 | 0.0-1.0 |
| [slp\_len\_max](slp_len_max.md) | Maximum slope length (does not alter `usle_ls` in dev 9ad57fee) | real | m | 1.0 |  |
