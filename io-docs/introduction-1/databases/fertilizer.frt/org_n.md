---
description: Fraction of fertilizer that is organic N
---

# org\_n

**Code reference:** `fertdb(it)%forgn` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/fertilizer_data_module.f90#L9)).

Mass fraction of the fertilizer that is organic N, in kg N per kg fertilizer. The soil pools that receive it depend on the carbon setting and `rtof` ([`pl_fert.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/pl_fert.f90#L89-L136)). When carbon = 2, added organic carbon is taken as 10 times the organic N ([`pl_fert.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/pl_fert.f90#L55-L57)).
