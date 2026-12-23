# Chapter 2:1 Surface Runoff

Surface runoff occurs whenever the rate of water application to the ground surface exceeds the rate of infiltration. When water is initially applied to a dry soil, the infiltration rate is usually very high. However, it will decrease as the soil becomes wetter. When the application rate is higher than the infiltration rate, surface depressions begin to fill. If the application rate continues to be higher than the infiltration rate once all surface depressions have filled, surface runoff will commence.

SWAT+ provides two methods for estimating HRU surface runoff volume: the SCS curve number procedure (Soil Conservation Service [SCS], 1972) and the Green & Ampt infiltration method (Green and Ampt, 1911). Simplified HRUs use a separate lumped curve-number water balance (see [Spatial Objects](../../../introduction/basin/spatial-objects.md)).

On an unponded HRU, the daily land-phase sequence accounts for canopy interception (under the Green & Ampt option), snow accumulation and melt, and landscape run-on to determine daily effective precipitation. Surface runoff calculations then update the daily curve number, compute surface runoff volume, optionally subtract crack-flow losses, add irrigation runoff, and estimate the peak runoff rate. Surface runoff storage lags runoff release from the HRU, and sub-daily simulations disaggregate landscape outflows into sub-daily hydrographs. This chapter covers:

* [2:1.1 Runoff Volume: SCS Curve Number Procedure](2-1.1-runoff-volume-scs-curve-number-procedure/README.md)
* [2:1.2 Runoff Volume: Green & Ampt Infiltration Method](2-1.2-runoff-volume-green-and-ampt-infiltration-method.md)
* [2:1.3 Peak Runoff Rate](2-1.3-peak-runoff-rate/README.md)
* [2:1.4 Surface Runoff Lag](2-1.4-surface-runoff-lag.md)
* [2:1.5 Sub-daily Hydrographs and Unit Hydrograph](2-1.5-unit-hydrograph.md)
* [2:1.6 Run-on and Landscape Routing](2-1.6-landscape-run-on.md)

See **Source Code Implementation** below for subroutine call order, code switches, input mappings, and numerical thresholds.

### Source Code Implementation

| Process | Relationship to current SWAT+ code |
| --- | --- |
| Surface runoff volume ([2:1.1](2-1.1-runoff-volume-scs-curve-number-procedure/README.md), [2:1.2](2-1.2-runoff-volume-green-and-ampt-infiltration-method.md)) | Dispatched from [`surface.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/surface.f90#L45-L57) via [`sq_volq.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_volq.f90#L22-L28) when `precip_eff > 0.1` mm (`gampt = 0` CN, `gampt = 1` Green & Ampt); simplified HRUs run a separate lumped CN balance in [`hru_lte_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_lte_control.f90#L113-L147). |
| Peak runoff rate ([2:1.3](2-1.3-peak-runoff-rate/README.md)) | Invoked in [`surface.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/surface.f90#L64-L67) when `qday > 1.e-6` mm, before HRU surface runoff lag. |
| Surface runoff lag ([2:1.4](2-1.4-surface-runoff-lag.md)) | Commented out inside [`surface.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/surface.f90#L61) (`!call sq_surfst`); executed later per HRU in [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L635). |
| Sub-daily hydrographs ([2:1.5](2-1.5-unit-hydrograph.md)) | Built in [`hru_hyds.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_hyds.f90#L194-L227) when `time%step > 1`. |
| Landscape run-on ([2:1.6](2-1.6-landscape-run-on.md)) | Routed in [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L273-L283) via [`rls_routesurf.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/rls_routesurf.f90#L32-L38) for unponded HRUs or directly to `wet(j)` for ponded HRUs. |
| Tributary transmission losses (retired) | HRU/subbasin procedure (`2:1.5` in SWAT 2009) is omitted; channel seepage runs only in [`ch_rtmusk.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L193-L208). |

The surface runoff method is selected by [gampt](../../../introduction-1/basin-1/codes.bsn/gampt.md) in `codes.bsn`: `gampt = 0` (default) uses the SCS curve number procedure, while `gampt = 1` uses the Green & Ampt infiltration method. For simplified HRUs (`hru_lte`), a separate lumped curve-number balance runs in [`hru_lte_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_lte_control.f90#L113-L147) (see [Spatial Objects](../../../introduction/basin/spatial-objects.md) and [`hru-lte.hru`](../../../introduction-1/hydrologic-response-units/hru-lte.hru/README.md)).

In [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L262-L283), SWAT+ first handles canopy interception ([`sq_canopyint.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_canopyint.f90#L51-L90), when `gampt = 1`), snow accumulation and melt ([`sq_snom.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_snom.f90#L51-L88)), and surface run-on (routing `hin_sur` into `wet(j)` when `ires > 0`, or calling [`rls_routesurf.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/rls_routesurf.f90#L32-L38) when `ires == 0` to accumulate daily effective precipitation `precip_eff`). At [`hru_control.f90#L313-L324`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L313-L324), ponded HRUs (`ires > 0`) zero `surfq(j)`, `irrig(j)%runoff`, and `sedyld(j)` before adding `ht2%sed`, whereas unponded HRUs (`ires == 0`) call [`surface.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/surface.f90#L45-L57) to update the daily curve number ([`sq_dailycn.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_dailycn.f90#L41-L55)), compute runoff volume ([`sq_volq.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_volq.f90#L22-L28)) when `precip_eff > 0.1` mm, subtract crack-flow volume when [crack](../../../introduction-1/basin-1/codes.bsn/crack.md) is enabled (`bsn_cc%crk == 1`, [`sq_crackflow.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_crackflow.f90#L34-L52)), and add irrigation runoff (`irrig(j)%runoff`):

[`surface.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/surface.f90#L45-L57)

```fortran
      !!calculate subdaily curve number value
      call sq_dailycn

      !! compute runoff - surfq in mm H2O
      if (precip_eff > 0.1) then
         call sq_volq

        !! adjust runoff for loss into crack volume
         if (surfq(j) > 0. .and. bsn_cc%crk == 1) call sq_crackflow
      end if

      !! add irrigation runoff and surface runon runoff
      surfq(j) = surfq(j) + irrig(j)%runoff
```

In [`surface.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/surface.f90#L61-L67), the legacy `!call sq_surfst` call is commented out so `qday = surfq(j)` passes unlagged runoff into [`ero_pkq.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ero_pkq.f90#L42-L54) whenever `qday > 1.e-6` mm (see [2:1.3 Peak Runoff Rate](2-1.3-peak-runoff-rate/README.md)). Later in the HRU step, [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L635) applies HRU surface runoff lag ([`sq_surfst.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_surfst.f90#L45-L69)), and [`hru_hyds.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_hyds.f90#L194-L227) generates sub-daily hydrographs when `time%step > 1`.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Surface runoff method (`0` CN, `1` G&A) | `bsn_cc%gampt` | [gampt](../../../introduction-1/basin-1/codes.bsn/gampt.md) in `codes.bsn` |
| Crack flow option (`1` active) | `bsn_cc%crk` | [crack](../../../introduction-1/basin-1/codes.bsn/crack.md) in `codes.bsn` |
| Spatial unit dispatch | `ob(icmd)%typ` | [Spatial Objects](../../../introduction/basin/spatial-objects.md) and [`hru-lte.hru`](../../../introduction-1/hydrologic-response-units/hru-lte.hru/README.md) |
| Impoundment / wetland status | `ires` (`hru(j)%dbs%surf_stor`) | [surf\_stor](../../../introduction-1/hydrologic-response-units/hru-data.hru/surf_stor.md) in `hru-data.hru` and [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L272) |
| Daily effective precipitation | `precip_eff` | Precipitation, snowmelt ([`sq_snom.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_snom.f90#L80)), canopy interception ([`sq_canopyint.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_canopyint.f90#L51-L90)), and surface run-on ([`rls_routesurf.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/rls_routesurf.f90#L33)) |
| Daily HRU surface runoff | `surfq(j)`, `qday` | Computed in [`surface.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/surface.f90#L45-L62) and lagged in [`sq_surfst.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_surfst.f90#L45-L69) |

### Changes from SWAT 2009

SWAT+ retires SWAT 2009 Section `2:1.5` (HRU/subbasin tributary-channel transmission losses, Lane 1982, 1983), moves channel seepage strictly to main-channel routing ([`ch_rtmusk.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L193-L208); see [Transmission Losses](../../section-7-main-channel-processes/water-routing/transmission-losses.md)), adds landscape surface run-on (`2:1.6`), and separates HRU-LTE simplified curve-number water balances into [`hru_lte_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_lte_control.f90#L113-L147).

### Related literature

* Bieger, K., J. G. Arnold, H. Rathjens, M. J. White, D. D. Bosch, P. M. Allen, M. Volk, and R. Srinivasan. (2017). Introduction to SWAT+, a completely restructured version of the Soil and Water Assessment Tool. *Journal of the American Water Resources Association*, 53(1), 115–130. [DOI](https://doi.org/10.1111/1752-1688.12482)
* Green, W. H., and G. A. Ampt. (1911). Studies on soil physics, 1: The flow of air and water through soils. *Journal of Agricultural Science*, 4, 1–24.
* Lane, L. J. (1982). Distributed model for small semiarid watersheds. *Journal of the Hydraulics Division*, ASCE, 108(HY10), 1114–1131.
* Lane, L. J. (1983). Chapter 19: Transmission losses. In *National Engineering Handbook*, Section 4: Hydrology. U.S. Department of Agriculture, Soil Conservation Service.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §2:1. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
* Soil Conservation Service (SCS). (1972). *National Engineering Handbook*, Section 4: Hydrology, Chapters 4–10. U.S. Department of Agriculture.
