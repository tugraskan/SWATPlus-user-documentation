# Sediment in Lateral & Groundwater Flow

SWAT+ allows subsurface lateral soil flow and tile drainage to contribute sediment to HRU sediment outflow using a constant lateral sediment concentration:

$$sed_{\text{lat}} = \frac{\left(Q_{\text{lat}} + Q_{\text{tile}}\right)\text{area}_{\text{hru}}\,conc_{\text{sed}}}{1000} \qquad \text{4:1.5.1}$$

where:

* $sed_{\text{lat}}$ is the sediment loading contributed by lateral and tile flow (metric tons),
* $Q_{\text{lat}}$ is lateral soil water flow for the day (mm H2O),
* $Q_{\text{tile}}$ is tile drainage flow for the day (mm H2O),
* $\text{area}_{\text{hru}}$ is the HRU area ($\text{km}^{2}$), and
* $conc_{\text{sed}}$ is the concentration of sediment in lateral flow (mg/L).

With $1\text{ km}^{2} = 100\text{ ha}$, $1\text{ mm} \times 1\text{ ha} = 10\text{ m}^{3}$, and $1\text{ mg/L} = 10^{-6}\text{ metric tons/m}^{3}$, Equation 4:1.5.1 equivalently writes $sed_{\text{lat}} = (Q_{\text{lat}} + Q_{\text{tile}})\,\text{area}_{\text{ha}}\,conc_{\text{sed}} / 100{,}000$ when HRU area is expressed in hectares.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Lateral and tile sediment loading | 4:1.5.1 | Modified (with source discrepancies). Adds lateral and tile sediment in [`swr_latsed.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_latsed.f90#L37-L42) (`#L38`, duplicated without `area_ha` at `#L42`), drops groundwater sediment (`aqu_1d_control`), and scales particle-size yields and lateral organic N/P at discrepant factors. |

Subsurface lateral and tile sediment additions execute daily in [`swr_latsed.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_latsed.f90#L37-L61) (alongside lateral organic N and P). In SWAT+, `aqu_1d_control` does not transport sediment in shallow or deep groundwater flow (`sed_lat` applies to lateral soil water `latq` and tile flow `qtile`, not groundwater `flo`).

[`swr_latsed.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_latsed.f90#L37-L61)

```fortran
      !! add sediment from lateral and tile flow - t=ppm*ha*mm*10/100,000;  m3=ha*mm*10; ppm=t/m3/1.e-6
      sedyld(j) = sedyld(j) + hru(j)%hyd%lat_sed * hru(j)%area_ha * (latq(j) + qtile) / 100000.

      !! update sediment yield for sediment in lateral and tile flow
      !! mm * 1 t/m3 * 10,000 m2/ha * mm/1,000 m * 1/1,000,000 ppm = 1/10,000
      sedyld(j)=sedyld(j) + (latq(j) + qtile) * hru(j)%hyd%lat_sed / 100000.
      sanyld(j)=sanyld(j)+ latq(j) * hru(j)%km * hru(j)%hyd%lat_sed * soil(j)%det_san
      silyld(j)=silyld(j)+ latq(j) * hru(j)%km * hru(j)%hyd%lat_sed * soil(j)%det_sil
      clayld(j)=clayld(j)+ latq(j) * hru(j)%km * hru(j)%hyd%lat_sed * soil(j)%det_cla
      sagyld(j)=sagyld(j)+ latq(j) * hru(j)%km * hru(j)%hyd%lat_sed * soil(j)%det_sag
      lagyld(j)=lagyld(j)+ latq(j) * hru(j)%km * hru(j)%hyd%lat_sed * soil(j)%det_lag

      !! organic n and p in the lateral flow     - by J.Jeong BREC 2011
      !mm*mg/L*1000L/m3*kg/1000000mg*m3/10ha-mm=kg/ha
      sedorgn(j) = sedorgn(j) + latq(j) * hru(j)%hyd%lat_orgn /10000.
      sedorgp(j) = sedorgp(j) + latq(j) * hru(j)%hyd%lat_orgp /10000.

      if (sedyld(j) < 0.) sedyld(j) = 0.
      if (sanyld(j) < 0.) sanyld(j) = 0.0
      if (silyld(j) < 0.) silyld(j) = 0.0
      if (clayld(j) < 0.) clayld(j) = 0.0
      if (sagyld(j) < 0.) sagyld(j) = 0.0
      if (lagyld(j) < 0.) lagyld(j) = 0.0
      if (sedorgn(j) < 0.) sedorgn(j) = 0.0
      if (sedorgp(j) < 0.) sedorgp(j) = 0.0
```

Three discrepancies are evident in [`swr_latsed.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_latsed.f90#L38-L52) from source reading (not confirmed by a model run):

* **Double sediment addition (`#L38` and `#L42`):** `sedyld(j)` adds `hru(j)%hyd%lat_sed * hru(j)%area_ha * (latq(j) + qtile) / 100000.` at line 38, then adds `(latq(j) + qtile) * hru(j)%hyd%lat_sed / 100000.` again at line 42 (missing `area_ha`).
* **Particle-size unit scaling (`#L43-L47`):** `sanyld` through `lagyld` multiply `latq(j) * hru(j)%km * lat_sed * soil%det_*` without dividing by `1000.` (`1000` times larger than Equation 4:1.5.1 in metric tons).
* **Lateral organic nutrient divisor (`#L51-L52`):** Although the comment derives `kg/ha` as dividing by `100.` (`1 mm * 1 mg/L * 10 m3/ha / 10^6 mg/kg * 1000 L/m3 = 0.01 kg/ha`, i.e., `/ 100.`), lines 51–52 divide by `10000.` instead of `100.`.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $sed_{\text{lat}}$ (metric tons) | Added to `sedyld(j)` | Calculated daily in [`swr_latsed.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_latsed.f90#L38-L42) |
| $Q_{\text{lat}}$ (mm H2O) | `latq(j)` | Lateral soil flow; see [Lateral Flow](../../section-2-hydrology/chapter-2-3-soil-water/2-3.5-lateral-flow/README.md) |
| $Q_{\text{tile}}$ (mm H2O) | `qtile` | Tile drainage flow; see [Tile Drainage](../../section-2-hydrology/chapter-2-3-soil-water/2-3.6-tile-drainage.md) |
| $\text{area}_{\text{hru}}$ ($\text{km}^{2}$, ha) | `hru(j)%km`, `hru(j)%area_ha` | Copied from `ob(iob)%area_ha` ([area](../../../introduction-1/connectivity/hru.con/area.md) in `hru.con`) |
| $conc_{\text{sed}}$ (mg/L) | `hru(j)%hyd%lat_sed` | [lat\_sed](../../../introduction-1/hydrology/hydrology.hyd/lat_sed.md) in `hydrology.hyd` |

### Changes from SWAT 2009

* Replaces groundwater return flow in Equation 4:1.5.1 with tile drainage; the one-dimensional aquifer module does not transport sediment.
* Moves the lateral sediment concentration input from the HRU file into the hydrology input file and adds lateral-flow organic nitrogen and phosphorus loading inputs (Table 4:1-8).

Table 4:1-8: SWAT+ input variables that pertain to lateral and tile sediment calculations.

| SWAT 2009 variable | SWAT+ field | Origin |
| --- | --- | --- |
| `LAT_SED` | `hru(j)%hyd%lat_sed` | [lat\_sed](../../../introduction-1/hydrology/hydrology.hyd/lat_sed.md) in `hydrology.hyd` |
| `LAT_ORGN`, `LAT_ORGP` | `hru(j)%hyd%lat_orgn`, `hru(j)%hyd%lat_orgp` | [lat\_orgn](../../../introduction-1/hydrology/hydrology.hyd/lat_orgn.md), [lat\_orgp](../../../introduction-1/hydrology/hydrology.hyd/lat_orgp.md) in `hydrology.hyd` |

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:1.5, Eq. 4:1.5.1, Table 4:1-8, pp. 264–265. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=289)
