# Phosphorus Uptake

Plant phosphorus uptake is controlled by the plant phosphorus equation. The plant phosphorus equation calculates the fraction of phosphorus in the plant biomass as a function of growth stage given optimal growing conditions.

$$fr_P = \left(fr_{P,1} - fr_{P,3}\right)\,\left[1 - \frac{fr_{\text{PHU}}}{fr_{\text{PHU}} + \exp(p_1 - p_2\,fr_{\text{PHU}})}\right] + fr_{P,3} \qquad \text{5:2.3.20}$$

where:

- $fr_P$ is the fraction of phosphorus in the plant biomass on a given day
- $fr_{P,1}$ is the normal fraction of phosphorus in the plant biomass at emergence
- $fr_{P,3}$ is the normal fraction of phosphorus in the plant biomass at maturity
- $fr_{\text{PHU}}$ is the fraction of potential heat units accumulated for the plant on a given day in the growing season
- $p_1$ and $p_2$ are shape coefficients

For perennials, including trees, the age of the plant relative to the number of years needed for full development is used in place of $fr_{\text{PHU}}$.

The shape coefficients are calculated by solving equation 5:2.3.20 using two known points, $(fr_{P,2}, fr_{\text{PHU},50\%})$ and $(fr_{P,3}, fr_{\text{PHU},100\%})$:

$$p_1 = \ln\!\left[\frac{fr_{\text{PHU},50\%}}{1 - \dfrac{fr_{P,2} - fr_{P,3}}{fr_{P,1} - fr_{P,3}}} - fr_{\text{PHU},50\%}\right] + p_2\,fr_{\text{PHU},50\%} \qquad \text{5:2.3.21}$$

where:

- $p_1$ and $p_2$ are the first and second shape coefficients
- $fr_{P,1}$, $fr_{P,2}$, and $fr_{P,3}$ are the normal fractions of phosphorus in the plant biomass at emergence, 50% maturity, and maturity
- $fr_{\text{PHU},50\%}$ is the fraction of potential heat units at 50% maturity (0.5)

$$p_2 = \frac{\ln\!\left[\dfrac{fr_{\text{PHU},50\%}}{1 - \dfrac{fr_{P,2} - fr_{P,3}}{fr_{P,1} - fr_{P,3}}} - fr_{\text{PHU},50\%}\right] - \ln\!\left[\dfrac{fr_{\text{PHU},100\%}}{1 - \dfrac{fr_{P,\sim 3} - fr_{P,3}}{fr_{P,1} - fr_{P,3}}} - fr_{\text{PHU},100\%}\right]}{fr_{\text{PHU},100\%} - fr_{\text{PHU},50\%}} \qquad \text{5:2.3.22}$$

where:

- $p_2$ is the second shape coefficient
- $fr_{P,\sim 3}$ is the normal fraction of phosphorus in the plant biomass near maturity
- $fr_{\text{PHU},100\%}$ is the fraction of potential heat units at maturity (1.0)

The normal fraction of phosphorus near maturity, $fr_{P,\sim 3}$, is used in equation 5:2.3.22 to ensure that the denominator term does not equal 1. The model assumes $(fr_{P,\sim 3} - fr_{P,3}) = 0.00001$.

To determine the mass of phosphorus that should be stored in the plant biomass for the growth stage, SWAT+ multiplies the phosphorus fraction by the aboveground plant biomass:

$$bio_{P,\text{opt}} = fr_P \cdot bio_{\text{ag}} \qquad \text{5:2.3.23}$$

where:

- $bio_{P,\text{opt}}$ is the optimal mass of phosphorus stored in plant material for the current growth stage (kg P/ha)
- $fr_P$ is the optimal fraction of phosphorus in the plant biomass for the current growth stage
- $bio_{\text{ag}}$ is the aboveground plant biomass on a given day (kg/ha)

Originally, SWAT calculated the plant nutrient demand for a given day by taking the difference between the nutrient content of the plant biomass expected for the plant's growth stage and the actual nutrient content. This method was found to calculate an excessive nutrient demand immediately after a cutting (i.e. harvest operation). The plant phosphorus demand for a given day is calculated:

$$P_{\text{up}} = 1.5\,\min\!\begin{cases} bio_{P,\text{opt}} - bio_P \\ 4\,fr_{P,3}\,\Delta bio \end{cases} \qquad \text{5:2.3.24}$$

where:

- $P_{\text{up}}$ is the potential phosphorus uptake (kg P/ha)
- $bio_{P,\text{opt}}$ is the optimal mass of phosphorus for the current growth stage (kg P/ha)
- $bio_P$ is the actual mass of phosphorus stored in the aboveground plant material (kg P/ha)
- $fr_{P,3}$ is the normal fraction of phosphorus in the plant biomass at maturity
- $\Delta bio$ is the potential increase in total plant biomass on a given day (kg/ha)

The difference between the phosphorus content expected for the plant's growth stage and the actual phosphorus content is multiplied by 1.5 to simulate luxury phosphorus uptake.

The depth distribution of phosphorus uptake is calculated with the function:

$$P_{\text{up},z} = \frac{P_{\text{up}}}{1 - \exp(-\beta_p)}\,\left[1 - \exp\!\left(-\beta_p\,\frac{z}{z_{\text{root}}}\right)\right] \qquad \text{5:2.3.25}$$

where:

- $P_{\text{up},z}$ is the potential phosphorus uptake from the soil surface to depth $z$ (kg P/ha)
- $P_{\text{up}}$ is the potential phosphorus uptake (kg P/ha)
- $\beta_p$ is the phosphorus uptake distribution parameter
- $z$ is the depth from the soil surface (mm)
- $z_{\text{root}}$ is the depth of root development in the soil (mm)

The potential phosphorus uptake for a soil layer is calculated by solving equation 5:2.3.25 for the depth at the upper and lower boundaries of the soil layer and taking the difference:

$$P_{\text{up},ly} = P_{\text{up},zl} - P_{\text{up},zu} \qquad \text{5:2.3.26}$$

where:

- $P_{\text{up},ly}$ is the potential phosphorus uptake for layer $ly$ (kg P/ha)
- $P_{\text{up},zl}$ is the potential phosphorus uptake from the soil surface to the lower boundary of the soil layer (kg P/ha)
- $P_{\text{up},zu}$ is the potential phosphorus uptake from the soil surface to the upper boundary of the soil layer (kg P/ha)

Root density is greatest near the surface, and phosphorus uptake in the upper portion of the soil will be greater than in the lower portion. The depth distribution of phosphorus uptake is controlled by $\beta_p$, the phosphorus uptake distribution parameter, a variable users are allowed to adjust. The illustration of [nitrogen uptake](nitrogen-uptake/README.md) as a function of depth for four different uptake distribution parameter values in Figure 5:2-4 is valid for phosphorus uptake as well.

Phosphorus removed from the soil by plants is taken from the solution phosphorus pool. The importance of the phosphorus uptake distribution parameter lies in its control over the maximum amount of solution P removed from the upper layers. Because the top 10 mm of the soil profile interacts with surface runoff, the phosphorus uptake distribution parameter will influence the amount of labile phosphorus available for transport in surface runoff. The model allows lower layers in the root zone to fully compensate for lack of solution P in the upper layers, so there should not be significant changes in phosphorus stress with variation in the value used for $\beta_p$.

The actual amount of phosphorus removed from a soil layer is calculated:

$$P_{\text{actualup},ly} = \min\!\left[P_{\text{up},ly} + P_{\text{demand}},\,P_{\text{solution},ly}\right] \qquad \text{5:2.3.27}$$

where:

- $P_{\text{actualup},ly}$ is the actual phosphorus uptake for layer $ly$ (kg P/ha)
- $P_{\text{up},ly}$ is the potential phosphorus uptake for layer $ly$ (kg P/ha)
- $P_{\text{demand}}$ is the phosphorus uptake demand not met by overlying soil layers (kg P/ha)
- $P_{\text{solution},ly}$ is the phosphorus content of the soil solution in layer $ly$ (kg P/ha)

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Optimal phosphorus fraction | 5:2.3.20 | Implemented; perennials use plant age |
| Shape coefficients | 5:2.3.21, 5:2.3.22 | Implemented once for each plant at startup |
| Optimal phosphorus mass | 5:2.3.23 | Implemented with aboveground biomass |
| Demand | 5:2.3.24 | Implemented differently: the second limit applies only to large demands |
| Depth distribution | 5:2.3.25, 5:2.3.26 | Implemented, with the root depth extended to the bottom of its layer; see known implementation issues below |
| Actual uptake | 5:2.3.27 | Implemented; see known implementation issues below |

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $fr_P$ | `pcom(j)%plm(ipl)%p_fr` | Calculated in `pl_pupd` |
| $fr_{P,1}$, $fr_{P,2}$, $fr_{P,3}$ | `pltpfr1`, `pltpfr2`, `pltpfr3` | [frac_p_em](../../../../introduction-1/databases/plants.plt/frac_p_em.md), [frac_p_50](../../../../introduction-1/databases/plants.plt/frac_p_50.md), [frac_p_mat](../../../../introduction-1/databases/plants.plt/frac_p_mat.md) |
| $fr_{P,\sim 3}$ | `fr_P,3 + 0.00001` | Built-in |
| $fr_{\text{PHU}}$ | `matur_frac` | Heat unit fraction, or plant age for perennials |
| $fr_{\text{PHU},50\%}$, $fr_{\text{PHU},100\%}$ | `0.5`, `1.0` | Built-in |
| $p_1$, $p_2$ | `plcp(idp)%pup1`, `pup2` | Fitted in `plantparm_init` |
| $bio_{P,\text{opt}}$ | `up2(ipl)` | Calculated in `pl_pupd` |
| $bio_{\text{ag}}$, $bio_P$ | `pl_mass(j)%ab_gr(ipl)%m`, `%p` | Aboveground mass and phosphorus |
| $P_{\text{up}}$ | `uapd(ipl)` | Demand |
| $\Delta bio$ | `bioday` | [Potential daily biomass](../potential-growth/biomass-production/README.md) |
| $\beta_p$ | `bsn_prm%p_updis` | [p_uptake](../../../../introduction-1/basin-1/parameters.bsn/p_uptake.md); 20 when left at zero |
| $z$, $z_{\text{root}}$ | `soil_depth`, `root_depth` | Layer bottom, and the bottom of the deepest rooted layer |
| $P_{\text{up},z}$, $P_{\text{up},zl}$ | `upmx` | Calculated in `pl_pup` |
| $P_{\text{up},zu}$, $P_{\text{up},ly}$, $P_{\text{demand}}$ | contained in `upmx - pplnt(j)` | Not stored separately |
| $P_{\text{actualup},ly}$ | `uapl` | Calculated in `pl_pup` |
| $P_{\text{solution},ly}$ | `soil1(j)%mp(l)%lab` | Labile phosphorus |

**Shape coefficients.** [plantparm_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plantparm_init.f90#L78-L86):

```fortran
          if (pldb(ic)%pltpfr1 - pldb(ic)%pltpfr2 < .0001)                  &
                         pldb(ic)%pltpfr2 = pldb(ic)%pltpfr1 - .0001
          if (pldb(ic)%pltpfr2 - pldb(ic)%pltpfr3 < .0001)                  &
                         pldb(ic)%pltpfr3 = .75 * pldb(ic)%pltpfr3
          b1 = pldb(ic)%pltpfr1 - pldb(ic)%pltpfr3     !!normalize P fractions
          b2 = 1. - (pldb(ic)%pltpfr2 - pldb(ic)%pltpfr3) / b1
          b3 = 1. - .00001 / b1
!!        determine shape parameters for plant phosphorus uptake equation
          call ascrv(b2, b3, .5, 1., plcp(ic)%pup1, plcp(ic)%pup2)
```

**Optimal mass and demand.** [pl_pupd.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_pupd.f90#L51-L64):

```fortran
      if (pldb(idp)%typ == "perennial") then
        matur_frac = float(pcom(j)%plcur(ipl)%curyr_mat) / float(pldb(idp)%mat_yrs)
      else  !annuals
        matur_frac = pcom(j)%plcur(ipl)%phuacc
      end if

      pcom(j)%plm(ipl)%p_fr = (pldb(idp)%pltpfr1 - pldb(idp)%pltpfr3) *             &
        (1. - matur_frac / (matur_frac + Exp(plcp(idp)%pup1 - plcp(idp)%pup2 *      &
        matur_frac))) + pldb(idp)%pltpfr3

      up2(ipl) = pcom(j)%plm(ipl)%p_fr * pl_mass(j)%ab_gr(ipl)%m
      if (up2(ipl) < pl_mass(j)%ab_gr(ipl)%p) up2(ipl) = pl_mass(j)%ab_gr(ipl)%p
      uapd(ipl) = up2(ipl) - pl_mass(j)%ab_gr(ipl)%p
      uapd(ipl) = 1.5 * uapd(ipl)                     !! luxury p uptake
```

**Community share and growth limit.** When the community demand exceeds the labile phosphorus in the profile, each plant gets a [share factor](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_biomass_gro.f90#L77-L81). The growth limit is applied to the demand after the 1.5 multiplier, and only when that demand is above 10 kg P/ha, which daily demand seldom reaches. [pl_biomass_gro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_biomass_gro.f90#L84-L86):

```fortran
          if (uapd(ipl) > 10.) then
            uapd(ipl) = Min(4. * pldb(idp)%pltpfr3 * bioday, uapd(ipl))
          end if
```

**Root depth used.** It is [extended to the bottom of its layer](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_pup.f90#L57-L65), as for nitrogen.

**Layer uptake.** [pl_pup.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_pup.f90#L67-L74):

```fortran
      do l = 1, soil(j)%nly
        soil_depth = soil(j)%phys(l)%d
        if (root_depth < soil_depth) exit
        upmx = uapd(ipl) * rto_solp * (1. - Exp_w(-bsn_prm%p_updis * soil_depth / root_depth)) / uptake%p_norm
        uapl = Min(upmx - pplnt(j), soil1(j)%mp(l)%lab)
        pplnt(j) = pplnt(j) + uapl
        soil1(j)%mp(l)%lab = soil1(j)%mp(l)%lab - uapl
      end do
```

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (3)</summary>

* **Uptake total shared between plants:** As for [nitrogen](nitrogen-uptake/README.md), the running total `pplnt` is reset once a day ([`sim_initday.f90#L61`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sim_initday.f90#L61)) and not for each plant, so a later plant is credited with the earlier plants' uptake as well (from source reading).
* **Root phosphorus counted twice:** The uptake routine adds the root share to the roots ([`pl_pup.f90#L77-L80`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_pup.f90#L77-L80)), and the partitioning step then divides the whole uptake among the organs again, including the roots ([`pl_partition.f90#L144-L180`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_partition.f90#L144-L180)) (from source reading).
* **Calibrating the distribution parameter:** The denominator of equation 5:2.3.25 is calculated before calibration and is not updated when `p_updis` is calibrated ([`basin_prm_default.f90#L57`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/basin_prm_default.f90#L57)). The difference is negligible for values near the default (from source reading).

</details>

### Changes from SWAT 2009

- The optimal phosphorus mass is based on aboveground biomass instead of total biomass.
- Perennials use plant age instead of the season's heat units for the optimal phosphorus fraction.
- The root depth used for uptake reaches to the bottom of the deepest rooted layer.
- When several plants compete for too little phosphorus, their demands are shared out.

| SWAT 2009 variable (file) | SWAT+ |
| --- | --- |
| PLTNFR(1), PLTNFR(2), PLTNFR(3) (crop.dat) | [frac_n_em](../../../../introduction-1/databases/plants.plt/frac_n_em.md), [frac_n_50](../../../../introduction-1/databases/plants.plt/frac_n_50.md), [frac_n_mat](../../../../introduction-1/databases/plants.plt/frac_n_mat.md) |
| N_UPDIS (.bsn) | [n_uptake](../../../../introduction-1/basin-1/parameters.bsn/n_uptake.md) |
| PLTPFR(1), PLTPFR(2), PLTPFR(3) (crop.dat) | [frac_p_em](../../../../introduction-1/databases/plants.plt/frac_p_em.md), [frac_p_50](../../../../introduction-1/databases/plants.plt/frac_p_50.md), [frac_p_mat](../../../../introduction-1/databases/plants.plt/frac_p_mat.md) |
| P_UPDIS (.bsn) | [p_uptake](../../../../introduction-1/basin-1/parameters.bsn/p_uptake.md) |

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 5:2.3.2, Equations 5:2.3.19–5:2.3.26, pp. 335–338. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=361)
