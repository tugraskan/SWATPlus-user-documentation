---
description: This file controls the simulation time period and time step.
---

# time.sim

This file is read by [`time_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/time_read.f90#L28).

| **Field** | **Description** | **Type** | **Unit** | **Default** | **Range** |
| --------- | --------------- | -------- | -------- | ----------- | --------- |
| [day\_start](day_start.md) | Beginning day of the simulation | integer | day |  |  |
| [yrc\_start](yrc_start.md) | Beginning year of the simulation | integer | year |  |  |
| [day\_end](day_end.md) | Ending day of the simulation | integer | day |  |  |
| [yrc\_end](yrc_end.md) | Ending year of the simulation | integer | year |  |  |
| [step](step.md) | Time step of the simulation | integer | steps/day |  |  |
