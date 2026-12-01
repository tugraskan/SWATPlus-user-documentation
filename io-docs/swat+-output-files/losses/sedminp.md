---
description: Mineral phosphorus (active plus stable) transported with sediment in surface runoff (kg P/ha).
---

# sedminp

**Code reference:** [`nut_psed.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/nut_psed.f90#L56-L83), [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_control.f90#L884)

Sediment-attached mineral phosphorus transported in surface runoff during the reporting period, computed as the sum of active (`sedminpa`) and stable (`sedminps`) mineral phosphorus losses (`kg P/ha`).

**Unit:** `kg/ha` (`kg P/ha`; note that the shared units header prints `sedmin` as `kg/ha`, [`output_landscape_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L463)).

In full HRUs, [`nut_psed.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/nut_psed.f90#L59-L83) partitions attached phosphorus loss `sedp` into `sedminpa(j)` and `sedminps(j)`. In this revision, `fr_actmin` is calculated using `soil1(j)%mp(1)%sta` (stable mineral P) and `fr_stamin` using `soil1(j)%mp(1)%act` (active mineral P), and each loss is then capped against and subtracted from `mp(1)%act` and `mp(1)%sta`, respectively.

Wetland outflow splits released soluble phosphorus equally between `sedminps(j)` and `sedminpa(j)` ([`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/wetland_control.f90#L267-L268)). Both components can also be modified by surface lag ([`stor_surfstor.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/stor_surfstor.f90#L200-L201)) and conservation or BMP practices ([`smp_filter.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/smp_filter.f90#L216-L217), [`smp_grass_wway.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/smp_grass_wway.f90#L181-L182), [`smp_bmpfixed.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/smp_bmpfixed.f90#L49-L50), [`hru_urb_bmp.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_urb_bmp.f90#L48-L49)) before [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_control.f90#L884) writes `sedminpa(j) + sedminps(j)` to `hls_d(j)%sedminp`.

In HRU-LTE, [`hru_lte_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_lte_control.f90#L400) sets `hltls_d(isd)%sedminp = 0.`. Landscape unit and basin writers aggregate `hls_d` by area fraction (`ru_frac` and `bsn_frac`). Monthly and yearly files report sums, and average-annual files divide accumulated totals by `time%yrs_prt` ([`output_landscape_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L1002-L1303)).
