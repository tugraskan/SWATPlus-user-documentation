# 2:1.3.1 Time of Concentration

The time of concentration is the amount of time from the beginning of a rainfall event until the entire contributing area is draining to the outlet—that is, the travel time for a drop of water from the hydraulically most distant point in the land unit to its outlet. Time of concentration is calculated by summing the overland flow time (travel from the upland divide to a tributary channel) and the channel flow time (travel along tributary channels to the unit outlet) (Williams, 1995; Soil Conservation Service [SCS], 1972):

$$t_{\text{conc}} = t_{\text{ov}} + t_{\text{ch}} \qquad \text{2:1.3.1}$$

where:

* $t_{\text{conc}}$ is the time of concentration (hr),
* $t_{\text{ov}}$ is the overland flow time of concentration (hr), and
* $t_{\text{ch}}$ is the channel flow time of concentration (hr).

The two components are documented separately:

* [2:1.3.1.1 Overland Flow Time of Concentration](2-1.3.1.1-overland-flow-time-of-concentration.md)
* [2:1.3.1.2 Channel Flow Time of Concentration](2-1.3.1.2-channel-flow-time-of-concentration.md)

See **Source Code Implementation** below for subroutine calls, code outputs, and implementation notes.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Total time of concentration | 2:1.3.1 | Direct in [`time_conc_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/time_conc_init.f90#L51-L68), computed once during setup (`proc_cha`) for HRUs (`tconc(ihru)`) and Routing Units (`ru_tc(iru)`). |

In SWAT+, [`proc_cha.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/proc_cha.f90#L47) calls [`time_conc_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/time_conc_init.f90#L44-L68) once during initialization to compute time of concentration for **both** [HRUs](../../../../../introduction/basin/spatial-objects.md#hydrologic-response-unit-hru-and-hru-lte) (`tconc(ihru)`) and [Routing Units](../../../../../introduction/basin/spatial-objects.md#routing-unit-ru) (`ru_tc(iru)`):

* `tconc(ihru)` is used in HRU peak runoff rate ([`ero_pkq.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ero_pkq.f90#L45-L52)), wetland flushing peak rate ([`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L230)), surface runoff lag factor `brt(ihru)` ([`time_conc_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/time_conc_init.f90#L70-L75)), Routing Unit delivery ratios ([`dr_ru.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/dr_ru.f90#L23)), daily urban runoff duration ([`hru_urban.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L136)), sub-daily unit hydrograph generation ([`unit_hyd_ru_hru.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/unit_hyd_ru_hru.f90#L23)), and Green & Ampt sub-daily hydrograph translation ([`hru_hyds.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_hyds.f90#L201-L202)). Soft sediment calibration can also rescale `tconc(iihru)` directly ([`calsoft_sed.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/calsoft_sed.f90#L76-L78)).
* `ru_tc(iru)` is used at startup for Routing Unit delivery ratios ([`dr_ru.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/dr_ru.f90#L23)) and unit hydrograph generation (`ob(iob)%uh` in [`unit_hyd_ru_hru.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/unit_hyd_ru_hru.f90#L27)). However, when `time%step > 1` and `bsn_cc%gampt == 1`, [`ru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ru_control.f90#L253) hardcodes `ru_tc(iru) = 2.` inside the element loop during sub-daily hydrograph translation (from source reading, a suspected model issue that overrides the initialized Routing Unit travel time).
* **Calibration startup-order disconnect (`ovn`, `slope`, `slope_len`):** Startup runs `proc_cha` ([`main.f90.in#L72`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/main.f90.in#L72)) before `proc_cal` ([`main.f90.in#L121`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/main.f90.in#L121)), and [`cal_parm_select.f90#L96-L110`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cal_parm_select.f90#L96-L110) updates `hru(ielem)%luse%ovn`, `%topo%slope`, and `%topo%slope_len` without re-calling `time_conc_init`. Consequently, calibrating `ovn`, `slope`, or `slope_len` does not update `t_ov`, `tconc`, `ru_tc`, or `brt`.

For Routing Units, [`time_conc_init.f90#L51`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/time_conc_init.f90#L51) sums the overland and channel times into `ru_tc(iru)`:

```fortran
          ru_tc(iru) = tov + t_ch
```

For HRUs, [`time_conc_init.f90#L68`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/time_conc_init.f90#L68) sums the overland and channel times into `tconc(ihru)`:

```fortran
        tconc(ihru) = t_ov(ihru) + t_ch
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $t_{\text{conc}}$ | `tconc(ihru)` (HRU), `ru_tc(iru)` (Routing Unit) | Summed in [`time_conc_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/time_conc_init.f90#L51-L68) |
| $t_{\text{ov}}$ | `t_ov(ihru)` (HRU), `tov` (Routing Unit) | Computed in [`time_conc_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/time_conc_init.f90#L45-L60) ([2:1.3.1.1](2-1.3.1.1-overland-flow-time-of-concentration.md)) |
| $t_{\text{ch}}$ | `t_ch` | Computed in [`time_conc_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/time_conc_init.f90#L47-L67) ([2:1.3.1.2](2-1.3.1.2-channel-flow-time-of-concentration.md)) |

### Changes from SWAT 2009

* Computes time of concentration separately for HRUs and Routing Units rather than at the legacy subbasin scale.
* Estimates HRU tributary channel length directly from HRU area rather than scaling a subbasin channel length by HRU area fraction.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §2:1.3.1, Eq. 2:1.3.2, pp. 110–111. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=133)
* Soil Conservation Service (SCS). (1972). *National Engineering Handbook*, Section 4: Hydrology, Chapters 4–10. U.S. Department of Agriculture.
* Williams, J. R. (1995). Chapter 25: The EPIC model. In V. P. Singh (Ed.), *Computer Models of Watershed Hydrology*, pp. 909–1000. Water Resources Publications, Highlands Ranch, CO.
