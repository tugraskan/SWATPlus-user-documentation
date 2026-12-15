---
description: Per-capita septic tank effluent flow rate (read but not used by the model)
---

# q\_rate

**Code reference:** `sepdb(is)%qs` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/septic_data_module.f90#L7)).

McCray et al. (2005) proposed 0.227 m3/capita/day as the median value for the United States based on the data collected from various sources.

#### References

> McCray et al. (2005)

SWAT+ dev (5d5a7a53) reads this value from `septic.sep` but does not use it in model calculations.
