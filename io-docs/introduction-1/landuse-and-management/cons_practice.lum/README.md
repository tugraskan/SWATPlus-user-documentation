---
description: >-
  This file lists the USLE P values and slope lengths for various conservation
  practices.
---

# cons\_practice.lum

This file defines conservation-practice USLE P factors and maximum slope lengths read by [`cons_prac_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/cons_prac_read.f90#L25-L47). In SWAT+ dev (`5d5a7a53`), [slp\_len\_max](slp_len_max.md) is read and stored in a temporary variable `sl_len`, but does not alter the HRU USLE `LS` factor ([`plant_init.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/plant_init.f90#L376-L379)).

| **Field** | **Description** | **Type** | **Unit** | **Default** | **Range** |
| --------- | --------------- | -------- | -------- | ----------- | --------- |
| [name](name_consp.md) | Name of the conservation practice | string | n/a | n/a | n/a |
| [usle\_p](usle_p.md) | USLE P factor | real | none | 1.0 | 0.0-1.0 |
| [slp\_len\_max](slp_len_max.md) | Maximum slope length (does not alter `usle_ls` in dev 5d5a7a53) | real | m | 1.0 |  |
