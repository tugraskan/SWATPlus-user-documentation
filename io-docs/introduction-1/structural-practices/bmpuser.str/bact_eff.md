---
description: Bacteria removal by BMP (not applied in SWAT+ dev (5d5a7a53))
---

# bact\_eff

**Code reference:** `bmpuser_db(ibmpop)%bmp_bac` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/mgt_operations_module.f90#L67)).

In SWAT+ main (6f515368) and dev (5d5a7a53), this value is read from bmpuser.str and copied to the HRU, but it is not used in any calculation. Changing this value does not change bacteria removal.
