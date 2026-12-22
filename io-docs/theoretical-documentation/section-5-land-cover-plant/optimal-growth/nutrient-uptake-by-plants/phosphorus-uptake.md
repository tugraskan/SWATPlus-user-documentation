# Phosphorus Uptake

Plant phosphorus uptake follows an optimal phosphorus fraction curve that declines from emergence to maturity under ideal growing conditions:

$$
fr_P = \left(fr_{P,1} - fr_{P,3}\right)\,\left[1 - \frac{fr_{\text{mat}}}{fr_{\text{mat}} + \exp(p_1 - p_2\,fr_{\text{mat}})}\right] + fr_{P,3} \qquad \text{5:2.3.20}
$$

where:

- $fr_P$ is the optimal fraction of phosphorus in the plant biomass (dimensionless).
- $fr_{P,1}$ is the normal fraction of phosphorus in the biomass at emergence (dimensionless).
- $fr_{P,3}$ is the normal fraction of phosphorus in the biomass at maturity (dimensionless).
- $fr_{\text{mat}}$ is the fraction of maturity: $fr_{\text{PHU}}$ for annuals and $yr_{\text{cur}}/yr_{\text{fulldev}}$ for perennials (dimensionless).
- $p_1$ is the first shape coefficient (dimensionless).
- $p_2$ is the second shape coefficient (dimensionless).

The shape coefficients are solved from the phosphorus fractions at emergence, at 50% of maturity, and near maturity. The near-maturity fraction is set 0.00001 above the maturity fraction:

$$
p_1 = \ln\!\left[\frac{fr_{\text{PHU},50\%}}{1 - \dfrac{fr_{P,2} - fr_{P,3}}{fr_{P,1} - fr_{P,3}}} - fr_{\text{PHU},50\%}\right] + p_2\,fr_{\text{PHU},50\%} \qquad \text{5:2.3.21}
$$

where:

- $p_1$ is the first shape coefficient (dimensionless).
- $fr_{\text{PHU},50\%}$ is the fraction of potential heat units at 50% of maturity (0.5).
- $fr_{P,2}$ is the normal fraction of phosphorus in the biomass at 50% of maturity (dimensionless).
- $fr_{P,3}$ is the normal fraction of phosphorus in the biomass at maturity (dimensionless).
- $fr_{P,1}$ is the normal fraction of phosphorus in the biomass at emergence (dimensionless).
- $p_2$ is the second shape coefficient (dimensionless).

$$
p_2 = \frac{\ln\!\left[\dfrac{fr_{\text{PHU},50\%}}{1 - \dfrac{fr_{P,2} - fr_{P,3}}{fr_{P,1} - fr_{P,3}}} - fr_{\text{PHU},50\%}\right] - \ln\!\left[\dfrac{fr_{\text{PHU},100\%}}{1 - \dfrac{fr_{P,\sim 3} - fr_{P,3}}{fr_{P,1} - fr_{P,3}}} - fr_{\text{PHU},100\%}\right]}{fr_{\text{PHU},100\%} - fr_{\text{PHU},50\%}} \qquad \text{5:2.3.22}
$$

where:

- $p_2$ is the second shape coefficient (dimensionless).
- $fr_{\text{PHU},50\%}$ is the fraction of potential heat units at 50% of maturity (0.5).
- $fr_{P,2}$ is the normal fraction of phosphorus in the biomass at 50% of maturity (dimensionless).
- $fr_{P,3}$ is the normal fraction of phosphorus in the biomass at maturity (dimensionless).
- $fr_{P,1}$ is the normal fraction of phosphorus in the biomass at emergence (dimensionless).
- $fr_{\text{PHU},100\%}$ is the fraction of potential heat units at maturity (1.0).
- $fr_{P,\sim 3}$ is the normal fraction of phosphorus in the biomass near maturity (dimensionless).

In SWAT+, optimal plant phosphorus mass is evaluated against above-ground plant biomass rather than total biomass:

$$
bio_{P,\text{opt}} = fr_P \cdot bio_{\text{ag}} \qquad \text{5:2.3.23}
$$

where:

- $bio_{P,\text{opt}}$ is the optimal mass of phosphorus in the above-ground biomass (kg P/ha).
- $fr_P$ is the optimal fraction of phosphorus in the plant biomass (dimensionless).
- $bio_{\text{ag}}$ is the above-ground plant biomass (kg/ha).

Daily demand is the shortfall from that optimum, multiplied by 1.5 to allow for luxury uptake:

$$
P_{\text{up}} = 1.5\,\left(bio_{P,\text{opt}} - bio_P\right) \qquad \text{5:2.3.24}
$$

where:

- $P_{\text{up}}$ is the plant demand for phosphorus on a given day (kg P/ha).
- $bio_{P,\text{opt}}$ is the optimal mass of phosphorus in the above-ground biomass (kg P/ha).
- $bio_P$ is the actual mass of phosphorus in the above-ground biomass (kg P/ha).

When this demand exceeds 10 kg P/ha, SWAT+ limits it to four times the maturity phosphorus fraction multiplied by the potential growth of the day. Demand is distributed with depth in the same way as [water uptake](../water-uptake-by-plants/README.md):

$$
P_{\text{up},z} = \frac{P_{\text{up}}}{1 - \exp(-\beta_p)}\,\left[1 - \exp\!\left(-\beta_p\,\frac{z}{z_{\text{root}}}\right)\right] \qquad \text{5:2.3.25}
$$

where:

- $P_{\text{up},z}$ is the potential uptake of phosphorus from the surface to depth $z$ (kg P/ha).
- $P_{\text{up}}$ is the plant demand for phosphorus on a given day (kg P/ha).
- $\beta_p$ is the phosphorus uptake distribution parameter (dimensionless).
- $z$ is the depth below the soil surface (mm).
- $z_{\text{root}}$ is the depth of root development in the soil (mm).

The potential uptake of a layer is the difference between the totals at its boundaries:

$$
P_{\text{up},ly} = P_{\text{up},zl} - P_{\text{up},zu} \qquad \text{5:2.3.26}
$$

where:

- $P_{\text{up},ly}$ is the potential uptake of phosphorus from layer $ly$ (kg P/ha).
- $P_{\text{up},zl}$ is the potential uptake from the surface to the lower boundary of the layer (kg P/ha).
- $P_{\text{up},zu}$ is the potential uptake from the surface to the upper boundary of the layer (kg P/ha).

The labile phosphorus available in the layer limits actual uptake:

$$
P_{\text{actualup},ly} = \min\!\left[P_{\text{up},ly} + P_{\text{demand}},\,P_{\text{solution},ly}\right] \qquad \text{5:2.3.27}
$$

where:

- $P_{\text{actualup},ly}$ is the actual uptake of phosphorus from layer $ly$ (kg P/ha).
- $P_{\text{up},ly}$ is the potential uptake of phosphorus from layer $ly$ (kg P/ha).
- $P_{\text{demand}}$ is the demand not met by overlying layers (kg P/ha).
- $P_{\text{solution},ly}$ is the labile phosphorus in layer $ly$ (kg P/ha).

Deeper layers can therefore make up for a shortage of phosphorus near the surface.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 5:2.3.20 Optimal phosphorus fraction | $fr_P = \left(fr_{P,1} - fr_{P,3}\right)\,\left[1 - \frac{fr_{\text{mat}}}{fr_{\text{mat}} + \exp(p_1 - p_2\,fr_{\text{mat}})}\right] + fr_{P,3}$ | **Exact match in `pl_pupd`**, with stand age instead of heat units for perennials |
| 5:2.3.21 First shape coefficient | $p_1 = \ln\!\left[\frac{fr_{\text{PHU},50\%}}{1 - \dfrac{fr_{P,2} - fr_{P,3}}{fr_{P,1} - fr_{P,3}}} - fr_{\text{PHU},50\%}\right] + p_2\,fr_{\text{PHU},50\%}$ | **Exact match in `ascrv`**, called by `plantparm_init` |
| 5:2.3.22 Second shape coefficient | $p_2 = \frac{\ln\!\left[\dfrac{fr_{\text{PHU},50\%}}{1 - \dfrac{fr_{P,2} - fr_{P,3}}{fr_{P,1} - fr_{P,3}}} - fr_{\text{PHU},50\%}\right] - \ln\!\left[\dfrac{fr_{\text{PHU},100\%}}{1 - \dfrac{fr_{P,\sim 3} - fr_{P,3}}{fr_{P,1} - fr_{P,3}}} - fr_{\text{PHU},100\%}\right]}{fr_{\text{PHU},100\%} - fr_{\text{PHU},50\%}}$ | **Exact match in `ascrv`**, called by `plantparm_init` |
| 5:2.3.23 Optimal phosphorus mass | $bio_{P,\text{opt}} = fr_P \cdot bio_{\text{ag}}$ | **Modified in `pl_pupd`**: uses above-ground biomass `ab_gr(ipl)%m`, not total biomass |
| 5:2.3.24 Phosphorus demand | $P_{\text{up}} = 1.5\,\left(bio_{P,\text{opt}} - bio_P\right)$ | **Modified in `pl_pupd` and `pl_biomass_gro`**: the 1.5 multiplier applies to the shortfall only, and the growth limit applies above `10.` kg P/ha |
| 5:2.3.25 Cumulative potential uptake | $P_{\text{up},z} = \frac{P_{\text{up}}}{1 - \exp(-\beta_p)}\,\left[1 - \exp\!\left(-\beta_p\,\frac{z}{z_{\text{root}}}\right)\right]$ | **Modified in `pl_pup`**: root depth is extended to the bottom of the layer it falls in, and demand is scaled by `rto_solp` |
| 5:2.3.26 Potential uptake of a layer | $P_{\text{up},ly} = P_{\text{up},zl} - P_{\text{up},zu}$ | **Implicit in `pl_pup`**: the depth total less uptake so far (`upmx - pplnt(j)`) |
| 5:2.3.27 Supply-limited uptake | $P_{\text{actualup},ly} = \min\!\left[P_{\text{up},ly} + P_{\text{demand}},\,P_{\text{solution},ly}\right]$ | **Exact match in `pl_pup`** |

Phosphorus curve shape coefficients `pup1` and `pup2` (Equations 5:2.3.21–5:2.3.22) are fitted during initialization in [`plantparm_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plantparm_init.f90#L78-L86):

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

Optimal plant P demand `uapd(ipl)` (`1.5 * (up2 - ab_gr%p)`) is evaluated in [`pl_pupd.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_pupd.f90#L51-L64):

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

Before uptake, `pl_biomass_gro` limits phosphorus demand only when it exceeds `10.` kg P/ha, unlike the nitrogen limit, which always applies. It then calls `pl_nup` and `pl_pup` in [`pl_biomass_gro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_biomass_gro.f90#L83-L90):

```fortran
          uno3d(ipl) = Min(4. * pldb(idp)%pltnfr3 * bioday, uno3d(ipl))
          if (uapd(ipl) > 10.) then
            uapd(ipl) = Min(4. * pldb(idp)%pltpfr3 * bioday, uapd(ipl))
          end if
          ! uno3d(ipl) = uno3d(ipl) * rto_no3
          ! uapd(ipl) = uapd(ipl) * rto_solp
          call pl_nup
          call pl_pup
```

Soil labile phosphorus extraction across root-zone layers and organ partitioning (Equations 5:2.3.25–5:2.3.27) execute in [`pl_pup.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_pup.f90#L57-L81):

```fortran
      root_depth = max (10.1, pcom(j)%plg(ipl)%root_dep)
      soil_depth = 0.
      do l = 1, soil(j)%nly
        soil_depth = soil(j)%phys(l)%d
        if (root_depth < soil_depth) then
          root_depth = soil(j)%phys(l)%d
          exit
        end if
      end do

      do l = 1, soil(j)%nly
        soil_depth = soil(j)%phys(l)%d
        if (root_depth < soil_depth) exit
        upmx = uapd(ipl) * rto_solp * (1. - Exp_w(-bsn_prm%p_updis * soil_depth / root_depth)) / uptake%p_norm
        uapl = Min(upmx - pplnt(j), soil1(j)%mp(l)%lab)
        pplnt(j) = pplnt(j) + uapl
        soil1(j)%mp(l)%lab = soil1(j)%mp(l)%lab - uapl
      end do
      if (pplnt(j) < 0.) pplnt(j) = 0.

      pl_mass(j)%tot(ipl)%p = pl_mass(j)%tot(ipl)%p + pplnt(j)
      pl_mass(j)%ab_gr(ipl)%p = pl_mass(j)%ab_gr(ipl)%p + pplnt(j) * (1. - pcom(j)%plg(ipl)%root_frac)
      pl_mass(j)%root(ipl)%p = pl_mass(j)%root(ipl)%p + pplnt(j) * pcom(j)%plg(ipl)%root_frac
      pl_mass_up%p = pplnt(j)
      hnb_d(j)%puptake = hnb_d(j)%puptake + pplnt(j)
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $fr_{P,1}$, $fr_{P,2}$, $fr_{P,3}$ | `pltpfr1`, `pltpfr2`, `pltpfr3` | [frac\_p\_em](../../../../introduction-1/databases/plants.plt/frac_p_em.md), [frac\_p\_50](../../../../introduction-1/databases/plants.plt/frac_p_50.md), [frac\_p\_mat](../../../../introduction-1/databases/plants.plt/frac_p_mat.md) in `plants.plt` |
| $\beta_p$, $1 - \exp(-\beta_p)$ | `bsn_prm%p_updis`, `uptake%p_norm` | [p\_uptake](../../../../introduction-1/basin-1/parameters.bsn/p_uptake.md) in `parameters.bsn` |
| $p_1$, $p_2$ | `plcp(ic)%pup1`, `plcp(ic)%pup2` | Fitted by `ascrv` in `plantparm_init` |
| $fr_{P,\sim 3}$ | `pltpfr3 + .00001` (implicit in `b3`) | Constant offset in `plantparm_init` |
| $fr_{\text{PHU},50\%}$, $fr_{\text{PHU},100\%}$ | `.5`, `1.` | Constants passed to `ascrv` |
| $fr_{\text{mat}}$ | `matur_frac` | `phuacc` or `curyr_mat / mat_yrs` in `pl_pupd` |
| $fr_P$ | `pcom(j)%plm(ipl)%p_fr` | Computed in `pl_pupd` |
| $bio_{\text{ag}}$, $bio_P$, $bio_{P,\text{opt}}$ | `pl_mass(j)%ab_gr(ipl)%m`, `%p`, `up2(ipl)` | Above-ground mass, phosphorus, and optimal phosphorus (kg/ha) |
| $P_{\text{up}}$ (kg P/ha) | `uapd(ipl)` | Set in `pl_pupd`, limited in `pl_biomass_gro` |
| $P_{\text{up},z}$, $P_{\text{up},zl}$, $P_{\text{up},zu}$ (kg P/ha) | `upmx`, `pplnt(j)` | Depth total and uptake so far in `pl_pup` |
| $P_{\text{up},ly}$, $P_{\text{demand}}$ (kg P/ha) | `upmx - pplnt(j)` | Combined, so unmet demand passes to the next layer |
| $P_{\text{actualup},ly}$, $P_{\text{solution},ly}$ (kg P/ha) | `uapl`, `soil1(j)%mp(l)%lab` | Uptake and labile phosphorus in layer `l` |
| $z$, $z_{\text{root}}$ (mm) | `soil_depth`, `root_depth` | Layer bottom depth and adjusted rooting depth in `pl_pup` |

### Changes from SWAT 2009

SWAT+ evaluates optimal P target `up2` against above-ground biomass `ab_gr(ipl)%m` rather than total biomass `tot%m` (`pl_pupd`), uses `curyr_mat / mat_yrs` for perennials, scales `root_depth` to the bottom of the enclosing layer (`pl_pup`), and gates the `4 * pltpfr3 * bioday` cap on `uapd > 10.` (`pl_biomass_gro`).

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §5:2.3.2, Eqs. 5:2.3.19–5:2.3.26 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
