---
description: "Length of the main channel within the subbasin"
---

# l

**Code reference:** `ch_hyd(ich)%l` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/channel_data_module.f90#L77)).

Length of the main channel within the subbasin (`km`, struct default `0.1`). Values `<= 0.` are replaced with `0.0010` in [`ch_read_hyd.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/ch_read_hyd.f90#L56).
