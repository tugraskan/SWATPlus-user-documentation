# Chapter 2:1 Surface Runoff

Surface runoff occurs whenever the rate of water application to the ground surface exceeds the rate of infiltration. When water is initially applied to a dry soil, the infiltration rate is usually very high. However, it will decrease as the soil becomes wetter. When the application rate is higher than the infiltration rate, surface depressions begin to fill. If the application rate continues to be higher than the infiltration rate once all surface depressions have filled, surface runoff will commence.

SWAT+ provides two methods for estimating HRU surface runoff volume: the SCS curve number procedure (Soil Conservation Service [SCS], 1972) and the Green & Ampt infiltration method (Green and Ampt, 1911). Simplified HRUs use a separate lumped curve-number water balance (see [Spatial Objects](../../../introduction/basin/spatial-objects.md)).

On an unponded HRU, the daily land-phase sequence accounts for canopy interception (under the Green & Ampt option), snow accumulation and melt, and landscape run-on ([2:1.6](2-1.6-landscape-run-on.md)) to determine daily effective precipitation. Surface runoff calculations then update the daily curve number, compute surface runoff volume, optionally subtract crack-flow losses, add irrigation runoff, and estimate the peak runoff rate. Surface runoff storage lags runoff release from the HRU, and sub-daily simulations disaggregate landscape outflows into sub-daily hydrographs ([2:1.5](2-1.5-unit-hydrograph.md)). See **Source Code Implementation** below for subroutine call order, code switches, input mappings, and numerical thresholds.

## Source Code Implementation

The surface runoff method is selected by [gampt](../../../introduction-1/basin-1/codes.bsn/gampt.md) in `codes.bsn`: `gampt = 0` (default) uses the SCS curve number procedure, while `gampt = 1` uses the Green & Ampt infiltration method. For simplified HRUs (`hru_lte`), a separate lumped curve-number balance runs in [`hru_lte_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_lte_control.f90#L1-L60) (see [Spatial Objects](../../../introduction/basin/spatial-objects.md) and [`hru-lte.hru`](../../../introduction-1/hydrologic-response-units/hru-lte.hru/README.md)).

In [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L262-L283), SWAT+ first handles canopy interception (`sq_canopyint.f90`, when `gampt = 1`), snow accumulation and melt (`sq_snom.f90`), and surface run-on (routing `hin_sur` into `wet(j)` when `ires > 0`, or calling `rls_routesurf.f90` when `ires == 0` to accumulate daily effective precipitation `precip_eff`). At [`hru_control.f90#L313-L324`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L313-L324), ponded HRUs (`ires > 0`) zero `surfq(j)`, `irrig(j)%runoff`, and `sedyld(j)` before adding `ht2%sed`, whereas unponded HRUs (`ires == 0`) call [`surface.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/surface.f90#L45-L67). Inside `surface.f90`, SWAT+ updates the daily curve number (`sq_dailycn.f90`), calls [`sq_volq.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_volq.f90#L22-L28) when `precip_eff > 0.1` mm, optionally subtracts crack-flow volume when [crack](../../../introduction-1/basin-1/codes.bsn/crack.md) is enabled (`bsn_cc%crk == 1`, `sq_crackflow.f90`), adds irrigation runoff (`irrig(j)%runoff`), and estimates peak runoff rate (`ero_pkq.f90`). Later in the HRU step, [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L635) applies HRU surface runoff lag (`sq_surfst.f90`), and [`hru_hyds.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_hyds.f90#L194-L227) generates sub-daily hydrographs when `time%step > 1`.

The surface runoff sequence in [`surface.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/surface.f90#L45-L67) is:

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

      !! calculate amount of surface runoff reaching main channel during day
      !! (qday) and store the remainder
      !call sq_surfst
      qday =  surfq(j)

      if (qday > 1.e-6) then
        !! compute peak rate - qp_cms in m3/s  
        call ero_pkq 
      end if  
```

| Role | Source-code value | Origin |
| --- | --- | --- |
| Surface runoff method (`0` CN, `1` G&A) | `bsn_cc%gampt` | [gampt](../../../introduction-1/basin-1/codes.bsn/gampt.md) in `codes.bsn` |
| Crack flow option (`1` active) | `bsn_cc%crk` | [crack](../../../introduction-1/basin-1/codes.bsn/crack.md) in `codes.bsn` |
| Spatial unit dispatch | `ob(icmd)%typ` | [Spatial Objects](../../../introduction/basin/spatial-objects.md) and [`hru-lte.hru`](../../../introduction-1/hydrologic-response-units/hru-lte.hru/README.md) |

## Earlier SWAT method

Earlier SWAT documentation included a standalone Section `2:1.5` describing tributary-channel transmission losses (equations `2:1.5.1`–`2:1.5.9`, Lane 1982, 1983) at the HRU/subbasin level. This HRU-level tributary transmission loss procedure is **not implemented in this version of SWAT+**. In SWAT+, transmission losses are simulated only during main-channel routing (`ch_rtmusk.f90`) and are documented in Section 7 ([Transmission Losses](../../section-7-main-channel-processes/water-routing/transmission-losses.md)).

## Related literature

- **Inherited from SWAT 2009:** Soil Conservation Service (SCS, 1972), Green and Ampt (1911), Lane (1982, 1983), and the [SWAT 2009 Theoretical Documentation](https://swat.tamu.edu/media/99192/swat2009-theory.pdf) provide the foundational runoff and historical transmission-loss methods.
- **SWAT+ module paper:** Bieger et al. (2017) describe the object-based SWAT+ land-phase and landscape-routing structure.
- **Code-only safeguard:** The `precip_eff > 0.1` mm threshold in `surface.f90` skips `sq_volq` on negligible-precipitation days.
