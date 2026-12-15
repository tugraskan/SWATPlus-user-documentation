---
description: This file specifies which elements a Routing Unit contains.
---

# rout\_unit.def

This file defines the list of elements belonging to each Routing Unit, read by [`ru_read_elements.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/ru_read_elements.f90#L92-L171).

| **Field** | **Description** | **Type** | **Unit** | **Default** | **Range** |
| --------- | --------------- | -------- | -------- | ----------- | --------- |
| [id](id-rout_unit.def.md) | Routing Unit definition ID (read but not used by SWAT+ dev (5d5a7a53)) | integer |  |  |  |
| [name](name-rout_unit.def.md) | Name of the Routing Unit | string |  |  |  |
| [elem\_tot](elem_tot.md) | Number of columns to read for list of elements in the Routing Unit | integer |  |  |  |
| [elements](elements.md) | First column listing elements in the Routing Unit | integer |  |  |  |
