---
description: "HRU changed by the action"
---

# ob_num

**Code reference:** `dtbl_scen(i)%act(iac)%ob_num` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/conditional_module.f90#L19)).

HRU number the action changes. 0 means the HRU currently being processed by the daily update, which is the usual entry. A positive number applies the change to that HRU each time any HRU satisfies the conditions. [`actions.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/actions.f90#L1009-L1011) · [`time_control.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/time_control.f90#L218-L226)
