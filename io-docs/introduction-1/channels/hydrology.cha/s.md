---
description: "Average longitudinal slope of the main channel"
---

# s

**Code reference:** `ch_hyd(ich)%s` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/channel_data_module.f90#L76)).

Average longitudinal slope of the main channel (`m/m`, struct default `0.01`). Values `<= 0.` are replaced with `0.0001` in [`ch_read_hyd.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/ch_read_hyd.f90#L53).
