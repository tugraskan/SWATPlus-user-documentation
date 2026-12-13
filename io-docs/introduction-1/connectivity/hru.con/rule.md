---
description: Intended flow-control decision table in flo_con.dtl (does not change outflow in dev 9ad57fee)
---

# rule

**Code reference:** `ob(i)%ruleset` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hydrograph_module.f90#L353)).

Name of a flow-control decision table in flo\_con.dtl. SWAT+ dev (`9ad57fee`) [matches the name to a table](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/dtbl_flocon_read.f90#L77-L87), but no routing calculation uses the match, so it does not change the outflow of the object. A name that matches no table gives no warning. Use null.
