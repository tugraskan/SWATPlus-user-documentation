# 2:1.3.1 Time of Concentration

The time of concentration is the amount of time from the beginning of a rainfall event until the entire contributing area is draining to the outlet—that is, the travel time for a drop of water from the hydraulically most distant point in the land unit to its outlet. Time of concentration is calculated by summing the overland flow time (travel from the upland divide to a tributary channel) and the channel flow time (travel along tributary channels to the unit outlet) (Williams, 1995; Soil Conservation Service [SCS], 1972):

$$t_{\text{conc}} = t_{\text{ov}} + t_{\text{ch}} \qquad \text{2:1.3.1}$$

where:

* $t_{\text{conc}}$ is the time of concentration (hr),
* $t_{\text{ov}}$ is the overland flow time of concentration (hr), and
* $t_{\text{ch}}$ is the channel flow time of concentration (hr).

The two parts are described on separate pages:

* [2:1.3.1.1 Overland Flow Time of Concentration](2-1.3.1.1-overland-flow-time-of-concentration.md)
* [2:1.3.1.2 Channel Flow Time of Concentration](2-1.3.1.2-channel-flow-time-of-concentration.md)

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Total time of concentration | 2:1.3.1 (SWAT 2009: 2:1.3.2) | Direct, calculated once during setup. |

SWAT+ calculates a time of concentration for each standard hydrologic response unit (HRU) and for each routing unit.

The HRU value is used to calculate the [peak runoff rate](../2-1.3.4-peak-rate-options.md), the [surface runoff lag](../../2-1.4-surface-runoff-lag.md), [sub-daily hydrographs](../../2-1.5-unit-hydrograph.md), and [pollutant wash-off](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L132-L137) in urban areas. If a routing unit element uses a calculated delivery ratio, the HRU and routing unit values together set the [share of sediment and nutrients](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/dr_ru.f90#L20-L35) that reaches the routing unit outlet. [Soft calibration of sediment](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/calsoft_sed.f90#L76-L78) can change the HRU value.

For HRUs:

[`time_conc_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/time_conc_init.f90#L68)

```fortran
        tconc(ihru) = t_ov(ihru) + t_ch
```

For routing units:

[`time_conc_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/time_conc_init.f90#L51)

```fortran
          ru_tc(iru) = tov + t_ch
```

For simplified HRUs, the time of concentration is entered directly, in minutes, as [t\_conc](../../../../../introduction-1/hydrologic-response-units/hru-lte.hru/t_conc.md) in hru-lte.hru.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $t_{\text{conc}}$ | `tconc(ihru)` (HRU), `ru_tc(iru)` (routing unit) | Calculated |
| $t_{\text{ov}}$ | `t_ov(ihru)` (HRU), `tov` (routing unit) | Calculated ([2:1.3.1.1](2-1.3.1.1-overland-flow-time-of-concentration.md)) |
| $t_{\text{ch}}$ | `t_ch` | Calculated ([2:1.3.1.2](2-1.3.1.2-channel-flow-time-of-concentration.md)) |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (4)</summary>

* **Calibration does not update the time of concentration:** [`cal_parm_select.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cal_parm_select.f90#L96-L110) can change Manning's roughness, slope, and slope length, but [setup calculates the time of concentration](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/main.f90.in#L72) before [calibration changes are applied](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/main.f90.in#L121). Peak runoff, runoff lag, and hydrographs keep the original value (from source reading).
* **Land-use change does not update it either:** a land-use change in [`actions.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L1009-L1023) gives the HRU a new roughness, but the time of concentration keeps the value for the first land use (from source reading).
* **Fixed value for routing units:** with the Green & Ampt method, [`ru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ru_control.f90#L251-L255) delays sub-daily runoff by 2 hours in every routing unit instead of the calculated time (from source reading).
* **Shared records for simplified HRUs:** [`hru_lte_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_lte_read.f90#L272) converts the entered time from minutes to seconds once for each simplified HRU. If several use the same record in hru-lte.hru, the shared value is multiplied by 60 each time (from source reading).

</details>

### Changes from SWAT 2009

* The time of concentration is also calculated for routing units, which SWAT 2009 did not have.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §2:1.3.1, Eq. 2:1.3.2, pp. 110–111. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=133)
* Soil Conservation Service (SCS). (1972). *National Engineering Handbook*, Section 4: Hydrology, Chapters 4–10. U.S. Department of Agriculture.
* Williams, J. R. (1995). Chapter 25: The EPIC model. In V. P. Singh (Ed.), *Computer Models of Watershed Hydrology*, pp. 909–1000. Water Resources Publications, Highlands Ranch, CO.
