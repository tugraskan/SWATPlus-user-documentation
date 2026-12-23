# Section 2: Hydrology

<figure><img src="../../.gitbook/assets/image (7).png" alt=""><figcaption></figcaption></figure>

In SWAT+, watershed hydrology is simulated across interconnected spatial objects rather than lumped subbasin-reach hierarchies, including full Hydrologic Response Units (HRUs), simplified HRU-LTEs, Routing Units, 1-D aquifers, and gridded 2-D groundwater cells. See [Spatial Objects](../../introduction/basin/spatial-objects.md) for object definitions and connectivity rules.

The classical SWAT soil-profile water balance tracks soil water storage over time $t$ (Arnold et al., 1998):

$$SW_t = SW_0 + \sum_{i=1}^{t} \left(R_{\text{day}} - Q_{\text{surf}} - E_a - w_{\text{seep}} - Q_{\text{gw}}\right)$$

where:
- $SW_t$ is the final soil water content (mm H2O)
- $SW_0$ is the initial soil water content on day $i$ (mm H2O)
- $t$ is the time (days)
- $R_{\text{day}}$ is the precipitation on day $i$ (mm H2O)
- $Q_{\text{surf}}$ is the surface runoff on day $i$ (mm H2O)
- $E_a$ is the evapotranspiration on day $i$ (mm H2O)
- $w_{\text{seep}}$ is the percolation and bypass flow exiting the bottom of the soil profile on day $i$ (mm H2O)
- $Q_{\text{gw}}$ is the return flow on day $i$ (mm H2O)

HRU water yield aggregates lagged surface runoff, lateral soil flow, and tile drainage before routing downstream, while soil-profile percolation recharges 1-D aquifers, gridded groundwater cells, or downstream spatial objects. Ponded HRUs simulate wetland water balances, and incoming landscape surface run-on, lateral soil run-on, overbank flooding, groundwater-to-soil transfer, saturation excess, and irrigation also enter the daily HRU water balance:

$$Q_{\text{dr}} = \max\!\left(0,\; Q_{\text{day}} + Q_{\text{lat}} + Q_{\text{tile}}\right) \qquad \text{2:S1.1}$$

where:

* $Q_{\text{dr}}$ is the daily HRU water yield (mm H2O),
* $Q_{\text{day}}$ is the lagged daily surface runoff leaving the HRU (mm H2O),
* $Q_{\text{lat}}$ is the lagged lateral subsurface flow (mm H2O), and
* $Q_{\text{tile}}$ is the tile drainage outflow (mm H2O).

See **Source Code Implementation** below for spatial-object dispatch routines, code identifiers, input mappings, and current implementation notes.

The four chapters in this section describe each hydrologic subsystem:
- [Chapter 2:1 Surface Runoff](chapter-2-1-surface-runoff/README.md) — SCS curve number, Green & Ampt infiltration, peak runoff rate, surface lag, sub-daily unit hydrographs, and landscape run-on
- [Chapter 2:2 Evapotranspiration](chapter-2-2-evapotranspiration/README.md) — canopy interception, potential ET methods, and actual ET partitioning
- [Chapter 2:3 Soil Water](chapter-2-3-soil-water/README.md) — soil profile structure, percolation, bypass flow, perched water tables, lateral flow, and tile drainage
- [Chapter 2:4 Groundwater](chapter-2-4-groundwater/README.md) — 1-D shallow/deep aquifer objects and gridded 2-D groundwater flow

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Soil-profile water balance | Soil water balance | Conceptual summary; SWAT+ tracks daily soil water, surface runoff, evapotranspiration, percolation, and aquifer return flow across separate object routines and stores daily HRU water balance components in `hwb_d(j)`. |
| HRU water yield | 2:S1.1 | Direct in [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L656-L659) (`qdr(j)`), after HRU surface runoff lag and saturated-buffer partitioning. |

Each day, [`command.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L276-L303) dispatches land-phase and groundwater calculations by spatial object type (`ob(icmd)%typ` from [object.cnt](../../introduction-1/simulation-settings/object.cnt/README.md) and [Spatial Objects](../../introduction/basin/spatial-objects.md)): full Hydrologic Response Units (`hru`, [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L262-L365)), simplified HRU-LTEs (`hru_lte`, [`hru_lte_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_lte_control.f90#L94-L184)), Routing Units (`ru`, [`ru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ru_control.f90#L230-L317)), 1-D aquifers (`aqu`, [`aqu_1d_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/aqu_1d_control.f90#L64-L136)), or gridded 2-D groundwater cells (`gwflow`, [`gwflow_simulate.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_simulate.f90#L90-L97)). HRU water yield (`wateryld` / `qdr`) is packed into outgoing hydrographs in [`hru_hyds.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_hyds.f90#L66-L170), while percolation (`perc`) is packed into outgoing hydrograph slot `2` in [`hru_hyds.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_hyds.f90#L105) for routing to [`aqu_1d_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/aqu_1d_control.f90#L77) or other spatial objects, or saved in `gwflow_perc(j)` ([`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L740-L742)) for [`gwflow_rech.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_rech.f90#L44-L63), and ponded HRUs (`ires > 0`) simulate [wetland water balances](../../introduction-1/wetlands/wetland.wet/README.md). Incoming landscape surface run-on (`surq_runon`), lateral soil run-on (`latq_runon`), overbank flooding (`overbank`), groundwater-to-soil transfer (`gwsoil`), saturation excess (`satex`), and irrigation (`irr`) are stored in the daily HRU water balance record `hwb_d(j)` in [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L733-L775).

Note that [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L627-L635) adds `wet_outflow` to `qday` and `qdr(j)` just before [`sq_surfst.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_surfst.f90#L45-L69) overwrites `qday` and line 657 overwrites `qdr(j)` (from source reading, a suspected model issue rather than intended wetland outflow routing).

The HRU water-yield calculation in [`hru_control.f90#L656-L659`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L656-L659) is:

```fortran
        !! compute water yield for HRU
        qdr(j) = qday + latq(j) + qtile

        if (qdr(j) < 0.) qdr(j) = 0.
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $SW_t$, $SW_0$ | `soil(j)%sw`, `sw_volume_begin` | Updated in [`swr_percmain.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmain.f90#L139-L142); start-of-day sum in [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L101-L105) (mm) |
| $t$ | `time%yrs`, `time%day` | Simulation year and day counter |
| $R_{\text{day}}$ | `w%precip` | Assigned (and lapse-adjusted) in [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L124-L133) (mm) |
| $Q_{\text{surf}}$ | `surfq(j)` | Computed in [`surface.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/surface.f90#L45-L57) (mm) |
| $E_a$ | `etday` | Summed as `ep_day + es_day + canev` in [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L502-L503) (mm) |
| $w_{\text{seep}}$ | `sepbtm(j)` | Accumulated at bottom layer in [`swr_percmain.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmain.f90#L121-L122) (mm) |
| $Q_{\text{gw}}$ | `aqu_d(iaq)%flo` / `gwflow` | Computed per aquifer object in [`aqu_1d_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/aqu_1d_control.f90#L109-L117) or gridded cells in [`gwflow_simulate.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_simulate.f90#L90-L97) (mm) |
| $Q_{\text{day}}$ | `qday` | Calculated in [`surface.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/surface.f90#L60-L64) and lagged in [`sq_surfst.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_surfst.f90#L45-L69) (mm) |
| $Q_{\text{lat}}$ | `latq(j)` | Calculated in [`swr_percmicro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L60-L74) and lagged in [`swr_substor.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_substor.f90#L52-L74) (mm) |
| $Q_{\text{tile}}$ | `qtile` | Calculated in [`swr_percmain.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmain.f90#L180-L218) and lagged in [`swr_substor.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_substor.f90#L54-L72) (mm) |
| $Q_{\text{dr}}$ | `qdr(j)` | Computed in [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L656-L659) and packed as component hydrographs in [`hru_hyds.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_hyds.f90#L66-L170) (mm) |

### Changes from SWAT 2009

SWAT+ replaces SWAT 2009's subbasin-HRU hierarchy with interconnected spatial objects (`hru`, `hru_lte`, `ru`, `aqu`, `gwflow`) and splits soil-profile percolation into hydrograph slot `2` or gridded groundwater recharge alongside separate wetland, run-on, overbank, saturation-excess, and irrigation water-balance terms.

### Related literature

* Arnold, J. G., R. Srinivasan, R. S. Muttiah, and J. R. Williams. (1998). Large area hydrologic modeling and assessment: Part I. Model development. *Journal of the American Water Resources Association*, 34(1), 73–89. [DOI](https://doi.org/10.1111/j.1752-1688.1998.tb05961.x)
* Bieger, K., J. G. Arnold, H. Rathjens, M. J. White, D. D. Bosch, P. M. Allen, M. Volk, and R. Srinivasan. (2017). Introduction to SWAT+, a completely restructured version of the Soil and Water Assessment Tool. *Journal of the American Water Resources Association*, 53(1), 115–130. [DOI](https://doi.org/10.1111/1752-1688.12482)
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §2. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
