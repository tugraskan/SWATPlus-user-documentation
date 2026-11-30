---
description: Nitrate lost in tile drainage flow (kg N/ha).
---

# tileno3

**Code reference:** [`nut_nlch.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/nut_nlch.f90#L99-L127), [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_control.f90#L885)

Nitrate nitrogen (`NO3-N`) exported in tile drainage flow during the reporting period.

**Unit:** `kg/ha` (`kg N/ha`).

In full HRUs, when the tile-drain layer (`hru(j)%lumv%ldrain`) is reached and `qtile > 0`, [`nut_nlch.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/nut_nlch.f90#L99-L127) sums upper-limit water (`ul_sum`) and nitrate (`no3_sum`) from the drain layer down to the bottom soil layer, computes a tile-flow concentration `co`, sets `tileno3(j) = co * hru(j)%nut%nperco_lchtile * qtile`, and subtracts that mass downward across those layers (capping at available `no3`).

Subsequently, [`swr_substor.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/swr_substor.f90#L54-L73) lags tile nitrate through subsurface storage `bss(4,j)` using `hru(j)%lumv%tile_ttime`, and if the HRU is a saturated-buffer source HRU, [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_control.f90#L638-L653) diverts `frac_src` of `tileno3(j)` to the receiving buffer HRU and leaves `(1 - frac_src) * tileno3(j)` before copying it to `hls_d(j)%tileno3` ([`hru_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_control.f90#L885)).

In HRU-LTE, [`hru_lte_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_lte_control.f90#L401) sets `hltls_d(isd)%tileno3 = 0.`. Landscape unit and basin writers aggregate `hls_d` by area fraction (`ru_frac` and `bsn_frac`). Monthly and yearly files report sums, and average-annual files divide accumulated totals by `time%yrs_prt` ([`output_landscape_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L1002-L1303)).
