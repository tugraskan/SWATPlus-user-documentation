---
description: "Plant heat-unit fraction"
---

# phuplant

**Code reference:** `pcom(j)%plcur(ipl)%phuacc` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/plant_module.f90#L50)).

Plant heat-unit fraction. This nominal field meaning applies to operation rows with the matching full prefix.

**Unit:** fraction.

This field belongs to a fixed or event-style report rather than the standard daily/monthly/yearly/average-annual series.

The [family warning](README.md) describes abbreviated management rows and a source write that expands the residue record. Those rows can place unrelated values under this heading; inspect the operation and its [write list](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/actions.f90#L347-L357) before interpreting it positionally. Scheduled `DRAIN_CONTROL` indexes `plcur(j)%phuacc` by HRU number `j` instead of plant index ([`mgt_sched.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/mgt_sched.f90#L504)). The printed units row says `deg_c`, but the [plant heat-unit update](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/pl_nut_demand.f90#L64-L72) accumulates a normalized fraction.

[Back to the output table](README.md).
