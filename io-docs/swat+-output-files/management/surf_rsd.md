---
description: "Surface residue"
---

# surf_rsd

**Code reference:** `pl_mass(j)%abg_rsd_tot%m` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/organic_mineral_mass_module.f90#L180)).

Total fresh surface (above-ground) residue, summed over the plants in the HRU. On SWAT+ main this column printed `pl_mass(j)%rsd_tot%m`. This nominal field meaning applies to operation rows with the matching full prefix.

**Unit:** kg/ha.

This field belongs to a fixed or event-style report rather than the standard daily/monthly/yearly/average-annual series.

The [family warning](README.md) describes abbreviated management rows and a source write that expands the residue record. Those rows can place unrelated values under this heading; inspect the operation and its [write list](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/actions.f90#L347-L357) before interpreting it positionally.

[Back to the output table](README.md).
