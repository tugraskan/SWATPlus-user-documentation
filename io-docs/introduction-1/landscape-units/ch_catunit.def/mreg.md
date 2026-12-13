---
description: "Number of regions"
---

# mreg

**Code reference:** `mreg` -> `db_mx%cha_reg` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/ch_read_elements.f90#L19), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/ch_read_elements.f90#L39), [stored](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/ch_read_elements.f90#L77)).

Total number of channel cataloging units defined in [`ch_catunit.def`](README.md) (`integer`, dimensionless, default `0`). In [`ch_read_elements.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/ch_read_elements.f90#L77), `mreg` is written to `db_mx%cha_reg` (overwritten at line 121 if [`ch_reg.def`](../ch_reg.def/README.md) exists); `db_mx%cha_reg` is used as a loop bound in [`calsoft_sed.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/calsoft_sed.f90#L42) and checked in [`ch_read_orders_cal.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/ch_read_orders_cal.f90#L126).
