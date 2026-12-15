---
description: "Stored dissolved oxygen"
---

# dox_stor

**Code reference:** `wet(j)%dox` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L44)).

Dissolved oxygen mass in the storage hydrograph comes from initialization and inflow. A low remaining water volume can clear it. [Initialization conversion](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L1287-L1308), [Low-volume reset](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/res_sediment.f90#L17-L24)

**Unit:** kg.

See [oxygen and temperature values](README.md#oxygen-and-temperature-values) and [reporting periods](README.md#how-to-read-the-reporting-periods).

[Back to the output table](README.md).
