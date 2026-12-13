---
description: Bacteria removal by BMP (not applied in SWAT+ dev (9ad57fee))
---

# bact\_eff

**Code reference:** `bmpuser_db(ibmpop)%bmp_bac` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/mgt_operations_module.f90#L67)).

In SWAT+ main (6f515368) and dev (9ad57fee), this value is read from bmpuser.str and copied to the HRU, but it is not used in any calculation. Changing this value does not change bacteria removal.
