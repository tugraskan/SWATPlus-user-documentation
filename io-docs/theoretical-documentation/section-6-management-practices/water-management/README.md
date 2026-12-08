# Water Management

SWAT+ represents water management at the objects where water is withdrawn, stored, applied, or returned. [Irrigation](irrigation/README.md) adds water to a hydrologic response unit (HRU) on a schedule or in response to a decision rule. [Water allocation](water-allocation-balance.md) connects points of diversion to places of use and return-flow receivers, linking water transfers and consumptive use to the watershed water balance.

A field-scale depth can be expressed as a volume for withdrawal, delivery, or storage accounting.

$$
V = c_{\mathrm{ha}} A d
$$

where $V$ is water volume ($\mathrm{m^3}$), $A$ is the receiving HRU area ($\mathrm{ha}$), $d$ is the equivalent uniform water depth ($\mathrm{mm}$), and $c_{\mathrm{ha}}$ is the unit conversion ($10\,\mathrm{m^3\,ha^{-1}\,mm^{-1}}$).

Paddies and other managed depressions can hold water above the soil. Irrigation and rainfall add to surface storage, and seepage from that store supplies the soil profile. Point-source inflows enter as prescribed water and constituent loads at a connected watershed object. [Tile drainage](../../section-2-hydrology/chapter-2-3-soil-water/2-3.6-tile-drainage.md) removes water below the land surface and is covered under Soil Water.

### Source Code Implementation

- [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L358-L363) computes scheduled applied and runoff depths. [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L126-L151) can calculate a decision-table demand, or apply water directly when the action specifies an unlimited source. [wet_irrp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_irrp.f90#L24-L28) computes the scheduled paddy refill demand. [wetland_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L74-L81) adds irrigation and precipitation to surface storage, and [wetland_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L99-L106) calculates seepage through the configured groundwater or wetland pathway.
- [wallo_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_control.f90#L19-L28) calls the withdrawal routine for connected places of use under the daily withdrawal limit. [wallo_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_control.f90#L59-L68) delivers water and processes returns once the connected diversions are marked finished.
- [recall_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/recall_module.f90#L22-L25) defines the recall time-series database. [hyd_connect.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hyd_connect.f90#L160-L162) reads routing connections for recall objects, and [command.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L326-L341) selects daily or monthly hydrographs for their configured period. [command.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L355-L356) calls the configured salt or constituent loaders.

The wetland additions use the HRU area conversion in [wetland_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L57-L59). The storage and nitrate updates are shown in [wetland_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L80-L81).

```fortran
      wet(j)%flo =  wet(j)%flo + irrig(j)%applied * wsa1 !m3
      wet(j)%no3 = wet(j)%no3 + irrig(j)%no3 * irrig(j)%applied * wsa1 * 0.001 !kg
```

| Input | How SWAT+ uses it |
| --- | --- |
| [Management schedule](../../../introduction-1/landuse-and-management/management.sch/README.md) | Schedules irrigation and paddy operations for an HRU. |
| [Land management decision tables](../../../introduction-1/decision-tables/lum.dtl/README.md) | Set conditions and actions for irrigation demand and application. |
| [Point of diversion](../../../introduction-1/water-allocation/point_of_diver.wro/README.md) and [place of use](../../../introduction-1/water-allocation/place_of_use.wro/README.md) | Connect withdrawal objects to uses and return-flow destinations. |
| [Wetland hydraulic conductivity](../../../introduction-1/wetlands/hydrology.wet/k.md) | Initializes the HRU wetland conductivity used for seepage in the standard wetland pathway. [wet_initial.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_initial.f90#L131-L131) |
| [Recall record type](../../../introduction-1/point-sources-and-inlets/recall.rec/type.md) and [series file](../../../introduction-1/point-sources-and-inlets/recall.rec/fname.md) | Select the resolution and file for point-source time series. |

| Equation or behavior | Status | SWAT+ implementation |
| --- | --- | --- |
| Depth-to-volume conversion | Direct | HRU depth times area times 10 in [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L143-L145) and [wetland_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L74-L81). |
| Scheduled and rule-driven irrigation | Direct | [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L358-L363) and [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L126-L151) use separate schedule and decision-table paths. |
| Diversion, delivery, and return | Modified | [wallo_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_control.f90#L19-L28) and [wallo_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_control.f90#L59-L68) route water through linked diversion and use objects. |
| Ponded storage and seepage | Direct | [wetland_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L74-L81) and [wetland_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L99-L106) handle the storage input and seepage. See [Irrigation](irrigation/README.md) for the continuous paddy refill issue. |
| Prescribed point-source inputs | Direct | [hyd_connect.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hyd_connect.f90#L160-L162) and [command.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L326-L341) connect the sources and supply daily or monthly records. |
| Legacy consumptive water-use records | Not implemented | Water allocation provides the object-based replacement. |
| Tile drainage | Modified | Its SWAT+ equations and options are covered in [Tile drainage](../../section-2-hydrology/chapter-2-3-soil-water/2-3.6-tile-drainage.md). |

### Changes from SWAT 2009

SWAT 2009 §6:2 described consumptive withdrawals using subbasin `.wus` files and consumptive-use entries in reservoir `.res` files. SWAT+ retired those controls in favor of [water allocation](water-allocation-balance.md). The tile drainage discussion moved from the water-management chapter to [Soil Water](../../section-2-hydrology/chapter-2-3-soil-water/2-3.6-tile-drainage.md).

### Related literature

- **Tier A (primary report checked)** · Neitsch et al. (2011), SWAT 2009 theory, §6:2, gives the historical management layout and input conventions. Listed in [References](../../references.md). [Technical Report 406, pp. 374–379](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=401)
- **Tier D (SWAT+ module paper)** · Sánchez-Gómez et al. (2025), Appendix B, describes an application of the SWAT+ water allocation module to irrigation and transfers. [Water Resources Management](https://doi.org/10.1007/s11269-024-04071-9)
