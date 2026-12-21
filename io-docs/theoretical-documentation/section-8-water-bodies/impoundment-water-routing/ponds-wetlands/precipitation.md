# Precipitation

Precipitation adds water directly to ponded storage over the entire hydrologic response unit (HRU). The conversion uses the same footprint for a paddy and a non-paddy wetland, including on a day that starts dry. A millimeter of precipitation over a hectare contributes ten cubic meters.

$$
V_{\text{pcp}} = 10 R_{\text{day}} A_{\text{H}} \qquad \text{8:1.2.10}
$$

where:

- $V_{\text{pcp}}$ is the precipitation volume added during the day ($\text{m}^3$).
- $R_{\text{day}}$ is daily precipitation depth ($\text{mm}$).
- $A_{\text{H}}$ is full HRU area ($\text{ha}$).
- $10$ converts millimeters over hectares to cubic meters.

The same addition raises the water depth averaged over the HRU by the precipitation depth expressed in meters.

$$
\Delta H_{\text{pcp}} = \frac{R_{\text{day}}}{1000} \qquad \text{8:1.2.11}
$$

where:

- $\Delta H_{\text{pcp}}$ is the immediate precipitation increment in mean ponded depth ($\text{m}$).
- $R_{\text{day}}$ is daily precipitation depth ($\text{mm}$).
- $1000$ is the number of millimeters per meter.

Subsequent additions and losses change the depth again. Direct precipitation adds water without adding solute mass in this calculation. Irrigation is a separate addition and can also bring nitrate into storage.

A 12 mm event on a 5 ha wetland HRU therefore adds 600 cubic metres and 0.012 m of mean depth before other fluxes, even when the calculated wetted area is smaller. See [Surface Area](surface-area.md) for that variable footprint and [Inflow](inflow.md) for the other additions.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 8:1.2.10 Precipitation volume | $V_{\text{pcp}} = 10 R_{\text{day}} A_{\text{H}}$ | **Exact match** (`wet_wat_d(j)%precip = w%precip * wsa1` over full HRU area `wsa1`) |
| 8:1.2.11 Mean depth increment | $\Delta H_{\text{pcp}} = R_{\text{day}} / 1000$ | **Exact match** (`wet_ob(j)%depth = wet_ob(j)%depth + w%precip / 1000.`) |

[`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L116-L133) copies the assigned weather station's data; when `bsn_cc%lapse == 1`, it adds the HRU elevation-lapse adjustment and floors `w%precip` at zero. [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L334-L342) then invokes the wetland balance when an impoundment is active.

In [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L57-L59), `wsa1 = hru(j)%area_ha * 10.` sets the full-HRU conversion factor before any wetted-area update. [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L74-L77) adds precipitation volume and depth increment directly:

```fortran
      !! add precipitation - mm*ha*10.=m3 (used same area for infiltration and soil evap)
      wet_wat_d(j)%precip = w%precip * wsa1 !m3
      wet_ob(j)%depth = wet_ob(j)%depth + w%precip / 1000.  !m  Jaehak 2022
      wet(j)%flo =  wet(j)%flo + wet_wat_d(j)%precip !m3
```

The routine subsequently adds applied irrigation, updates variable wetted area (for non-paddies), calculates seepage, and recomputes `wet_ob(j)%depth` before release ([`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L79-L105), [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L133-L139), [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L168-L192)). Neither the parsed HRU drainage fraction (`wet_hyd%frac`, [hru_frac](../../../../introduction-1/wetlands/hydrology.wet/hru_frac.md)) nor the hydrology type (`wet_dat_c(ires)%hyd`, [hyd](../../../../introduction-1/wetlands/wetland.wet/hyd.md)) changes direct precipitation.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Precipitation volume $V_{\text{pcp}}$ | `wet_wat_d(j)%precip` | Added to `wet(j)%flo` in `wetland_control` ($\text{m}^3$) |
| Depth increment $\Delta H_{\text{pcp}}$ | `w%precip / 1000.` | Added to `wet_ob(j)%depth` in `wetland_control` (m) |
| Daily precipitation $R_{\text{day}}$ | `w%precip` | Assigned weather station input, optionally lapsed via [lapse](../../../../introduction-1/basin-1/codes.bsn/lapse.md) (mm) |
| HRU area $A_{\text{H}}$ | `hru(j)%area_ha` | [hru-data.hru](../../../../introduction-1/hydrologic-response-units/hru-data.hru/README.md) via `wsa1 = hru(j)%area_ha * 10.` (ha) |

### Changes from SWAT 2009

Equation 8:1.2.7 multiplies precipitation depth by the water surface area and the same unit conversion. SWAT+ uses the full HRU footprint, so the historical equation gives the same volume whenever the wetted area equals the full HRU area, as in the flat paddy representation.

$$
V_{\text{pcp}} = 10 R_{\text{day}} SA
$$

where:

- $V_{\text{pcp}}$ is daily precipitation volume ($\text{m}^3$).
- $R_{\text{day}}$ is daily precipitation depth ($\text{mm}$).
- $SA$ is the water surface area ($\text{ha}$).
- $10$ converts millimeters over hectares to cubic meters.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*, Texas Water Resources Institute, Technical Report No. 406, §8:1.2.2, Eq. 8:1.2.7. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Sakaguchi, A., S. Eguchi, T. Kato, M. Kasuya, K. Ono, A. Miyata, and N. Tase. (2014b). Development and evaluation of a paddy module for improving hydrological simulation in SWAT. *Agricultural Water Management*, 137, 116–122. [DOI](https://doi.org/10.1016/j.agwat.2014.01.009)
