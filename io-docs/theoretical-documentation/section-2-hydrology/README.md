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

where $Q_{\text{dr}}$ is the daily HRU water yield (mm H2O), $Q_{\text{day}}$ is the lagged daily surface runoff leaving the HRU (mm H2O), $Q_{\text{lat}}$ is the lagged lateral subsurface flow (mm H2O), and $Q_{\text{tile}}$ is the tile drainage outflow (mm H2O). See **Source Code Implementation** below for spatial-object dispatch routines, code identifiers, input mappings, and current implementation notes.

The four chapters in this section describe each hydrologic subsystem:
- [Chapter 2:1 Surface Runoff](chapter-2-1-surface-runoff/README.md) — SCS curve number, Green & Ampt infiltration, peak runoff rate, surface lag, sub-daily unit hydrographs, and landscape run-on
- [Chapter 2:2 Evapotranspiration](chapter-2-2-evapotranspiration/README.md) — canopy interception, potential ET methods, and actual ET partitioning
- [Chapter 2:3 Soil Water](chapter-2-3-soil-water/README.md) — soil profile structure, percolation, bypass flow, perched water tables, lateral flow, and tile drainage
- [Chapter 2:4 Groundwater](chapter-2-4-groundwater/README.md) — 1-D shallow/deep aquifer objects and gridded 2-D groundwater flow

## Source Code Implementation

Each day, [`command.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L276-L295) dispatches land-phase and groundwater calculations by object type: full Hydrologic Response Units (`hru`, [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L262-L365)), simplified HRU-LTEs (`hru_lte`, [`hru_lte_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_lte_control.f90#L1-L60)), Routing Units (`ru`, [`ru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ru_control.f90#L230-L317)), 1-D aquifers (`aqu`, `aqu_1d_control`), or gridded 2-D groundwater cells (`gwflow`, `gwflow_perc`). HRU water yield (`wateryld` / `qdr`) is packed into outgoing hydrographs in `hru_hyds.f90`, while percolation (`perc`) is routed downstream to `aqu_1d_control`, `gwflow_perc`, or other spatial objects, and ponded HRUs (`ires > 0`) simulate [wetland water balances](../../introduction-1/wetlands/wetland.wet/README.md). Incoming landscape surface run-on (`surq_runon`), lateral soil run-on (`latq_runon`), overbank flooding (`overbank`), groundwater-to-soil transfer (`gwsoil`), saturation excess (`satex`), and irrigation (`irr`) are stored in the daily HRU water balance record `hwb_d(j)` in [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L733-L775).

**Equation 2:S1.1 — Direct.** [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L656-L659) computes HRU water yield `qdr(j)`. Note that [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L627-L635) adds `wet_outflow` to `qday` and `qdr(j)` just before `sq_surfst` overwrites `qday` and line 657 overwrites `qdr(j)` (a suspected source bug in `43ce5456`, logged in `MODEL_ISSUES.md`, rather than intended wetland outflow routing).

The HRU water-yield calculation in [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L656-L659) is:

```fortran
        !! compute water yield for HRU
        qdr(j) = qday + latq(j) + qtile

        if (qdr(j) < 0.) qdr(j) = 0.
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Spatial object dispatch | `ob(icmd)%typ` | [object.cnt](../../introduction-1/simulation-settings/object.cnt/README.md) and [Spatial Objects](../../introduction/basin/spatial-objects.md) |
| Lagged surface runoff ($Q_{\text{day}}$) | `qday` | Calculated in `surface.f90` and lagged in `sq_surfst.f90` |
| Lateral subsurface flow ($Q_{\text{lat}}$) | `latq(j)` | Calculated in `swr_percmicro.f90` / `swr_substor.f90` |
| Tile drainage ($Q_{\text{tile}}$) | `qtile` | Calculated in `swr_percmain.f90` |
| HRU water yield ($Q_{\text{dr}}$) | `qdr(j)` | Computed in `hru_control.f90` and routed in `hru_hyds.f90` |
| HRU water balance record | `hwb_d(j)` | Populated in [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L733-L775) |

## Related literature

- **Inherited from SWAT 2009:** Arnold et al. (1998) and the [SWAT 2009 Theoretical Documentation](https://swat.tamu.edu/media/99192/swat2009-theory.pdf) describe the foundational soil-profile water balance equation.
- **SWAT+ module paper:** Bieger et al. (2017) describe the restructured SWAT+ spatial objects, routing units, and landscape connectivity represented in `command.f90` and `hru_control.f90`.
- **Code-only safeguard:** The non-negativity floor `if (qdr(j) < 0.) qdr(j) = 0.` in `hru_control.f90` prevents negative HRU water yields.
