# 2:1.3.1 Time of Concentration

The time of concentration is the amount of time from the beginning of a rainfall event until the entire contributing area is draining to the outlet—that is, the travel time for a drop of water from the hydraulically most distant point in the land unit to its outlet. Time of concentration is calculated by summing the overland flow time (travel from the upland divide to a tributary channel) and the channel flow time (travel along tributary channels to the unit outlet) (Williams, 1995; Soil Conservation Service [SCS], 1972):

$$t_{\text{conc}} = t_{\text{ov}} + t_{\text{ch}} \qquad \text{2:1.3.2}$$

where $t_{\text{conc}}$ is the time of concentration (hr), $t_{\text{ov}}$ is the overland flow time of concentration (hr), and $t_{\text{ch}}$ is the channel flow time of concentration (hr).

## Source Code Implementation

**Equation 2:1.3.2 — Direct.** In SWAT+, [`proc_cha.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/proc_cha.f90#L47) calls [`time_conc_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/time_conc_init.f90#L44-L68) once during initialization to compute time of concentration for **both** [HRUs](../../../../../introduction/basin/spatial-objects.md#hydrologic-response-unit-hru-and-hru-lte) (`tconc(ihru)`) and [Routing Units](../../../../../introduction/basin/spatial-objects.md#routing-unit-ru) (`ru_tc(iru)`):
- `tconc(ihru)` is used in HRU peak runoff rate ([`ero_pkq.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ero_pkq.f90#L45-L52)), surface runoff lag factor `brt(ihru)` ([`time_conc_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/time_conc_init.f90#L70-L75)), sub-daily unit hydrograph generation ([`unit_hyd_ru_hru.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/unit_hyd_ru_hru.f90#L23)), and Green & Ampt sub-daily hydrograph translation ([`hru_hyds.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_hyds.f90#L201-L202)).
- `ru_tc(iru)` is used at startup to build each Routing Unit's unit hydrograph (`ob(iob)%uh`) in [`unit_hyd_ru_hru.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/unit_hyd_ru_hru.f90#L27). However, when `time%step > 1` and `gampt = 1`, [`ru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ru_control.f90#L253) hardcodes `ru_tc(iru) = 2.` inside the element loop during sub-daily hydrograph translation (a suspected source bug in `43ce5456`, logged in `MODEL_ISSUES.md`, rather than intended routing-unit travel time behavior).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| HRU time of concentration ($t_{\text{conc}}$) | `tconc(ihru)` | Computed in `time_conc_init.f90` ([2:1.3.1.1](2-1.3.1.1-overland-flow-time-of-concentration.md), [2:1.3.1.2](2-1.3.1.2-channel-flow-time-of-concentration.md)) |
| Routing Unit time of concentration ($t_{\text{conc}}$) | `ru_tc(iru)` | Computed in `time_conc_init.f90`; linked to [Spatial Objects](../../../../../introduction/basin/spatial-objects.md#routing-unit-ru) |

## Related literature

- **Inherited from SWAT 2009:** Williams (1995), Soil Conservation Service (SCS, 1972), and the [SWAT 2009 Theoretical Documentation](https://swat.tamu.edu/media/99192/swat2009-theory.pdf) define equation `2:1.3.2`.
