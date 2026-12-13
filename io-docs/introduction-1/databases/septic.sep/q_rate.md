---
description: Per-capita septic tank effluent flow rate (read but not used by the model)
---

# q\_rate

**Code reference:** `sepdb(is)%qs` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/septic_data_module.f90#L7)).

McCray et al. (2005) proposed 0.227 m3/capita/day as the median value for the United States based on the data collected from various sources.

#### References

> McCray et al. (2005)

SWAT+ dev (9ad57fee) reads this value from `septic.sep` but does not use it in model calculations.
