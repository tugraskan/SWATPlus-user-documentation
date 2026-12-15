---
description: "Number of demand objects receiving manure from this allocation object"
---

# trn\_obs

**Code reference:** `mallo(imro)%trn_obs` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/manure_allocation_module.f90#L61), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/manure_allocation_read.f90#L52)).

Integer count (default `0`) of manure demand (receiving) objects in the allocation block. It allocates `mallo(imro)%trn` and controls receiver row reading in [`manure_allocation_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/manure_allocation_read.f90#L58-L83), daily demand evaluation and application in [`mallo_control.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/mallo_control.f90#L39-L51), and demand reporting in [`manure_demand_output.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/manure_demand_output.f90#L14).
