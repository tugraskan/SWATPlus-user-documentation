# Impact of Climate on Radiation-Use Efficiency

Radiation-use efficiency responds to both atmospheric $\text{CO}_{2}$ concentration and vapor pressure deficit (VPD). SWAT+ adjusts baseline plant radiation-use efficiency using equations developed for climate impact assessment.

## Elevated Atmospheric $\text{CO}_{2}$ Adjustment

To represent elevated $\text{CO}_{2}$ fertilization, SWAT+ adjusts radiation-use efficiency using the logistic function of Stockle et al. (1992):

$$RUE = \frac{100\,CO_2}{CO_2 + \exp(r_1 - r_2\,CO_2)} \qquad \text{5:2.1.4}$$

where $RUE$ is radiation-use efficiency ($\text{(kg/ha)/(MJ/m}^{2}\text{)}$), $CO_2$ is atmospheric carbon dioxide concentration ($\text{ppmv}$), and $r_1$, $r_2$ are shape coefficients calibrated from ambient ($CO_{2,\text{amb}} = 330\,\text{ppmv}$, $RUE_{\text{amb}}$) and elevated ($CO_{2,\text{hi}}$, $RUE_{\text{hi}}$) points:

$$r_1 = \ln\!\left[\frac{CO_{2,\text{amb}}}{0.01\,RUE_{\text{amb}}} - CO_{2,\text{amb}}\right] + r_2\,CO_{2,\text{amb}} \qquad \text{5:2.1.5}$$

$$r_2 = \frac{\ln\!\left[\dfrac{CO_{2,\text{amb}}}{0.01\,RUE_{\text{amb}}} - CO_{2,\text{amb}}\right] - \ln\!\left[\dfrac{CO_{2,\text{hi}}}{0.01\,RUE_{\text{hi}}} - CO_{2,\text{hi}}\right]}{CO_{2,\text{hi}} - CO_{2,\text{amb}}} \qquad \text{5:2.1.6}$$

Equation 5:2.1.4 was parameterized for $330\text{–}660\,\text{ppmv}$ $\text{CO}_{2}$. When climate adjustment is inactive, SWAT+ sets $RUE = RUE_{\text{amb}}$.

## Vapor Pressure Deficit Decline

High atmospheric vapor pressure deficit above a $1.0\,\text{kPa}$ threshold reduces effective radiation-use efficiency linearly (Neitsch et al., 2011):

$$RUE = RUE_{\text{vpd}=1} - \Delta rue_{\text{dcl}}\,(vpd - vpd_{\text{thr}}) \qquad \text{if } vpd > vpd_{\text{thr}} \qquad \text{5:2.1.7}$$

$$RUE = RUE_{\text{vpd}=1} \qquad \text{if } vpd \le vpd_{\text{thr}} \qquad \text{5:2.1.8}$$

where $RUE_{\text{vpd}=1}$ is baseline or $\text{CO}_{2}$-adjusted radiation-use efficiency ($\text{(kg/ha)/(MJ/m}^{2}\text{)}$), $\Delta rue_{\text{dcl}}$ is the rate of RUE decline per unit VPD ($\text{(kg/ha)/(MJ/m}^{2}\text{)/kPa}$), $vpd$ is daily vapor pressure deficit ($\text{kPa}$), and $vpd_{\text{thr}} = 1.0\,\text{kPa}$. Effective $RUE$ is prevented from dropping below $0.27\,RUE_{\text{amb}}$.

### Source Code Implementation

**Classification: Direct implementation (`plantparm_init` curve fit; `pl_biomass_gro` $\text{CO}_{2}$ gating bug).**

Shape coefficients `ruc1` and `ruc2` (Equations 5:2.1.5 and 5:2.1.6) are fitted once during plant database initialization in [`plantparm_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plantparm_init.f90#L56-L62) using fixed ambient $\text{CO}_{2}$ `c1 = 330.`:

```fortran
          c1 = 330.                        !! ambient CO2
          if (pldb(ic)%co2hi == 330.) pldb(ic)%co2hi = 660.
          b1 = pldb(ic)%bio_e * .01        !! "ambient" bio-e ratio/100
          b2 = pldb(ic)%bioehi * .01                !! "elevated" bio-e ratio/100

!!        determine shape parameters for the radiation use efficiency equation
          call ascrv(b1, b2, c1, pldb(ic)%co2hi, plcp(ic)%ruc1, plcp(ic)%ruc2)
```

Daily climate adjustment executes in [`pl_biomass_gro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_biomass_gro.f90#L43-L56):

```fortran
          if (bsn_prm%co2 > 350.) then
            beadj = 100. * co2y(time%yrs) / (co2y(time%yrs) +        &
                Exp(plcp(idp)%ruc1 - co2y(time%yrs) * plcp(idp)%ruc2))
          else
            beadj = pldb(idp)%bio_e
          end if

          !! adjust radiation-use efficiency for vapor pressure deficit
          !!assumes vapor pressure threshold of 1.0 kPa
          if (vpd > 1.0) then
            ruedecl = vpd - 1.0
            beadj = beadj - pldb(idp)%wavp * ruedecl
            beadj = Max(beadj, 0.27 * pldb(idp)%bio_e)
          end if
```

By source reading, line 43 gates dynamic $\text{CO}_{2}$ adjustment on static `bsn_prm%co2 > 350.` rather than `co2y(time%yrs) > 350.`, so simulations with annual `co2_yr.dat` values above `350. ppmv` keep `beadj = pldb(idp)%bio_e` unless basin `co2` also exceeds `350.`.

Table: SWAT+ input variables that pertain to climate adjustment of radiation-use efficiency.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $RUE_{\text{amb}}$ | `pldb(idp)%bio_e` | Baseline RUE in [plants.plt](../../../../../introduction-1/databases/plants.plt/README.md) |
| $CO_{2,\text{hi}}$ (ppmv), $RUE_{\text{hi}}$ | `pldb(idp)%co2hi`, `pldb(idp)%bioehi` | [co2\_hi](../../../../../introduction-1/databases/plants.plt/co2_hi.md), [bm\_e\_hi](../../../../../introduction-1/databases/plants.plt/bm_e_hi.md) in `plants.plt` |
| $\Delta rue_{\text{dcl}}$ | `pldb(idp)%wavp` | [ru\_vpd](../../../../../introduction-1/databases/plants.plt/ru_vpd.md) in `plants.plt` |
| Atmospheric $CO_2$ (ppmv) | `bsn_prm%co2`, `co2y(time%yrs)` | [co2](../../../../../introduction-1/basin-1/parameters.bsn/co2.md) in `parameters.bsn` or `co2_yr.dat` |
| Adjusted daily RUE | `beadj` | Computed daily in `pl_biomass_gro` |

### Related literature

Stockle et al. (1992) formulated the elevated $\text{CO}_{2}$ response equation (Equation 5:2.1.4), and Neitsch et al. (2011) document the VPD response and 27% lower floor.

### Changes from SWAT 2009

Equations 5:2.1.4–5:2.1.8 are retained, using `co2y(time%yrs)` for dynamic annual $\text{CO}_{2}$ time series whenever `bsn_prm%co2 > 350.`.
