---
description: Soluble phosphorus transported in surface runoff (kg P/ha).
---

# surqsolp

**Code reference:** [`nut_solp.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/nut_solp.f90#L63-L72), [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_control.f90#L882)

Soluble phosphorus transported in surface runoff during the reporting period.

**Unit:** `kg/ha` (`kg P/ha`).

In full HRUs, [`nut_solp.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/nut_solp.f90#L63-L72) first adds incoming runon soluble phosphorus (`ht1%solp`) to the top-layer labile phosphorus pool `soil1(j)%mp(1)%lab` and computes daily surface loss:

$$
\text{surqsolp} = \min\!\left(\frac{\text{P}_{\text{lab},1} \cdot \text{surfq}}{\text{bd}_1 \cdot d_1 \cdot \text{phoskd} + 1},\ \text{P}_{\text{lab},1}\right)
$$

where $\text{P}_{\text{lab},1}$ is the top-layer labile phosphorus pool (`kg P/ha`), $\text{surfq}$ is daily surface runoff (`mm`), $\text{bd}_{1}$ is top-layer bulk density (`t/m^3`), $d_{1}$ is top-layer depth (`mm`), and $\text{phoskd}$ is the phosphorus soil partitioning coefficient (`hru(j)%nut%phoskd`, `m^3/t`).

Later in the daily HRU step, `surqsolp(j)` can be updated by urban buildup/washoff ([`hru_urban.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_urban.f90#L171-L172), [`hru_urbanhr.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_urbanhr.f90#L122-L123)), surface runoff lag ([`stor_surfstor.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/stor_surfstor.f90#L199)), and structural practices ([`smp_filter.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/smp_filter.f90#L222-L231), [`smp_grass_wway.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/smp_grass_wway.f90#L184), [`smp_bmpfixed.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/smp_bmpfixed.f90#L53), [`hru_urb_bmp.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_urb_bmp.f90#L38-L40)) before [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_control.f90#L882) writes it to `hls_d(j)%surqsolp`. In [`smp_filter.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/smp_filter.f90#L226-L230), section 2 of the filter strip assigns `29.3 + 0.51 * surq_remove2` to an unused variable `remove21` instead of `remove2`, so `remove2` retains the preceding particulate-P removal value (`0.903 * sed_remove2`). Wetland releases route soluble phosphorus into `sedminpa` and `sedminps` rather than `surqsolp`.

In HRU-LTE, [`hru_lte_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_lte_control.f90#L398) sets `hltls_d(isd)%surqsolp = 0.`. Landscape unit and basin writers aggregate `hls_d` by area fraction (`ru_frac` and `bsn_frac`). Monthly and yearly files report sums, and average-annual files divide accumulated totals by `time%yrs_prt` ([`output_landscape_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L1002-L1303)).
