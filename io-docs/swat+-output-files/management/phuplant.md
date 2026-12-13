---
description: "Plant heat-unit fraction"
---

# phuplant

**Code reference:** `pcom(j)%plcur(ipl)%phuacc` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/plant_module.f90#L50)).

Plant heat-unit fraction. This nominal field meaning applies to operation rows with the matching full prefix.

**Unit:** fraction.

This field belongs to a fixed or event-style report rather than the standard daily/monthly/yearly/average-annual series.

The [family warning](README.md) describes abbreviated management rows and a source write that expands the residue record. Those rows can place unrelated values under this heading; inspect the operation and its [write list](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/actions.f90#L347-L357) before interpreting it positionally. Scheduled `DRAIN_CONTROL` indexes `plcur(j)%phuacc` by HRU number `j` instead of plant index ([`mgt_sched.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/mgt_sched.f90#L504)). The printed units row says `deg_c`, but the [plant heat-unit update](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/pl_nut_demand.f90#L64-L72) accumulates a normalized fraction.

[Back to the output table](README.md).
