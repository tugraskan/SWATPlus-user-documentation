# Sediment in Lateral & Groundwater Flow

SWAT+ allows lateral flow and tile flow to contribute sediment to the main channel. Groundwater flow does not carry sediment. The amount of sediment contributed by lateral and tile flow is calculated:

$$sed_{\text{lat}} = \frac{\left(Q_{\text{lat}} + Q_{\text{tile}}\right)\text{area}_{\text{hru}}\,conc_{\text{sed}}}{1000} \qquad \text{4:1.5.1}$$

where:

* $sed_{\text{lat}}$ is the sediment loading in lateral and tile flow (metric tons),
* $Q_{\text{lat}}$ is lateral soil water flow for the day (mm H2O),
* $Q_{\text{tile}}$ is tile drainage flow for the day (mm H2O),
* $\text{area}_{\text{hru}}$ is the HRU area ($\text{km}^{2}$), and
* $conc_{\text{sed}}$ is the concentration of sediment in lateral and tile flow (mg/L).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Sediment in lateral and tile flow | 4:1.5.1 | Modified from SWAT 2009. Tile flow replaces groundwater flow; see known implementation issues below. |

The code uses the HRU area in hectares, so it divides by 100,000 instead of 1000:

[`swr_latsed.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_latsed.f90#L37-L42)

```fortran
      !! add sediment from lateral and tile flow - t=ppm*ha*mm*10/100,000;  m3=ha*mm*10; ppm=t/m3/1.e-6
      sedyld(j) = sedyld(j) + hru(j)%hyd%lat_sed * hru(j)%area_ha * (latq(j) + qtile) / 100000.

      !! update sediment yield for sediment in lateral and tile flow
      !! mm * 1 t/m3 * 10,000 m2/ha * mm/1,000 m * 1/1,000,000 ppm = 1/10,000
      sedyld(j)=sedyld(j) + (latq(j) + qtile) * hru(j)%hyd%lat_sed / 100000.
```

This sediment is added to the sediment load in surface runoff. It then goes through [surface runoff lag](sediment-lag-in-surface-runoff.md) and leaves the HRU with the [surface runoff](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_hyds.f90#L67), not with the lateral or tile flow.

The same routine adds [organic nitrogen and phosphorus](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_latsed.f90#L49-L52) carried by lateral flow, using the concentrations [lat\_orgn](../../../introduction-1/hydrology/hydrology.hyd/lat_orgn.md) and [lat\_orgp](../../../introduction-1/hydrology/hydrology.hyd/lat_orgp.md) in `hydrology.hyd`.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $sed_{\text{lat}}$ (metric tons) | Added to `sedyld(j)` | Calculated from the equation above |
| $Q_{\text{lat}}$ (mm H2O) | `latq(j)` | Calculated daily; see [Lateral Flow](../../section-2-hydrology/chapter-2-3-soil-water/2-3.5-lateral-flow/README.md) |
| $Q_{\text{tile}}$ (mm H2O) | `qtile` | Calculated daily; see [Tile Drainage](../../section-2-hydrology/chapter-2-3-soil-water/2-3.6-tile-drainage.md) |
| $\text{area}_{\text{hru}}$ | `hru(j)%area_ha` (ha) | Input: [area](../../../introduction-1/connectivity/hru.con/area.md) in `hru.con` |
| $conc_{\text{sed}}$ (mg/L) | `hru(j)%hyd%lat_sed` | Input: [lat\_sed](../../../introduction-1/hydrology/hydrology.hyd/lat_sed.md) in `hydrology.hyd` |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (3)</summary>

* **Sediment is added a second time without the HRU area:** after the correct amount is added, [another line](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_latsed.f90#L42) adds the amount for 1 hectare. The extra sediment is 100% of the correct amount in a 1 ha HRU, 10% in a 10 ha HRU, and 1% in a 100 ha HRU (from source reading).
* **Particle-size loads are 1000 times too large and incomplete:** the [sand, silt, clay, and aggregate loads](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_latsed.f90#L43-L47) leave out the division by 1000 in Equation 4:1.5.1. They also leave out tile flow, and they never include field erosion, because the [lines that split MUSLE sediment by particle size](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ero_ysed.f90#L73-L78) are turned off (from source reading).
* **Organic nitrogen and phosphorus are 100 times too small:** converting from mm and mg/L to kg/ha requires dividing by 100, but the [code](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_latsed.f90#L51-L52) divides by 10,000 (from source reading).

</details>

### Changes from SWAT 2009

* Tile flow carries sediment, and groundwater flow does not.
* The sediment concentration is entered in the hydrology file instead of the HRU file.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:1.5, Eq. 4:1.5.1, pp. 264–265. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=289)
