---
description: "Surface-residue phosphorus mineralization diagnostic cleared before output"
---

# rsd_laborg_p

**Code reference:** `hnb_d(j)%rsd_laborg_p` ([writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_output.f90#L73)); matching component in basin and LSU records.

In the static carbon route (`cswat = 0`), `rsd_decomp` adds 80% of decomposed surface-residue P to labile P and 20% to active organic P, adding only `0.8 * decomp%p` to `hnb_d(j)%rsd_laborg_p`. The very next routine, `nut_nminrl`, clears that diagnostic before output. The SWAT-C residue routines (`cswat = 2`) also leave this legacy field at zero. In `aa4179fe`, the column is therefore always `0.000`. [Surface-residue pools](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/rsd_decomp.f90#L118-L127), [Call order](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_control.f90#L388-L404), [Legacy reset](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/nut_nminrl.f90#L82-L88), [SWAT-C reset](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cbn_rsd_transfer.f90#L58-L64).

**Unit:** kg P/ha for daily, monthly, and yearly rows; kg P/ha/year for average-annual rows (units line prints `kgha`).

See [spatial and time aggregation](README.md#spatial-and-time-aggregation) for how daily values are combined.

[Back to the output table](README.md).
