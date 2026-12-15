---
description: Intended flow-control decision table in flo_con.dtl (does not change outflow in dev 5d5a7a53)
---

# rule

**Code reference:** `ob(i)%ruleset` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L353)).

Name of a flow-control decision table in flo\_con.dtl. SWAT+ dev (`5d5a7a53`) [matches the name to a table](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/dtbl_flocon_read.f90#L77-L87), but no routing calculation uses the match, so it does not change the outflow of the object. A name that matches no table gives no warning. Use null.
