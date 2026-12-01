---
description: "Phosphorus moving from the organic pool to labile pool"
---

# org_lab_p

**Code reference:** `bnb_d%org_lab_p` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L92)).

In `cswat = 0`, `nut_nminrl` records phosphorus mineralized from the stable humus organic P pool (`hsta(k)%p`) into labile P. When `cswat = 2` (SWAT-C), `cbn_rsd_transfer` resets this legacy diagnostic to `0.` and the CENTURY/SWAT-C transformations leave it at zero. [Static humus P transfer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/nut_nminrl.f90#L129-L145), [SWAT-C reset](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cbn_rsd_transfer.f90#L58-L64).

**Unit:** kg P/ha for daily, monthly, and yearly rows; kg P/ha/year for average-annual rows (units line prints `kgha`).

See [spatial and time aggregation](README.md#spatial-and-time-aggregation) for how daily values are combined.

[Back to the output table](README.md).
