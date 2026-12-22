# Nitrogen Uptake

Plant nitrogen uptake follows an optimal biomass nitrogen fraction curve that declines monotonically from emergence to maturity under ideal growing conditions:

$$
fr_N = \left(fr_{N,1} - fr_{N,3}\right)\,\left[1 - \frac{fr_{\text{mat}}}{fr_{\text{mat}} + \exp(n_1 - n_2\,fr_{\text{mat}})}\right] + fr_{N,3} \qquad \text{5:2.3.1}
$$

where:

- $fr_N$ is the optimal fraction of nitrogen in the plant biomass (dimensionless).
- $fr_{N,1}$ is the normal fraction of nitrogen in the biomass at emergence (dimensionless).
- $fr_{N,3}$ is the normal fraction of nitrogen in the biomass at maturity (dimensionless).
- $fr_{\text{mat}}$ is the fraction of maturity: $fr_{\text{PHU}}$ for annuals and $yr_{\text{cur}}/yr_{\text{fulldev}}$ for perennials (dimensionless).
- $n_1$ is the first shape coefficient (dimensionless).
- $n_2$ is the second shape coefficient (dimensionless).

The shape coefficients are solved from the nitrogen fractions at emergence, at 50% of maturity, and near maturity:

$$
n_1 = \ln\!\left[\frac{fr_{\text{PHU},50\%}}{1 - \dfrac{fr_{N,2} - fr_{N,3}}{fr_{N,1} - fr_{N,3}}} - fr_{\text{PHU},50\%}\right] + n_2\,fr_{\text{PHU},50\%} \qquad \text{5:2.3.2}
$$

where:

- $n_1$ is the first shape coefficient (dimensionless).
- $fr_{\text{PHU},50\%}$ is the fraction of potential heat units at 50% of maturity (0.5).
- $fr_{N,2}$ is the normal fraction of nitrogen in the biomass at 50% of maturity (dimensionless).
- $fr_{N,3}$ is the normal fraction of nitrogen in the biomass at maturity (dimensionless).
- $fr_{N,1}$ is the normal fraction of nitrogen in the biomass at emergence (dimensionless).
- $n_2$ is the second shape coefficient (dimensionless).

$$
n_2 = \frac{\ln\!\left[\dfrac{fr_{\text{PHU},50\%}}{1 - \dfrac{fr_{N,2} - fr_{N,3}}{fr_{N,1} - fr_{N,3}}} - fr_{\text{PHU},50\%}\right] - \ln\!\left[\dfrac{fr_{\text{PHU},100\%}}{1 - \dfrac{fr_{N,\sim 3} - fr_{N,3}}{fr_{N,1} - fr_{N,3}}} - fr_{\text{PHU},100\%}\right]}{fr_{\text{PHU},100\%} - fr_{\text{PHU},50\%}} \qquad \text{5:2.3.3}
$$

where:

- $n_2$ is the second shape coefficient (dimensionless).
- $fr_{\text{PHU},50\%}$ is the fraction of potential heat units at 50% of maturity (0.5).
- $fr_{N,2}$ is the normal fraction of nitrogen in the biomass at 50% of maturity (dimensionless).
- $fr_{N,3}$ is the normal fraction of nitrogen in the biomass at maturity (dimensionless).
- $fr_{N,1}$ is the normal fraction of nitrogen in the biomass at emergence (dimensionless).
- $fr_{\text{PHU},100\%}$ is the fraction of potential heat units at maturity (1.0).
- $fr_{N,\sim 3}$ is the normal fraction of nitrogen in the biomass near maturity (dimensionless).

The near-maturity fraction is set just above the maturity fraction, by 0.00001, so that the logarithm stays defined. The optimal mass of nitrogen in the plant follows from the biomass:

$$
bio_{N,\text{opt}} = fr_N \cdot bio \qquad \text{5:2.3.4}
$$

where:

- $bio_{N,\text{opt}}$ is the optimal mass of nitrogen in the plant (kg N/ha).
- $fr_N$ is the optimal fraction of nitrogen in the plant biomass (dimensionless).
- $bio$ and $\Delta bio$ are total plant biomass and daily potential biomass increment ($\text{kg/ha}$).

Daily demand is the shortfall from that optimum, limited by the growth of the day:

$$
N_{\text{up}} = \min\!\begin{cases} bio_{N,\text{opt}} - bio_N \\ 4\,fr_{N,3}\,\Delta bio \end{cases} \qquad \text{5:2.3.5}
$$

where:

- $N_{\text{up}}$ is the plant demand for nitrogen on a given day (kg N/ha).
- $bio_{N,\text{opt}}$ is the optimal mass of nitrogen in the plant (kg N/ha).
- $bio_N$ is the actual mass of nitrogen in the plant (kg N/ha).
- $fr_{N,3}$ is the normal fraction of nitrogen in the biomass at maturity (dimensionless).
- $bio$ and $\Delta bio$ are total plant biomass and daily potential biomass increment ($\text{kg/ha}$).

Demand is distributed with depth in the same way as [water uptake](../../water-uptake-by-plants/README.md):

$$
N_{\text{up},z} = \frac{N_{\text{up}}}{1 - \exp(-\beta_n)}\,\left[1 - \exp\!\left(-\beta_n\,\frac{z}{z_{\text{root}}}\right)\right] \qquad \text{5:2.3.6}
$$

where:

- $N_{\text{up},z}$ is the potential uptake of nitrogen from the surface to depth $z$ (kg N/ha).
- $N_{\text{up}}$ is the plant demand for nitrogen on a given day (kg N/ha).
- $\beta_n$ is the nitrogen uptake distribution parameter (dimensionless).
- $z$ is the depth below the soil surface (mm).
- $z_{\text{root}}$ is rooting depth ($\text{mm}$).

The potential uptake of a layer is the difference between the totals at its boundaries:

$$
N_{\text{up},ly} = N_{\text{up},zl} - N_{\text{up},zu} \qquad \text{5:2.3.7}
$$

where:

- $N_{\text{up},ly}$ is the potential uptake of nitrogen from layer $ly$ (kg N/ha).
- $N_{\text{up},zl}$ is the potential uptake from the surface to the lower boundary of the layer (kg N/ha).
- $N_{\text{up},zu}$ is the potential uptake from the surface to the upper boundary of the layer (kg N/ha).

The nitrate available in the layer limits actual uptake:

$$
N_{\text{actualup},ly} = \min\!\left[N_{\text{up},ly} + N_{\text{demand}},\,NO3_{ly}\right] \qquad \text{5:2.3.8}
$$

where:

- $N_{\text{actualup},ly}$ is the actual uptake of nitrogen from layer $ly$ (kg N/ha).
- $N_{\text{up},ly}$ is the potential uptake of nitrogen from layer $ly$ (kg N/ha).
- $N_{\text{demand}}$ is the demand not met by overlying layers (kg N/ha).
- $NO3_{ly}$ is the nitrate in layer $ly$ (kg N/ha).

Deeper layers can therefore make up for a shortage of nitrate near the surface (Figure 5:2-4).

![Figure 5:2-4: Depth distribution of nitrogen uptake](../../../../../.gitbook/assets/og4.jpg)

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 5:2.3.1 Optimal nitrogen fraction | $fr_N = \left(fr_{N,1} - fr_{N,3}\right)\,\left[1 - \frac{fr_{\text{mat}}}{fr_{\text{mat}} + \exp(n_1 - n_2\,fr_{\text{mat}})}\right] + fr_{N,3}$ | **Exact match in `pl_nupd`**, with stand age instead of heat units for perennials |
| 5:2.3.2 First shape coefficient | $n_1 = \ln\!\left[\frac{fr_{\text{PHU},50\%}}{1 - \dfrac{fr_{N,2} - fr_{N,3}}{fr_{N,1} - fr_{N,3}}} - fr_{\text{PHU},50\%}\right] + n_2\,fr_{\text{PHU},50\%}$ | **Exact match in `ascrv`**, called by `plantparm_init` |
| 5:2.3.3 Second shape coefficient | $n_2 = \frac{\ln\!\left[\dfrac{fr_{\text{PHU},50\%}}{1 - \dfrac{fr_{N,2} - fr_{N,3}}{fr_{N,1} - fr_{N,3}}} - fr_{\text{PHU},50\%}\right] - \ln\!\left[\dfrac{fr_{\text{PHU},100\%}}{1 - \dfrac{fr_{N,\sim 3} - fr_{N,3}}{fr_{N,1} - fr_{N,3}}} - fr_{\text{PHU},100\%}\right]}{fr_{\text{PHU},100\%} - fr_{\text{PHU},50\%}}$ | **Exact match in `ascrv`**, called by `plantparm_init` |
| 5:2.3.4 Optimal nitrogen mass | $bio_{N,\text{opt}} = fr_N \cdot bio$ | **Exact match in `pl_nupd`**; never less than the nitrogen already in the plant |
| 5:2.3.5 Nitrogen demand | Smaller of $bio_{N,\text{opt}} - bio_N$ and $4\,fr_{N,3}\,\Delta bio$ | **Exact match in `pl_nupd` and `pl_biomass_gro`**, applied in two steps |
| 5:2.3.6 Cumulative potential uptake | $N_{\text{up},z} = \frac{N_{\text{up}}}{1 - \exp(-\beta_n)}\,\left[1 - \exp\!\left(-\beta_n\,\frac{z}{z_{\text{root}}}\right)\right]$ | **Modified in `pl_nup`**: root depth is extended to the bottom of the layer it falls in, and demand is scaled by `rto_no3` |
| 5:2.3.7 Potential uptake of a layer | $N_{\text{up},ly} = N_{\text{up},zl} - N_{\text{up},zu}$ | **Implicit in `pl_nup`**: the depth total less uptake so far (`unmx - nplnt(j)`) |
| 5:2.3.8 Supply-limited uptake | $N_{\text{actualup},ly} = \min\!\left[N_{\text{up},ly} + N_{\text{demand}},\,NO3_{ly}\right]$ | **Exact match in `pl_nup`** |

Nitrogen uptake shape parameters `nup1` and `nup2` (Equations 5:2.3.2–5:2.3.3) are fitted during initialization in [`plantparm_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plantparm_init.f90#L66-L74):

```fortran
          if (pldb(ic)%pltnfr1 - pldb(ic)%pltnfr2 < .0001)                  &
                         pldb(ic)%pltnfr2 = pldb(ic)%pltnfr1 - .0001
          if (pldb(ic)%pltnfr2 - pldb(ic)%pltnfr3 < .0001)                  &
                         pldb(ic)%pltnfr3 = .75 * pldb(ic)%pltnfr3
          b1 = pldb(ic)%pltnfr1 - pldb(ic)%pltnfr3   !!normalize N fractions
          b2 = 1. - (pldb(ic)%pltnfr2 - pldb(ic)%pltnfr3) / b1
          b3 = 1. - .00001 / b1
!!        determine shape parameters for plant nitrogen uptake equation
          call ascrv(b2, b3, 0.5, 1.0, plcp(ic)%nup1, plcp(ic)%nup2)
```

Optimal plant N mass `un2(ipl)` and demand `uno3d(ipl)` (Equations 5:2.3.1 and 5:2.3.4) are calculated in [`pl_nupd.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_nupd.f90#L46-L58) using `curyr_mat / mat_yrs` for perennials and `phuacc` for annuals:

```fortran
      if (pldb(idp)%typ == "perennial") then
        matur_frac = float(pcom(j)%plcur(ipl)%curyr_mat) / float(pldb(idp)%mat_yrs)
      else  !annuals
        matur_frac = pcom(j)%plcur(ipl)%phuacc
      end if

      pcom(j)%plm(ipl)%n_fr = (pldb(idp)%pltnfr1 - pldb(idp)%pltnfr3) *             &
          (1. - matur_frac / (matur_frac + Exp(plcp(idp)%nup1 - plcp(idp)%nup2 *    &
          matur_frac))) + pldb(idp)%pltnfr3

      un2(ipl) = pcom(j)%plm(ipl)%n_fr * pl_mass(j)%tot(ipl)%m
      if (un2(ipl) < pl_mass(j)%tot(ipl)%n) un2(ipl) = pl_mass(j)%tot(ipl)%n
      uno3d(ipl) = un2(ipl) - pl_mass(j)%tot(ipl)%n
```

Before uptake, `pl_biomass_gro` applies the growth limit of Equation 5:2.3.5, which prevents a demand spike after harvest. It then calls `pl_nup` and `pl_pup` in [`pl_biomass_gro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_biomass_gro.f90#L83-L90):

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

Depth-distributed soil nitrate extraction (Equations 5:2.3.6–5:2.3.8) executes in [`pl_nup.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_nup.f90#L68-L88):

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
        unmx = uno3d(ipl) * rto_no3 * (1. - Exp(-bsn_prm%n_updis * soil_depth / root_depth)) / uptake%n_norm
        uno3l = Min(unmx - nplnt(j), soil1(j)%mn(l)%no3)
        !uno3l = Min(unmx, soil1(j)%mn(l)%no3)
        nplnt(j) = nplnt(j) + uno3l
        soil1(j)%mn(l)%no3 = soil1(j)%mn(l)%no3 - uno3l
        ! print*, "in pl_nup.f90", l, soil1(j)%mn(l)%no3, uno3l
      end do
      if (nplnt(j) < 0.) nplnt(j) = 0.
```

Following legume fixation (if `nfix_co > 1.e-6`, lines 91–93 owned in [Section 3 Fixation](../../../../section-3-nutrients-pesticides/chapter-3-1-nitrogen/3-1.6-fixation.md)), [`pl_nup.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_nup.f90#L95-L100) adds fixed N to `nplnt(j)`, partitions total N uptake into above-ground and root pools, and logs HRU nutrient balance uptake:

```fortran
      nplnt(j) = nplnt(j) + fixn
      pl_mass(j)%tot(ipl)%n = pl_mass(j)%tot(ipl)%n + nplnt(j)
      pl_mass(j)%ab_gr(ipl)%n = pl_mass(j)%ab_gr(ipl)%n + nplnt(j) * (1. - pcom(j)%plg(ipl)%root_frac)
      pl_mass(j)%root(ipl)%n = pl_mass(j)%root(ipl)%n + nplnt(j) * pcom(j)%plg(ipl)%root_frac
      pl_mass_up%n = nplnt(j)
      hnb_d(j)%nuptake = hnb_d(j)%nuptake + nplnt(j)
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $fr_{N,1}$, $fr_{N,2}$, $fr_{N,3}$ | `pltnfr1`, `pltnfr2`, `pltnfr3` | [frac\_n\_em](../../../../../introduction-1/databases/plants.plt/frac_n_em.md), [frac\_n\_50](../../../../../introduction-1/databases/plants.plt/frac_n_50.md), [frac\_n\_mat](../../../../../introduction-1/databases/plants.plt/frac_n_mat.md) in `plants.plt` |
| $\beta_n$, $1 - \exp(-\beta_n)$ | `bsn_prm%n_updis`, `uptake%n_norm` | [n\_uptake](../../../../../introduction-1/basin-1/parameters.bsn/n_uptake.md) in `parameters.bsn` |
| $n_1$, $n_2$ | `plcp(ic)%nup1`, `plcp(ic)%nup2` | Fitted by `ascrv` in `plantparm_init` |
| $fr_{N,\sim 3}$ | `pltnfr3 + .00001` (implicit in `b3`) | Constant offset in `plantparm_init` |
| $fr_{\text{PHU},50\%}$, $fr_{\text{PHU},100\%}$ | `0.5`, `1.0` | Constants passed to `ascrv` |
| $fr_{\text{mat}}$ | `matur_frac` | `phuacc` or `curyr_mat / mat_yrs` in `pl_nupd` |
| $fr_N$ | `pcom(j)%plm(ipl)%n_fr` | Computed in `pl_nupd` |
| $bio$, $bio_N$, $bio_{N,\text{opt}}$ | `pl_mass(j)%tot(ipl)%m`, `%n`, `un2(ipl)` | Whole-plant mass, nitrogen, and optimal nitrogen (kg/ha) |
| $\Delta bio$ (kg/ha) | `bioday` | See [Biomass Production](../../potential-growth/biomass-production/README.md) |
| $N_{\text{up}}$ (kg N/ha) | `uno3d(ipl)` | Set in `pl_nupd`, limited in `pl_biomass_gro` |
| $N_{\text{up},z}$, $N_{\text{up},zl}$, $N_{\text{up},zu}$ (kg N/ha) | `unmx`, `nplnt(j)` | Depth total and uptake so far in `pl_nup` |
| $N_{\text{up},ly}$, $N_{\text{demand}}$ (kg N/ha) | `unmx - nplnt(j)` | Combined, so unmet demand passes to the next layer |
| $N_{\text{actualup},ly}$, $NO3_{ly}$ (kg N/ha) | `uno3l`, `soil1(j)%mn(l)%no3` | Uptake and nitrate in layer `l` |
| $z$, $z_{\text{root}}$ (mm) | `soil_depth`, `root_depth` | Layer bottom depth and adjusted rooting depth in `pl_nup` |

### Changes from SWAT 2009

SWAT+ evaluates optimal N fraction from `curyr_mat / mat_yrs` for perennials (`pl_nupd`), scales `root_depth` to the bottom of the enclosing soil layer (`pl_nup`), and partitions taken N between `ab_gr` and `root` pools using `root_frac`.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §5:2.3.1, Eqs. 5:2.3.1–5:2.3.8 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
