---
description: Nitrate transported in subsurface lateral soil flow (kg N/ha).
---

# lat3no3

**Code reference:** [`nut_nlch.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/nut_nlch.f90#L130-L137), [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_control.f90#L881), [`output_landscape_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L434)

Nitrate nitrogen (`NO3-N`) transported in lateral subsurface flow across the soil profile during the reporting period (stored in Fortran as `latno3` and printed under heading `lat3no3`).

**Unit:** `kg/ha` (`kg N/ha`).

In full HRUs, [`nut_nlch.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/nut_nlch.f90#L130-L137) sums `ssfnlyr = co * soil(j)%ly(jj)%flat` (capped by layer `no3`) over all soil layers into `latno3(j)`. Subsequently, [`swr_substor.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/swr_substor.f90#L53-L71) lags lateral nitrate through subsurface storage `bss(2,j)` using `hru(j)%hyd%lat_ttime`, and [`smp_bmpfixed.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/smp_bmpfixed.f90#L59) (or the inactive [`hru_urb_bmp.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_urb_bmp.f90#L33-L35)) can reduce `latno3(j)` before [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_control.f90#L881) copies it to `hls_d(j)%latno3`.

In HRU-LTE, [`hru_lte_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_lte_control.f90#L397) sets `hltls_d(isd)%latno3 = 0.`. Landscape unit and basin writers aggregate `hls_d` by area fraction (`ru_frac` and `bsn_frac`). Monthly and yearly files report sums, and average-annual files divide accumulated totals by `time%yrs_prt` ([`output_landscape_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L1002-L1303)).
