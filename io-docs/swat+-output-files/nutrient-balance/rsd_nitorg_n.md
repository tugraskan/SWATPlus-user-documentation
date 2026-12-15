---
description: "Surface-residue nitrogen mineralization diagnostic cleared before output"
---

# rsd_nitorg_n

**Code reference:** `hnb_d(j)%rsd_nitorg_n` ([writer](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hru_output.f90#L73)); matching component in basin and LSU records.

In the static carbon route (`cswat = 0`), `rsd_decomp` adds 80% of decomposed surface-residue N to soil nitrate and 20% to active organic N, adding only `0.8 * decomp%n` to `hnb_d(j)%rsd_nitorg_n`. The very next routine, `nut_nminrl`, clears that diagnostic before output. The SWAT-C residue routines (`cswat = 2`) also leave this legacy field at zero. In `5d5a7a53`, the column is therefore always `0.000`. [Surface-residue pools](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/rsd_decomp.f90#L118-L127), [Call order](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hru_control.f90#L388-L404), [Legacy reset](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/nut_nminrl.f90#L82-L88), [SWAT-C reset](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/cbn_rsd_transfer.f90#L60-L66).

**Unit:** kg N/ha for daily, monthly, and yearly rows; kg N/ha/year for average-annual rows (units line prints `kgha`).

See [spatial and time aggregation](README.md#spatial-and-time-aggregation) for how daily values are combined.

[Back to the output table](README.md).
