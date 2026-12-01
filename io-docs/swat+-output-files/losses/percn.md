---
description: Nitrate percolating below the bottom soil layer in HRU losses output files (header-only at other levels).
---

# percn

**Code reference:** [`nut_nlch.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/nut_nlch.f90#L140-L148), [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_control.f90#L857), [`hru_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_output.f90#L81-L281)

Nitrate nitrogen (`NO3-N`) percolating past the bottom layer of the soil profile during the reporting period.

**Unit:** `kg/ha` (`kg N/ha`).

In full HRUs, [`nut_nlch.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/nut_nlch.f90#L140-L148) computes `percnlyr = min(co * prk, no3)` for each layer and sets `percn(j)` from the bottom layer (`jj == soil(j)%nly`). [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_control.f90#L857) copies `percn(j)` into the plant-and-weather daily record `hpw_d(j)%percn`, and [`hru_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_output.f90#L81-L281) appends `hpw_d(j)%percn`, `hpw_m(j)%percn`, `hpw_y(j)%percn`, and `percn_aa = hpw_a(j)%percn / time%yrs_prt` as the 22nd column of `hru_ls_*` whenever `pco%ls_hru` printing is enabled (regardless of `pco%pw_hru`).

Like `hls_a`, `hpw_a` accumulates completed calendar months on `time%end_mo == 1` and divides by `time%yrs_prt` at `time%end_sim == 1`, omitting any trailing partial month ([`hru_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_output.f90#L100-L281)). Although `percn` appears in the shared 22-column header and units record ([`output_landscape_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L444)), `basin_ls_*`, `lsunit_ls_*`, and `hru-lte_ls_*` stop writing data at `satexn` (19 columns) and omit this value.
