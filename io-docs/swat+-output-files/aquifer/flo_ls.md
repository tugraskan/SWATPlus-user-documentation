---
description: "Groundwater flow assigned to receiving aquifer objects"
---

# flo_ls

**Code reference:** `aqu_d(iaq)%flo_ls` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aquifer_module.f90#L54); [routing calculation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_1d_control.f90#L383-L400)).

Groundwater flow routed from the aquifer to receiving aquifer objects (`aqu`). The 1-D controller sums `aqu_d(iaq)%flo * ob(iob_out)%frac_out(iout)` over outgoing connections whose hydrograph type is `tot` and whose receiver type is `aqu`. Despite the `flo_ls` name and the source comment mentioning landscape elements, this branch matches only `aqu` receivers, not HRUs or routing units.

**Unit:** mm.

Monthly and yearly outputs sum daily exchanges; average-annual output divides accumulated yearly totals by `time%yrs_prt` ([accumulation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aquifer_output.f90#L17-L68)). Basin output weights by `aqu_prm(iaq)%area_ha / bsn%area_tot_ha` ([basin aggregation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_aquifer_output.f90#L19-L22)); because the denominator is the full basin area rather than the sum of aquifer areas, this is not necessarily a normalized mean over aquifers alone.

[Back to the output table](README.md).
