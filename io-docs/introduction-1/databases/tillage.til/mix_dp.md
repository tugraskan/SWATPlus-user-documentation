---
description: Depth of mixing caused by the tillage operation
---

# mix\_dp

**Code reference:** `tilldb(itl)%deptil` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/tillage_data_module.f90#L22)).

Depth of mixing, in mm. A value of 0 mixes nothing; a positive value below 10 is raised to 11 mm ([`mgt_newtillmix_cswat0.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/mgt_newtillmix_cswat0.f90#L123-L131)). The layer that contains the depth is mixed in proportion to the part above it ([`mgt_newtillmix_cswat0.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/mgt_newtillmix_cswat0.f90#L133-L147)).
