# Impact of Climate on Radiation-Use Efficiency

Radiation-use efficiency responds to both atmospheric $\text{CO}_{2}$ concentration and vapor pressure deficit (VPD). SWAT+ adjusts baseline plant radiation-use efficiency using equations developed for climate impact assessment.

## Elevated Atmospheric $\text{CO}_{2}$ Adjustment

To represent elevated $\text{CO}_{2}$ fertilization, SWAT+ adjusts radiation-use efficiency using the logistic function of Stockle et al. (1992):

$$
RUE = \frac{100\,CO_2}{CO_2 + \exp(r_1 - r_2\,CO_2)} \qquad \text{5:2.1.4}
$$

where:

- $RUE$ is radiation-use efficiency ($\text{(kg/ha)/(MJ/m}^{2}\text{)}$).
- $CO_2$ is the atmospheric carbon dioxide concentration (ppmv).
- $r_1$ is the first shape coefficient (dimensionless).
- $r_2$ is the second shape coefficient ($\text{ppmv}^{-1}$).

The shape coefficients are fitted from one ambient and one elevated point, with ambient $\text{CO}_{2}$ fixed at 330 ppmv:

$$
r_1 = \ln\!\left[\frac{CO_{2,\text{amb}}}{0.01\,RUE_{\text{amb}}} - CO_{2,\text{amb}}\right] + r_2\,CO_{2,\text{amb}} \qquad \text{5:2.1.5}
$$

where:

- $r_1$ is the first shape coefficient (dimensionless).
- $CO_{2,\text{amb}}$ is the ambient atmospheric carbon dioxide concentration (330 ppmv).
- $RUE_{\text{amb}}$ is the radiation-use efficiency at ambient carbon dioxide ($\text{(kg/ha)/(MJ/m}^{2}\text{)}$).
- $r_2$ is the second shape coefficient ($\text{ppmv}^{-1}$).

$$
r_2 = \frac{\ln\!\left[\dfrac{CO_{2,\text{amb}}}{0.01\,RUE_{\text{amb}}} - CO_{2,\text{amb}}\right] - \ln\!\left[\dfrac{CO_{2,\text{hi}}}{0.01\,RUE_{\text{hi}}} - CO_{2,\text{hi}}\right]}{CO_{2,\text{hi}} - CO_{2,\text{amb}}} \qquad \text{5:2.1.6}
$$

where:

- $r_2$ is the second shape coefficient ($\text{ppmv}^{-1}$).
- $CO_{2,\text{amb}}$ is the ambient atmospheric carbon dioxide concentration (330 ppmv).
- $RUE_{\text{amb}}$ is the radiation-use efficiency at ambient carbon dioxide ($\text{(kg/ha)/(MJ/m}^{2}\text{)}$).
- $CO_{2,\text{hi}}$ is the elevated atmospheric carbon dioxide concentration (ppmv).
- $RUE_{\text{hi}}$ is the radiation-use efficiency at elevated carbon dioxide ($\text{(kg/ha)/(MJ/m}^{2}\text{)}$).

Equation 5:2.1.4 was parameterized for $330\text{–}660\,\text{ppmv}$ $\text{CO}_{2}$. When climate adjustment is inactive, SWAT+ sets $RUE = RUE_{\text{amb}}$.

## Vapor Pressure Deficit Decline

High atmospheric vapor pressure deficit above a $1.0\,\text{kPa}$ threshold reduces effective radiation-use efficiency linearly (Neitsch et al., 2011):

$$
RUE = RUE_{\text{vpd}=1} - \Delta rue_{\text{dcl}}\,(vpd - vpd_{\text{thr}}) \qquad \text{if } vpd > vpd_{\text{thr}} \qquad \text{5:2.1.7}
$$

where:

- $RUE$ is radiation-use efficiency ($\text{(kg/ha)/(MJ/m}^{2}\text{)}$).
- $RUE_{\text{vpd}=1}$ is baseline or $\text{CO}_{2}$-adjusted radiation-use efficiency ($\text{(kg/ha)/(MJ/m}^{2}\text{)}$).
- $\Delta rue_{\text{dcl}}$ is the rate of RUE decline per unit VPD ($\text{(kg/ha)/(MJ/m}^{2}\text{)/kPa}$).
- $vpd$ is daily vapor pressure deficit ($\text{kPa}$), and $vpd_{\text{thr}} = 1.0\,\text{kPa}$.
- $vpd_{\text{thr}}$ is the threshold vapor pressure deficit (1.0 kPa).

$$
RUE = RUE_{\text{vpd}=1} \qquad \text{if } vpd \le vpd_{\text{thr}} \qquad \text{5:2.1.8}
$$

where:

- $RUE$ is radiation-use efficiency ($\text{(kg/ha)/(MJ/m}^{2}\text{)}$).
- $RUE_{\text{vpd}=1}$ is baseline or $\text{CO}_{2}$-adjusted radiation-use efficiency ($\text{(kg/ha)/(MJ/m}^{2}\text{)}$).
- $vpd$ is daily vapor pressure deficit ($\text{kPa}$), and $vpd_{\text{thr}} = 1.0\,\text{kPa}$.
- $vpd_{\text{thr}}$ is the threshold vapor pressure deficit (1.0 kPa).

Effective $RUE$ is prevented from dropping below $0.27\,RUE_{\text{amb}}$.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 5:2.1.4 Carbon dioxide response | $RUE = \frac{100\,CO_2}{CO_2 + \exp(r_1 - r_2\,CO_2)}$ | **Gated in `pl_biomass_gro`**: applied only when basin `co2 > 350.`, whatever the annual `co2y` value |
| 5:2.1.5 First shape coefficient | $r_1 = \ln\!\left[\frac{CO_{2,\text{amb}}}{0.01\,RUE_{\text{amb}}} - CO_{2,\text{amb}}\right] + r_2\,CO_{2,\text{amb}}$ | **Exact match in `ascrv`**, called once by `plantparm_init` with `c1 = 330.` |
| 5:2.1.6 Second shape coefficient | $r_2 = \frac{\ln\!\left[\dfrac{CO_{2,\text{amb}}}{0.01\,RUE_{\text{amb}}} - CO_{2,\text{amb}}\right] - \ln\!\left[\dfrac{CO_{2,\text{hi}}}{0.01\,RUE_{\text{hi}}} - CO_{2,\text{hi}}\right]}{CO_{2,\text{hi}} - CO_{2,\text{amb}}}$ | **Exact match in `ascrv`**, called once by `plantparm_init` |
| 5:2.1.7 Vapor pressure deficit decline | $RUE = RUE_{\text{vpd}=1} - \Delta rue_{\text{dcl}}\,(vpd - vpd_{\text{thr}}) \qquad \text{if } vpd > vpd_{\text{thr}}$ | **Exact match in `pl_biomass_gro`**, then limited to at least `0.27 * bio_e` |
| 5:2.1.8 No decline below the threshold | $RUE = RUE_{\text{vpd}=1} \qquad \text{if } vpd \le vpd_{\text{thr}}$ | **Implicit in `pl_biomass_gro`** (`vpd > 1.0` test not met) |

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

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $RUE_{\text{amb}}$ | `pldb(idp)%bio_e` | Baseline RUE in [plants.plt](../../../../../introduction-1/databases/plants.plt/README.md) |
| $CO_{2,\text{hi}}$ (ppmv), $RUE_{\text{hi}}$ | `pldb(idp)%co2hi`, `pldb(idp)%bioehi` | [co2\_hi](../../../../../introduction-1/databases/plants.plt/co2_hi.md), [bm\_e\_hi](../../../../../introduction-1/databases/plants.plt/bm_e_hi.md) in `plants.plt` |
| $\Delta rue_{\text{dcl}}$ | `pldb(idp)%wavp` | [ru\_vpd](../../../../../introduction-1/databases/plants.plt/ru_vpd.md) in `plants.plt` |
| Atmospheric $CO_2$ (ppmv) | `bsn_prm%co2`, `co2y(time%yrs)` | [co2](../../../../../introduction-1/basin-1/parameters.bsn/co2.md) in `parameters.bsn` or `co2_yr.dat` |
| $r_1$, $r_2$ | `plcp(ic)%ruc1`, `plcp(ic)%ruc2` | Fitted by `ascrv` in `plantparm_init` |
| $CO_{2,\text{amb}}$ (ppmv) | `c1 = 330.` | Constant in `plantparm_init` |
| $vpd$, $vpd_{\text{thr}}$ (kPa) | `vpd`, `1.0` | Daily deficit from the evapotranspiration routine; constant threshold in `pl_biomass_gro` |
| $RUE$, $RUE_{\text{vpd}=1}$ | `beadj` | After and before the vapor pressure deficit adjustment in `pl_biomass_gro` |

### Changes from SWAT 2009

Equations 5:2.1.4–5:2.1.8 are retained, using `co2y(time%yrs)` for dynamic annual $\text{CO}_{2}$ time series whenever `bsn_prm%co2 > 350.`.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §5:2.1.1.1, Eqs. 5:2.1.4–5:2.1.8 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Stockle, C.O., J.R. Williams, N.J. Rosenberg, and C.A. Jones. 1992. A method for estimating the direct and climatic effects of rising atmospheric carbon dioxide on growth and yield of crops: Part 1—Modification of the EPIC model for climate change analysis. Agricultural Systems 38:225-238.
