---
description: Street sweeping operation name
---

# name (sweep.ops)

**Code reference:** `sweepop_db(isweepop)%name` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/mgt_operations_module.f90#L135), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/mgt_read_sweepops.f90#L47)).

The name of the street sweeping operation is a primary key matched when `swep` operations are scheduled in [**management.sch**](../../landuse-and-management/management.sch/README.md) ([`read_mgtops.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/read_mgtops.f90#L176-L177), [`mgt_sched.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/mgt_sched.f90#L480)). Street sweeping is not supported as a `lum.dtl` action in SWAT+ dev (`9ad57fee`). All names in **sweep.ops** must be unique.

| Name      | Description              |
| --------- | ------------------------ |
| high\_eff | High-efficiency sweeping |
