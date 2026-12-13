---
description: Irrigation operation name
---

# name (irr.ops)

**Code reference:** `irrop_db(irr_op)%name` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/mgt_operations_module.f90#L6), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/mgt_read_irrops.f90#L48)).

The name of the irrigation operation is a primary key matched when irrigation operations are scheduled in [**management.sch**](../../landuse-and-management/management.sch/README.md) ([`read_mgtops.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/read_mgtops.f90#L96-L97)) or [**lum.dtl**](../../decision-tables/lum.dtl/README.md) ([`dtbl_lum_read.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/dtbl_lum_read.f90#L139-L161)). All names in **irr.ops** must be unique.

| Name            | Description       |
| --------------- | ----------------- |
| sprinkler\_med  | Medium sprinkler  |
| sprinkler\_high | High sprinkler    |
| drip            | Drip irrigation   |
| furrow          | Furrow irrigation |
