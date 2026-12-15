---
description: Type of hydrograph to print
---

# hyd\_typ

**Code reference:** `ob_out(ii)%hydtyp` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L265)).

Mapped to `ob_out(i)%hydno` in [`object_read_output.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/object_read_output.f90#L78-L116) and dispatched daily in [`obj_output.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/obj_output.f90#L35-L165) (note that `solnut_ly` and `solnut_pr` do not write a header line when opened). The following hydrographs and object outputs can be printed:

| Hydrograph Code | Description                                 | Object type |
| --------------- | ------------------------------------------- | ----------- |
| tot             | Total flow                                  | all         |
| rhg             | Percolation                                 | hru, ru     |
| sur             | Surface runoff                              | hru, ru     |
| lat             | Lateral flow                                | hru, ru     |
| til             | Tiledrain flow                              | hru, ru     |
| sol\_water      | Soil moisture                               | hru         |
| solnut\_ly      | Soil nutrients (N and P) by layer           | hru         |
| solnut\_pr      | Soil nutrients (N and P) for entire profile | hru         |
| plant           | Plant status                                | hru         |
| cha\_fp         | Channel and floodplain water balance        | sdc         |
