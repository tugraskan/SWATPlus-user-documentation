---
description: Sediment yield transported out of the landscape unit (t/ha).
---

# sedyld

**Code reference:** [`ero_ysed.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ero_ysed.f90#L51-L71), [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_control.f90#L877), [`hru_lte_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_lte_control.f90#L358-L393)

Sediment yield transported out of the HRU, HRU-LTE, LSU, or basin during the reporting period.

**Unit:** `t/ha` (written in the units header as `tons`).

In full HRUs without a wetland (`ires == 0`), [`ero_ysed.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ero_ysed.f90#L55) calculates upland sediment yield (`t`) with MUSLE when surface runoff and peak flow exceed `1.e-6`, and [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_control.f90#L313-L342) adds routed surface runon sediment (`ht2%sed`) or wetland outflow plus bypass ([`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/wetland_control.f90#L253)). Lateral and tile flow sediment is added by [`swr_latsed.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/swr_latsed.f90#L37-L42), which adds the `(latq + qtile) * lat_sed / 100000` term twice (first scaled by `area_ha` and then without `area_ha`).

Urban buildup/washoff ([`hru_urban.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_urban.f90#L153-L154), which blends the impervious wash-off load in `t/ha`) and conservation or BMP practices ([`smp_filter.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/smp_filter.f90#L134-L135), [`smp_grass_wway.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/smp_grass_wway.f90#L180), [`smp_bmpfixed.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/smp_bmpfixed.f90#L46), [`hru_urb_bmp.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_urb_bmp.f90#L29-L31)) can further modify `sedyld(j)` before [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_control.f90#L877) divides by `hru(j)%area_ha` to populate `hls_d(j)%sedyld`.

In HRU-LTE, [`hru_lte_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_lte_control.f90#L351-L393) computes MUSLE using `1000 * area_ha`, adds subsurface sediment `qssub` computed with `area_ha / 1000`, and sets `hltls_d(isd)%sedyld = sedin / (100 * area_ha)`. Landscape unit and basin writers aggregate `hls_d` by area fraction (`ru_frac` and `bsn_frac`). Monthly and yearly files report sums, and average-annual files divide accumulated totals by `time%yrs_prt` ([`output_landscape_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L1002-L1303)).
