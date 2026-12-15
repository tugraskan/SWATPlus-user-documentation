---
description: Total number of outgoing hydrographs
---

# out\_tot

**Code reference:** `ob(i)%src_tot` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L362)).

The number of outgoing hydrographs determines how many spatial objects receive flow from an object. Enter 0 when the object has no outgoing hydrographs. For each outgoing hydrograph, repeat the next four columns: obj_typ, obj_id, hyd_typ, and frac.

{% hint style="warning" %}
When GWFlow is active and a record lists any `aqu` receiver, SWAT+ [drops the last connection](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hyd_read_connect.f90#L303-L314) of that record, whether or not it is the `aqu` one.
{% endhint %}
