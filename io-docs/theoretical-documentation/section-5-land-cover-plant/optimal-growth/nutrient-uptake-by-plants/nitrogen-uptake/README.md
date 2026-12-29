# Nitrogen Uptake

Plant nitrogen uptake follows an optimal biomass nitrogen fraction curve that declines monotonically from emergence to maturity under ideal growing conditions:

$$fr_N = \left(fr_{N,1} - fr_{N,3}\right)\,\left[1 - \frac{fr_{\text{mat}}}{fr_{\text{mat}} + \exp(n_1 - n_2\,fr_{\text{mat}})}\right] + fr_{N,3} \qquad \text{5:2.3.1}$$

where $fr_N$ is the optimal mass fraction of nitrogen in plant biomass, $fr_{N,1}$ and $fr_{N,3}$ are the normal biomass nitrogen fractions at emergence and maturity, $fr_{\text{mat}}$ is the fraction of maturity ($fr_{\text{PHU}}$ for annuals, or $yr_{\text{cur}}/yr_{\text{fulldev}}$ for perennials in SWAT+), and $n_1$, $n_2$ are shape coefficients solved from emergence, 50%-maturity ($fr_{N,2}$ at $fr_{\text{mat}} = 0.5$), and near-maturity ($fr_{N,\sim 3}$ at $fr_{\text{mat}} = 1.0$, avoiding singularity) points:

$$n_1 = \ln\!\left[\frac{fr_{\text{PHU},50\%}}{1 - \dfrac{fr_{N,2} - fr_{N,3}}{fr_{N,1} - fr_{N,3}}} - fr_{\text{PHU},50\%}\right] + n_2\,fr_{\text{PHU},50\%} \qquad \text{5:2.3.2}$$

$$n_2 = \frac{\ln\!\left[\dfrac{fr_{\text{PHU},50\%}}{1 - \dfrac{fr_{N,2} - fr_{N,3}}{fr_{N,1} - fr_{N,3}}} - fr_{\text{PHU},50\%}\right] - \ln\!\left[\dfrac{fr_{\text{PHU},100\%}}{1 - \dfrac{fr_{N,\sim 3} - fr_{N,3}}{fr_{N,1} - fr_{N,3}}} - fr_{\text{PHU},100\%}\right]}{fr_{\text{PHU},100\%} - fr_{\text{PHU},50\%}} \qquad \text{5:2.3.3}$$

where SWAT+ sets near-maturity difference $fr_{N,\sim 3} - fr_{N,3} = 0.00001$ (assuming $fr_{N,3}$ drops to $0.75\,fr_{N,3}$ if needed for monotonicity). Optimal nitrogen mass ($\text{kg N/ha}$) and daily demand ($\text{kg N/ha}$) are:

$$bio_{N,\text{opt}} = fr_N \cdot bio \qquad \text{5:2.3.4}$$

$$N_{\text{up}} = \min\!\begin{cases} bio_{N,\text{opt}} - bio_N \\ 4\,fr_{N,3}\,\Delta bio \end{cases} \qquad \text{5:2.3.5}$$

where $bio$ and $\Delta bio$ are total plant biomass and daily potential biomass increment ($\text{kg/ha}$), and $bio_N$ is actual plant nitrogen mass ($\text{kg N/ha}$). Cumulative potential uptake down to soil depth $z$ ($\text{mm}$) and per soil layer $ly$ follow:

$$N_{\text{up},z} = \frac{N_{\text{up}}}{1 - \exp(-\beta_n)}\,\left[1 - \exp\!\left(-\beta_n\,\frac{z}{z_{\text{root}}}\right)\right] \qquad \text{5:2.3.6}$$

$$N_{\text{up},ly} = N_{\text{up},zl} - N_{\text{up},zu} \qquad \text{5:2.3.7}$$

where $\beta_n$ is the nitrogen uptake distribution parameter and $z_{\text{root}}$ is rooting depth ($\text{mm}$). Actual nitrate extracted from layer $ly$ ($\text{kg N/ha}$) equals:

$$N_{\text{actualup},ly} = \min\!\left[N_{\text{up},ly} + N_{\text{demand}},\,NO3_{ly}\right] \qquad \text{5:2.3.8}$$

allowing deeper root-zone layers to compensate when upper layers lack sufficient nitrate (Figure 5:2-4).

![Figure 5:2-4: Depth distribution of nitrogen uptake](../../../../../.gitbook/assets/og4.jpg)

### Source Code Implementation

**Classification: Direct implementation (`plantparm_init`, `pl_nupd`, and `pl_nup`).**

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

Following legume fixation (if `nfix_co > 1.e-6`, the call in [`pl_nup.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_nup.f90#L91-L93)), [`pl_nup.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_nup.f90#L95-L100) adds fixed N to `nplnt(j)`, partitions total N uptake into above-ground and root pools, and logs HRU nutrient balance uptake:

```fortran
      nplnt(j) = nplnt(j) + fixn
      pl_mass(j)%tot(ipl)%n = pl_mass(j)%tot(ipl)%n + nplnt(j)
      pl_mass(j)%ab_gr(ipl)%n = pl_mass(j)%ab_gr(ipl)%n + nplnt(j) * (1. - pcom(j)%plg(ipl)%root_frac)
      pl_mass(j)%root(ipl)%n = pl_mass(j)%root(ipl)%n + nplnt(j) * pcom(j)%plg(ipl)%root_frac
      pl_mass_up%n = nplnt(j)
      hnb_d(j)%nuptake = hnb_d(j)%nuptake + nplnt(j)
```

Table: SWAT+ input variables that pertain to plant nitrogen uptake.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $fr_{N,1}$, $fr_{N,2}$, $fr_{N,3}$ | `pltnfr1`, `pltnfr2`, `pltnfr3` | [frac\_n\_em](../../../../../introduction-1/databases/plants.plt/frac_n_em.md), [frac\_n\_50](../../../../../introduction-1/databases/plants.plt/frac_n_50.md), [frac\_n\_mat](../../../../../introduction-1/databases/plants.plt/frac_n_mat.md) in `plants.plt` |
| $\beta_n$, $1 - \exp(-\beta_n)$ | `bsn_prm%n_updis`, `uptake%n_norm` | [n\_uptake](../../../../../introduction-1/basin-1/parameters.bsn/n_uptake.md) in `parameters.bsn` |
| Optimal & taken plant N ($\text{kg N/ha}$) | `un2(ipl)`, `nplnt(j)` | Computed in `pl_nupd` and `pl_nup` |

### Related literature

Optimal nitrogen dilution curves and depth-distributed uptake follow Neitsch et al. (2011).

### Changes from SWAT 2009

SWAT+ evaluates optimal N fraction from `curyr_mat / mat_yrs` for perennials (`pl_nupd`), scales `root_depth` to the bottom of the enclosing soil layer (`pl_nup`), and partitions taken N between `ab_gr` and `root` pools using `root_frac`.
