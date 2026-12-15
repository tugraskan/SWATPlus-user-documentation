---
description: "Object index or condition-specific number"
---

# ob_num

**Code reference:** `dtbl_flo(i)%cond(ic)%ob_num` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/conditional_module.f90#L10)).

Index of the object the condition reads, in the array chosen by the [condition variable](var.md): HRU, reservoir, aquifer, channel, and so on. 0 means the current object that the table is being evaluated for. A few conditions, such as `month`, `jday`, and `year_cal`, do not use it. [`conditions.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/conditions.f90#L66-L70) · [`conditions.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/conditions.f90#L744-L747) In saturated-buffer tables the current object is the source HRU. For `dtbl_mx` and `dtbl_pod_fr` the water allocation routine evaluates the conditions with the object number left in `j` (0, or the POU of an earlier `dtbl_por_fr` table), so enter a positive number for object conditions there. On SWAT+ dev the `dtbl_mx` actions run with the current POU as their object. [`wallo_start_day.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/wallo_start_day.f90#L152-L192) · [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hru_control.f90#L637-L643)
