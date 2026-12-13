---
description: Plant population (read but not used in dev 9ad57fee)
---

# plnt\_pop

**Code reference:** `pcomdb(icom)%pl(iplt)%pop` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/plant_data_module.f90#L132), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/readpcom.f90#L70)).

Real value (default `0.0`) intended to specify initial plant population. Although [`plant_init.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/plant_init.f90#L332-L337) checks `pcom(j)%plcur(ipl)%pop_com`, that field is never populated from `pcomdb(icom)%pl(iplt)%pop`.

*(Note: In SWAT+ main (6f515368) and dev (9ad57fee), this column is parsed into memory but is not used in simulation calculations).*
