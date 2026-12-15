---
description: Object ID of the element
---

# obj\_id

**Code reference:** `ru_elem(i)%obtypno` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L496)).

The object ID of the element is a foreign key referencing [id](../../connectivity/hru.con/id.md) of the object in its corresponding [connect](../../connectivity/hru.con/) file (for the object type given in [obj\_typ](obj_typ.md)).

During element setup in [`ru_read_elements.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/ru_read_elements.f90#L144-L162), SWAT+ maps `obtypno` to the global object index `ru_elem(ii)%obj` using the type's starting offset (`sp_ob1%<typ> + obtypno - 1`).
