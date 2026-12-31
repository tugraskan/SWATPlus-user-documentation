# Impact of Climate on Radiation-Use Efficiency

Radiation-use efficiency is sensitive to variations in atmospheric CO₂ concentrations, and equations have been incorporated into SWAT+ to modify the default radiation-use efficiency values in the plant database for climate change studies. The relationship used to adjust the radiation-use efficiency for effects of elevated CO₂ is (Stockle et al., 1992):

$$RUE = \frac{100\,CO_2}{CO_2 + \exp(r_1 - r_2\,CO_2)} \qquad \text{5:2.1.4}$$

where:

- $RUE$ is the radiation-use efficiency of the plant ((kg/ha)/(MJ/m²), or $10^{-1}$ g/MJ)
- $CO_2$ is the concentration of carbon dioxide in the atmosphere (ppmv)
- $r_1$ and $r_2$ are shape coefficients

The shape coefficients are calculated by solving equation 5:2.1.4 using two known points, $(RUE_{\text{amb}}, CO_{2,\text{amb}})$ and $(RUE_{\text{hi}}, CO_{2,\text{hi}})$:

$$r_1 = \ln\!\left[\frac{CO_{2,\text{amb}}}{0.01\,RUE_{\text{amb}}} - CO_{2,\text{amb}}\right] + r_2\,CO_{2,\text{amb}} \qquad \text{5:2.1.5}$$

where:

- $r_1$ is the first shape coefficient
- $r_2$ is the second shape coefficient
- $CO_{2,\text{amb}}$ is the ambient atmospheric CO₂ concentration, 330 ppmv
- $RUE_{\text{amb}}$ is the radiation-use efficiency of the plant at ambient CO₂ concentration ((kg/ha)/(MJ/m²), or $10^{-1}$ g/MJ)

$$r_2 = \frac{\ln\!\left[\dfrac{CO_{2,\text{amb}}}{0.01\,RUE_{\text{amb}}} - CO_{2,\text{amb}}\right] - \ln\!\left[\dfrac{CO_{2,\text{hi}}}{0.01\,RUE_{\text{hi}}} - CO_{2,\text{hi}}\right]}{CO_{2,\text{hi}} - CO_{2,\text{amb}}} \qquad \text{5:2.1.6}$$

where:

- $r_2$ is the second shape coefficient
- $CO_{2,\text{amb}}$ is the ambient atmospheric CO₂ concentration (ppmv)
- $RUE_{\text{amb}}$ is the radiation-use efficiency at ambient CO₂ concentration ((kg/ha)/(MJ/m²), or $10^{-1}$ g/MJ)
- $CO_{2,\text{hi}}$ is an elevated atmospheric CO₂ concentration (ppmv)
- $RUE_{\text{hi}}$ is the radiation-use efficiency at the elevated CO₂ concentration ((kg/ha)/(MJ/m²), or $10^{-1}$ g/MJ)

Equation 5:2.1.4 was developed when the ambient atmospheric CO₂ concentration was 330 ppmv and is valid for carbon dioxide concentrations in the range 330–660 ppmv. Even though the ambient atmospheric concentration of carbon dioxide is now higher than 330 ppmv, this value is still used in the calculation. SWAT+ applies the adjustment only when the CO₂ concentration set for the basin is above 350 ppmv; otherwise $RUE = RUE_{\text{amb}}$.

Stockle and Kiniry (1990) have shown that a plant's radiation-use efficiency is affected by vapor pressure deficit. For a plant, a threshold vapor pressure deficit is defined at which the plant's radiation-use efficiency begins to drop in response to the vapor pressure deficit. The adjusted radiation-use efficiency is calculated:

$$RUE = RUE_{\text{vpd}=1} - \Delta rue_{\text{dcl}}\,(vpd - vpd_{\text{thr}}) \qquad \text{if } vpd > vpd_{\text{thr}} \qquad \text{5:2.1.7}$$

where:

- $RUE$ is the radiation-use efficiency adjusted for vapor pressure deficit ((kg/ha)/(MJ/m²), or $10^{-1}$ g/MJ)
- $RUE_{\text{vpd}=1}$ is the radiation-use efficiency at a vapor pressure deficit of 1 kPa ((kg/ha)/(MJ/m²), or $10^{-1}$ g/MJ)
- $\Delta rue_{\text{dcl}}$ is the rate of decline in radiation-use efficiency per unit increase in vapor pressure deficit ((kg/ha)/(MJ/m²) per kPa)
- $vpd$ is the vapor pressure deficit (kPa)
- $vpd_{\text{thr}}$ is the threshold vapor pressure deficit (kPa)

$$RUE = RUE_{\text{vpd}=1} \qquad \text{if } vpd \le vpd_{\text{thr}} \qquad \text{5:2.1.8}$$

where:

- $RUE$ is the adjusted radiation-use efficiency ((kg/ha)/(MJ/m²), or $10^{-1}$ g/MJ)
- $RUE_{\text{vpd}=1}$ is the radiation-use efficiency at a vapor pressure deficit of 1 kPa ((kg/ha)/(MJ/m²), or $10^{-1}$ g/MJ)
- $vpd$ is the vapor pressure deficit (kPa)
- $vpd_{\text{thr}}$ is the threshold vapor pressure deficit (kPa)

The radiation-use efficiency from the plant growth database, or the value adjusted for carbon dioxide with equation 5:2.1.4, is used for $RUE_{\text{vpd}=1}$. The threshold vapor pressure deficit is assumed to be 1.0 kPa for all plants ($vpd_{\text{thr}} = 1.0$). When the deficit exceeds the threshold, the radiation-use efficiency is never allowed to fall below 27% of $RUE_{\text{amb}}$. This minimum value was based on field observations (Kiniry, personal communication, 2001).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Carbon dioxide response | 5:2.1.4 | Implemented when the basin CO₂ value is above 350 ppmv; see known implementation issues below |
| Shape coefficients | 5:2.1.5, 5:2.1.6 | Implemented once for each plant at startup |
| Vapor pressure deficit | 5:2.1.7, 5:2.1.8 | Implemented |

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $RUE$ | `beadj` | Calculated daily in `pl_biomass_gro` |
| $CO_2$ | `co2y(time%yrs)` | Yearly value from [co2_yr.dat](../../../../../introduction-1/climate/co2_yr.dat/README.md), or the basin value |
| $r_1$, $r_2$ | `plcp(idp)%ruc1`, `ruc2` | Fitted in `plantparm_init` |
| $CO_{2,\text{amb}}$ | `c1 = 330.` | Built-in constant |
| $RUE_{\text{amb}}$ | `pldb(idp)%bio_e` | [bm_e](../../../../../introduction-1/databases/plants.plt/untitled-17.md) in plants.plt |
| $CO_{2,\text{hi}}$ | `pldb(idp)%co2hi` | [co2_hi](../../../../../introduction-1/databases/plants.plt/co2_hi.md); a value of 330 is replaced by 660 |
| $RUE_{\text{hi}}$ | `pldb(idp)%bioehi` | [bm_e_hi](../../../../../introduction-1/databases/plants.plt/bm_e_hi.md) |
| $RUE_{\text{vpd}=1}$ | `beadj` before the deficit step | Database or CO₂-adjusted value |
| $\Delta rue_{\text{dcl}}$ | `pldb(idp)%wavp` | [ru_vpd](../../../../../introduction-1/databases/plants.plt/ru_vpd.md) |
| $vpd$ | `vpd` | Calculated in `et_pot` |
| $vpd_{\text{thr}}$ | `1.0` | Built-in constant |

**Shape coefficients.** The efficiencies are multiplied by 0.01 before the curve is fitted. [plantparm_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plantparm_init.f90#L56-L62):

```fortran
          c1 = 330.                        !! ambient CO2
          if (pldb(ic)%co2hi == 330.) pldb(ic)%co2hi = 660.
          b1 = pldb(ic)%bio_e * .01        !! "ambient" bio-e ratio/100
          b2 = pldb(ic)%bioehi * .01                !! "elevated" bio-e ratio/100

!!        determine shape parameters for the radiation use efficiency equation
          call ascrv(b1, b2, c1, pldb(ic)%co2hi, plcp(ic)%ruc1, plcp(ic)%ruc2)
```

The fit itself is in [ascrv.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ascrv.f90#L31-L33):

```fortran
      xx = Log(x3/x1 - x3)
      x6 = (xx - Log(x4/x2 - x4)) / (x4 - x3)
      x5 = xx + (x3 * x6)
```

**Carbon dioxide adjustment.** [pl_biomass_gro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_biomass_gro.f90#L43-L48):

```fortran
          if (bsn_prm%co2 > 350.) then
            beadj = 100. * co2y(time%yrs) / (co2y(time%yrs) +        &
                Exp(plcp(idp)%ruc1 - co2y(time%yrs) * plcp(idp)%ruc2))
          else
            beadj = pldb(idp)%bio_e
          end if
```

The basin value is [co2](../../../../../introduction-1/basin-1/parameters.bsn/co2.md) in parameters.bsn; a value below 100 ppmv [becomes 400](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/basin_prm_default.f90#L51), so the adjustment is normally active. The test uses this basin value, while the curve uses the yearly value. With a basin value above 350, a yearly value below 330 ppmv lowers efficiency below the database value.

**Vapor pressure deficit.** The deficit comes from the day's mean temperature and relative humidity. [et_pot.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_pot.f90#L106-L108):

```fortran
      ea = Ee(w%tave)
      ed = ea * w%rhum
      vpd = ea - ed
```

[pl_biomass_gro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_biomass_gro.f90#L50-L56):

```fortran
          !! adjust radiation-use efficiency for vapor pressure deficit
          !!assumes vapor pressure threshold of 1.0 kPa
          if (vpd > 1.0) then
            ruedecl = vpd - 1.0
            beadj = beadj - pldb(idp)%wavp * ruedecl
            beadj = Max(beadj, 0.27 * pldb(idp)%bio_e)
          end if
```

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (2)</summary>

* **Yearly carbon dioxide can be ignored:** The adjustment is switched on by the basin value, not the yearly value ([`pl_biomass_gro.f90#L43-L48`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_biomass_gro.f90#L43-L48)). With a basin value of 350 ppmv or less, higher yearly values in co2_yr.dat do not change radiation-use efficiency (confirmed by run).
* **Calibration of radiation-use efficiency:** A `bio_e` change in the calibration files with object type `plt` is never applied: the routine that would change it is skipped for plant parameters ([`cal_conditions.f90#L178-L232`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cal_conditions.f90#L178-L232)). The curve coefficients are also fitted before calibration runs (from source reading).

</details>

### Changes from SWAT 2009

- The carbon dioxide adjustment applies above 350 ppmv; the SWAT 2009 report describes it from 330 ppmv.
- The carbon dioxide concentration can change from year to year.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 5:2.1.1, Equations 5:2.1.4–5:2.1.8, pp. 318–320. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=344)
- Stockle, C.O. and J.R. Kiniry. 1990. Variability in crop radiation-use efficiency associated with vapor-pressure deficit. Field Crops Res. 25:171-181.
- Stockle, C.O., J.R. Williams, N.J. Rosenberg, and C.A. Jones. 1992. A method for estimating the direct and climatic effects of rising atmospheric carbon dioxide on growth and yield of crops: Part 1—Modification of the EPIC model for climate change analysis. Agricultural Systems 38:225-238.
