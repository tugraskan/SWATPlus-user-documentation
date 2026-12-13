---
description: Number of the object to print output for
---

# obj\_typ\_no

**Code reference:** `ob_out(ii)%obtypno` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hydrograph_module.f90#L264)).

Within-type sequential number of the object to print output for (integer; Fortran struct default: `0`). In [`object_read_output.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/object_read_output.f90#L58-L75), setting `obj_typ_no = 0` with `obj_typ = hru` sets `ob_out(i)%objno = 0`. In [`obj_output.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/obj_output.f90#L48-L164), `objno = 0` loops over all HRUs in the same file for `sol_water`, `solnut_ly`, `solnut_pr`, and `plant` (and over all SWAT-DEG channels for `cha_fp`). Hydrograph outputs (`tot`, `rhg`, `sur`, `lat`, `til`) require a positive object number.
