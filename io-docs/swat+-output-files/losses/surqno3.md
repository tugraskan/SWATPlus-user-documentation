---
description: Nitrate transported in surface runoff (kg N/ha).
---

# surqno3

**Code reference:** [`nut_nlch.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/nut_nlch.f90#L77-L96), [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_control.f90#L880)

Nitrate nitrogen (`NO3-N`) transported in surface runoff during the reporting period.

**Unit:** `kg/ha` (`kg N/ha`).

In full HRUs, [`nut_nlch.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/nut_nlch.f90#L77-L96) computes mobile-water nitrate concentration `co` in layer 1 from `soil1(j)%mn(1)%no3` and total mobile water (`prk + surfq + flat + 1.e-10`, plus `qtile` if `ldrain == 1`), and calculates surface runoff nitrate:

$$
\text{surqno3} = \min\!\left(\text{surfq} \cdot \text{nperco} \cdot co,\ \text{NO}_{3,1}\right)
$$

where $\text{surfq}$ is daily surface runoff (`mm`), $\text{nperco}$ is the nitrate percolation coefficient (`hru(j)%nut%nperco`), $co$ is mobile-water nitrate concentration (`kg N/(ha*mm)`), and $\text{NO}_{3,1}$ is the top soil layer nitrate pool (`kg N/ha`).

Before [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_control.f90#L880) copies `surqno3(j)` into `hls_d(j)%surqno3`, the value can be updated by wetland outflow and bypass ([`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/wetland_control.f90#L264)), urban buildup/washoff ([`hru_urban.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_urban.f90#L165-L166), [`hru_urbanhr.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_urbanhr.f90#L116-L117)), surface runoff lag ([`stor_surfstor.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/stor_surfstor.f90#L198)), and structural practices ([`smp_filter.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/smp_filter.f90#L193-L202), [`smp_grass_wway.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/smp_grass_wway.f90#L186), [`smp_bmpfixed.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/smp_bmpfixed.f90#L58), [`hru_urb_bmp.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_urb_bmp.f90#L33-L34)).

In HRU-LTE, [`hru_lte_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_lte_control.f90#L396) sets `hltls_d(isd)%surqno3 = 0.`. Landscape unit and basin writers aggregate `hls_d` by area fraction (`ru_frac` and `bsn_frac`). Monthly and yearly files report sums, and average-annual files divide accumulated totals by `time%yrs_prt` ([`output_landscape_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L1002-L1303)).
