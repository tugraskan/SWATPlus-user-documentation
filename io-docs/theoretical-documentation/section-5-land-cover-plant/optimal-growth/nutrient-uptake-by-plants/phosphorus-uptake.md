# Phosphorus Uptake

Plant phosphorus uptake follows an optimal phosphorus fraction curve that declines from emergence to maturity under ideal growing conditions:

$$fr_P = \left(fr_{P,1} - fr_{P,3}\right)\,\left[1 - \frac{fr_{\text{mat}}}{fr_{\text{mat}} + \exp(p_1 - p_2\,fr_{\text{mat}})}\right] + fr_{P,3} \qquad \text{5:2.3.19}$$

where $fr_P$ is the optimal fraction of phosphorus in plant biomass, $fr_{P,1}$ and $fr_{P,3}$ are normal phosphorus fractions at emergence and maturity, $fr_{\text{mat}}$ is the maturity fraction ($fr_{\text{PHU}}$ for annuals, $yr_{\text{cur}}/yr_{\text{fulldev}}$ for perennials in SWAT+), and $p_1$, $p_2$ are shape coefficients solved from emergence, 50%-maturity ($fr_{P,2}$), and near-maturity ($fr_{P,\sim 3}$ with $fr_{P,\sim 3} - fr_{P,3} = 0.00001$) points:

$$p_1 = \ln\!\left[\frac{fr_{\text{PHU},50\%}}{1 - \dfrac{fr_{P,2} - fr_{P,3}}{fr_{P,1} - fr_{P,3}}} - fr_{\text{PHU},50\%}\right] + p_2\,fr_{\text{PHU},50\%} \qquad \text{5:2.3.20}$$

$$p_2 = \frac{\ln\!\left[\dfrac{fr_{\text{PHU},50\%}}{1 - \dfrac{fr_{P,2} - fr_{P,3}}{fr_{P,1} - fr_{P,3}}} - fr_{\text{PHU},50\%}\right] - \ln\!\left[\dfrac{fr_{\text{PHU},100\%}}{1 - \dfrac{fr_{P,\sim 3} - fr_{P,3}}{fr_{P,1} - fr_{P,3}}} - fr_{\text{PHU},100\%}\right]}{fr_{\text{PHU},100\%} - fr_{\text{PHU},50\%}} \qquad \text{5:2.3.21}$$

In SWAT+, optimal plant phosphorus mass is evaluated against above-ground plant biomass rather than total biomass:

$$bio_{P,\text{opt}} = fr_P \cdot bio \qquad \text{5:2.3.22}$$

Daily phosphorus demand includes a $1.5$ luxury-uptake multiplier and a $4\,fr_{P,3}\,\Delta bio$ cap (applied in SWAT+ when luxury demand exceeds $10\,\text{kg P/ha}$):

$$P_{\text{up}} = 1.5\,\min\!\begin{cases} bio_{P,\text{opt}} - bio_P \\ 4\,fr_{P,3}\,\Delta bio \end{cases} \qquad \text{5:2.3.23}$$

Depth-distributed extraction from root-zone labile phosphorus pools follows the exponential distribution parameter $\beta_p$:

$$P_{\text{up},z} = \frac{P_{\text{up}}}{1 - \exp(-\beta_p)}\,\left[1 - \exp\!\left(-\beta_p\,\frac{z}{z_{\text{root}}}\right)\right] \qquad \text{5:2.3.24}$$

$$P_{\text{up},ly} = P_{\text{up},zl} - P_{\text{up},zu} \qquad \text{5:2.3.25}$$

$$P_{\text{actualup},ly} = \min\!\left[P_{\text{up},ly} + P_{\text{demand}},\,P_{\text{solution},ly}\right] \qquad \text{5:2.3.26}$$

allowing deeper root-zone layers to compensate when surface labile phosphorus is depleted.

### Source Code Implementation

**Classification: Direct implementation (`plantparm_init`, `pl_pupd` uses `ab_gr%m`, and `pl_pup`).**

Phosphorus curve shape coefficients `pup1` and `pup2` (Equations 5:2.3.20–5:2.3.21) are fitted during initialization in [`plantparm_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plantparm_init.f90#L78-L86):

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

Soil labile phosphorus extraction across root-zone layers and organ partitioning (Equations 5:2.3.24–5:2.3.26) execute in [`pl_pup.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_pup.f90#L57-L81):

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

Table 5:2-3: SWAT+ input variables that pertain to plant nutrient uptake.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $fr_{N,1}$, $fr_{N,2}$, $fr_{N,3}$ | `pltnfr1`, `pltnfr2`, `pltnfr3` | [frac\_n\_em](../../../../introduction-1/databases/plants.plt/frac_n_em.md), [frac\_n\_50](../../../../introduction-1/databases/plants.plt/frac_n_50.md), [frac\_n\_mat](../../../../introduction-1/databases/plants.plt/frac_n_mat.md) in `plants.plt` |
| $\beta_n$ | `bsn_prm%n_updis` | [n\_uptake](../../../../introduction-1/basin-1/parameters.bsn/n_uptake.md) in `parameters.bsn` |
| $fr_{P,1}$, $fr_{P,2}$, $fr_{P,3}$ | `pltpfr1`, `pltpfr2`, `pltpfr3` | [frac\_p\_em](../../../../introduction-1/databases/plants.plt/frac_p_em.md), [frac\_p\_50](../../../../introduction-1/databases/plants.plt/frac_p_50.md), [frac\_p\_mat](../../../../introduction-1/databases/plants.plt/frac_p_mat.md) in `plants.plt` |
| $\beta_p$, $1 - \exp(-\beta_p)$ | `bsn_prm%p_updis`, `uptake%p_norm` | [p\_uptake](../../../../introduction-1/basin-1/parameters.bsn/p_uptake.md) in `parameters.bsn` |

### Related literature

Optimal phosphorus dilution curves and luxury uptake follow Neitsch et al. (2011).

### Changes from SWAT 2009

SWAT+ evaluates optimal P target `up2` against above-ground biomass `ab_gr(ipl)%m` rather than total biomass `tot%m` (`pl_pupd`), uses `curyr_mat / mat_yrs` for perennials, scales `root_depth` to the bottom of the enclosing layer (`pl_pup`), and gates the `4 * pltpfr3 * bioday` cap on `uapd > 10.` (`pl_biomass_gro`).
