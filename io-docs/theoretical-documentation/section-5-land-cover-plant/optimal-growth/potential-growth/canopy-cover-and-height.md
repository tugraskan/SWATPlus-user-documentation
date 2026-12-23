# Canopy Cover and Height

Canopy height and leaf area index (LAI) regulate light interception, aerodynamic canopy resistance, and soil shading through the growing season, as illustrated for Alamo Switchgrass in Figures 5:2-1 and 5:2-2.

![](../../../../.gitbook/assets/og1.jpg)

![](../../../../.gitbook/assets/og2.jpg)

## Optimal Leaf Area Curve and Canopy Height

During early growth, canopy development follows a logistic optimal leaf area curve:

$$fr_{\text{LAImx}} = \frac{fr_{\text{PHU}}}{fr_{\text{PHU}} + \exp(\ell_1 - \ell_2\,fr_{\text{PHU}})} \qquad \text{5:2.1.10}$$

where $fr_{\text{LAImx}}$ is the fraction of maximum leaf area index reached at accumulated heat unit fraction $fr_{\text{PHU}}$, and $\ell_1$, $\ell_2$ are shape coefficients. The accumulated heat unit fraction by day $d$ is:

$$fr_{\text{PHU}} = \frac{\sum_{i=1}^{d} HU_i}{PHU} \qquad \text{5:2.1.11}$$

where $HU_i$ is daily heat units and $PHU$ is potential heat units to maturity. Shape coefficients $\ell_1$ and $\ell_2$ are solved from two user points $(fr_{\text{LAI},1}, fr_{\text{PHU},1})$ and $(fr_{\text{LAI},2}, fr_{\text{PHU},2})$:

$$\ell_1 = \ln\!\left[\frac{fr_{\text{PHU},1}}{fr_{\text{LAI},1}} - fr_{\text{PHU},1}\right] + \ell_2\,fr_{\text{PHU},1} \qquad \text{5:2.1.12}$$

$$\ell_2 = \frac{\ln\!\left[\dfrac{fr_{\text{PHU},1}}{fr_{\text{LAI},1}} - fr_{\text{PHU},1}\right] - \ln\!\left[\dfrac{fr_{\text{PHU},2}}{fr_{\text{LAI},2}} - fr_{\text{PHU},2}\right]}{fr_{\text{PHU},2} - fr_{\text{PHU},1}} \qquad \text{5:2.1.13}$$

Daily canopy height $h_c$ ($\text{m}$) increases with the square root of $fr_{\text{LAImx}}$ from maximum canopy height $h_{c,\text{mx}}$ ($\text{m}$):

$$h_c = h_{c,\text{mx}}\,\sqrt{fr_{\text{LAImx}}} \qquad \text{5:2.1.14}$$

In legacy SWAT 2009, woody tree stands scaled canopy height linearly with stand age $yr_{\text{cur}} / yr_{\text{fulldev}}$:

$$h_c = h_{c,\text{mx}}\,\left(\frac{yr_{\text{cur}}}{yr_{\text{fulldev}}}\right) \qquad \text{5:2.1.15}$$

In SWAT+, perennials and trees evaluate Equation 5:2.1.14 using the perennial heat unit fraction $fr_{\text{PHU,p}}$.

## Leaf Area Expansion

Prior to the senescence threshold ($fr_{\text{PHU}} < fr_{\text{PHU,sen}}$), daily potential LAI added for annuals is:

$$\Delta LAI_i = \left(fr_{\text{LAImx},i} - fr_{\text{LAImx},i-1}\right)\,LAI_{\text{mx}}\,\left(1 - \exp\!\left[5\left(LAI_{i-1} - LAI_{\text{mx}}\right)\right]\right) \qquad \text{5:2.1.16}$$

while in SWAT+ perennials scale maximum seasonal leaf area by stand maturity using an empirical power-law exponent:

$$LAI_{\text{mx,yr}} = LAI_{\text{mx}}\,10^{\,\lambda\,\log_{10}\left(yr_{\text{cur}}/yr_{\text{fulldev}}\right)} \qquad \text{5:2.1.17}$$

replacing the linear age multiplier $(yr_{\text{cur}}/yr_{\text{fulldev}})LAI_{\text{mx}}$ of SWAT 2009 inside Equation 5:2.1.16, with daily LAI updated as:

$$LAI_i = LAI_{i-1} + \Delta LAI_i \qquad \text{5:2.1.18}$$

where $LAI_i$ is current LAI, $LAI_{\text{mx}}$ is potential maximum LAI (Watson, 1947), $yr_{\text{cur}}$ is stand age ($\text{years}$), $yr_{\text{fulldev}}$ is years to maturity, and $\lambda$ is the tree LAI curve exponent. Actual LAI expansion is further scaled by the square root of water stress in SWAT+.

## Leaf Senescence

Once accumulated heat units exceed $fr_{\text{PHU,sen}}$, leaf senescence exceeds leaf growth. For annual crops ($fr_{\text{PHU,sen}} < fr_{\text{PHU}} < 1$), SWAT+ generalizes the SWAT 2009 linear decline (Equations 5:2.1.19–5:2.1.20) with exponent $r_{\text{sen}}$:

$$LAI = LAI_{\text{dphu}}\,\left(\frac{1 - fr_{\text{PHU}}}{1 - fr_{\text{PHU,dphu}}}\right)^{r_{\text{sen}}} \qquad \text{5:2.1.19}$$

where $LAI_{\text{dphu}}$ and $fr_{\text{PHU,dphu}}$ are the LAI and heat unit fraction recorded on the last day of active leaf growth. For temperature-driven perennials, LAI declines linearly over a 15-day senescence window toward $LAI_{\text{min}}$; for moisture-driven perennials, leaf turnover responds exponentially to the long-term $P/PET$ aridity ratio bounded by minimum and maximum monthly leaf turnover periods.

### Source Code Implementation

**Classification: Modified implementation (`pl_leaf_gro` tree exponent & competition bug; `pl_leaf_senes` multi-mode senescence & translocation bug).**

Shape coefficients `leaf1` and `leaf2` (Equations 5:2.1.12–5:2.1.13) are fitted during initialization in [`plantparm_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plantparm_init.f90#L50-L51):

```fortran
          call ascrv(pldb(ic)%laimx1,pldb(ic)%laimx2,pldb(ic)%frgrw1,       &
              pldb(ic)%frgrw2,plcp(ic)%leaf1,plcp(ic)%leaf2)
```

Daily optimal leaf-area fractions (`f`, `f_p`, Equation 5:2.1.10 with `-16.0` underflow clamp) are evaluated in [`pl_leaf_gro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_leaf_gro.f90#L90-L107):

```fortran
          exponent = plcp(idp)%leaf1 - plcp(idp)%leaf2 * pcom(j)%plcur(ipl)%phuacc

          if (exponent < -16.0) exponent = -16.0

          f = pcom(j)%plcur(ipl)%phuacc / (pcom(j)%plcur(ipl)%phuacc + Exp(exponent))
          pcom(j)%plg(ipl)%laimxfr = amin1 (f, pcom(j)%plg(ipl)%laimxfr)    !dormancy and grazing lower phuacc
          ff = f - pcom(j)%plg(ipl)%laimxfr
          pcom(j)%plg(ipl)%laimxfr = f

          exponent = plcp(idp)%leaf1 - plcp(idp)%leaf2 * pcom(j)%plcur(ipl)%phuacc_p  ! fg added to check value

          if (exponent < -16.0) exponent = -16.0                                      ! fg added to check value

          ! f_p = pcom(j)%plcur(ipl)%phuacc_p / (pcom(j)%plcur(ipl)%phuacc_p +            &
          !     Exp(plcp(idp)%leaf1 - plcp(idp)%leaf2 * pcom(j)%plcur(ipl)%phuacc_p))

          f_p = pcom(j)%plcur(ipl)%phuacc_p / (pcom(j)%plcur(ipl)%phuacc_p +            &  ! fg change
              Exp(exponent))
```

Pre-`dlai` age scaling (`laimax`), canopy height (`cht`), `leaf_frac`, water-stressed `deltalai`, and multi-plant shading weights execute in [`pl_leaf_gro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_leaf_gro.f90#L114-L159):

```fortran
          if (pcom(j)%plcur(ipl)%phuacc < pldb(idp)%dlai) then
            laimax = 0.
            deltalai = 0.
            if (pldb(idp)%typ == "perennial") then
              if (pcom(j)%plcur(ipl)%curyr_mat < 1) pcom(j)%plcur(ipl)%curyr_mat = 1
              rto_lin = float(pcom(j)%plcur(ipl)%curyr_mat) / float(pldb(idp)%mat_yrs)
              rto = alog10 (rto_lin)
              lai_exp = rto * pldb(idp)%laixco_tree
              laimax = pcom(j)%plcur(ipl)%lai_pot * 10. ** lai_exp
              laimax = Min (laimax, pcom(j)%plcur(ipl)%lai_pot)
            else
              laimax = pcom(j)%plcur(ipl)%lai_pot
            end if

            !! calculate new canopy height
            if (pldb(idp)%typ == "perennial") then
              pcom(j)%plg(ipl)%cht = pldb(idp)%chtmx * Sqrt(f_p)
            else
              pcom(j)%plg(ipl)%cht = pldb(idp)%chtmx * Sqrt(f)
            end if

            !! calculate fraction of above ground tree biomass that is leaf
            if (pldb(idp)%typ == "perennial") then
              pcom(j)%plg(ipl)%leaf_frac = 0.03     !!***needs to be a plants.plt parameter
            end if

            if (pcom(j)%plg(ipl)%lai > laimax) pcom(j)%plg(ipl)%lai = laimax
            !! only apply water stress to lai
            deltalai = ff * laimax * (1.0 - Exp(5.0 * (pcom(j)%plg(ipl)%lai - laimax))) * Sqrt(pcom(j)%plstr(ipl)%strsw)
            !! adjust lai increment for plant competition
            sumlaiht = 0.
            do jpl = 1, pcom(j)%npl
              sumlaiht = sumlaiht + pcom(j)%plg(ipl)%lai * pcom(j)%plg(jpl)%cht
            end do
            if (sumlaiht > 1.e-6) then
              rto = (pcom(j)%plg(ipl)%lai * pcom(j)%plg(ipl)%cht) / sumlaiht
            else
              rto = 1.
            end if
            deltalai = deltalai * rto
            pcom(j)%plg(ipl)%lai = pcom(j)%plg(ipl)%lai + deltalai

            if (pcom(j)%plg(ipl)%lai > laimax) pcom(j)%plg(ipl)%lai = laimax
            pcom(j)%plg(ipl)%olai = pcom(j)%plg(ipl)%lai
            pcom(j)%plg(ipl)%dphu = pcom(j)%plcur(ipl)%phuacc
          end if    ! phu < dlai
```

Post-`dlai` annual leaf senescence and temperature-driven perennial leaf drop execute in [`pl_leaf_senes.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_leaf_senes.f90#L34-L84):

```fortran
      if (pldb(idp)%typ == "warm_annual" .or. pldb(idp)%typ == "cold_annual" .or.  &
             pldb(idp)%typ == "warm_annual_tuber" .or. pldb(idp)%typ == "cold_annual_tuber") then
        if (pcom(j)%plcur(ipl)%phuacc > pldb(idp)%dlai .and. pcom(j)%plcur(ipl)%phuacc < 1.) then
          lai_init = pcom(j)%plg(ipl)%lai
          rto = (1. - pcom(j)%plcur(ipl)%phuacc) / (1. - pcom(j)%plg(ipl)%dphu)
          pcom(j)%plg(ipl)%lai = pcom(j)%plg(ipl)%olai * rto ** pldb(idp)%dlai_rate
        end if
      end if

      !! lai decline for temperature based perennials
      if (pldb(idp)%typ == "perennial" .and. pldb(idp)%trig == "temp_gro") then
        if (pcom(j)%plcur(ipl)%phuacc > pldb(idp)%dlai .and. pcom(j)%plg(ipl)%d_senes < 15.) then
          iob = hru(j)%obj_no
          iwst = ob(iob)%wst
          lai_init = pcom(j)%plg(ipl)%lai
          !! use 15 day senescence period
          pcom(j)%plg(ipl)%d_senes = pcom(j)%plg(ipl)%d_senes + 1.
          rto = 1. - (pcom(j)%plg(ipl)%d_senes / 15.)     !! assume 15 day senescence and leaf drop
          pcom(j)%plg(ipl)%lai = (pcom(j)%plg(ipl)%olai - pldb(idp)%alai_min) * rto + pldb(idp)%alai_min
          pcom(j)%plg(ipl)%lai = max (pcom(j)%plg(ipl)%lai, pldb(idp)%alai_min)
          !! logistic decline rate - Strauch and Volk
          !pcom(j)%plg(ipl)%lai = (pcom(j)%plg(ipl)%olai - pldb(idp)%alai_min) /   &
          !      (1. + Exp((rto - .5) * (-12))) + pldb(idp)%alai_min

          !! compute leaf biomass drop
          if (lai_init > 0.05) then
            lai_drop = (lai_init - pcom(j)%plg(ipl)%lai) / lai_init
          else
            lai_drop = 0.
          end if
          lai_drop = max (0., lai_drop)
          lai_drop = amin1 (1., lai_drop)

          !! compute leaf biomass drop
          leaf_drop%m = lai_drop * pl_mass(j)%leaf(ipl)%m
          leaf_drop%c = pcom(j)%plcur(ipl)%leaf_tov * pl_mass(j)%leaf(ipl)%c

          !! 60% of leaf drop n and p are translocated to stem (woody biomass)
          pl_mass(j)%stem(ipl)%n = pl_mass(j)%stem(ipl)%n + 0.6 * pl_mass(j)%leaf(ipl)%n
          pl_mass(j)%stem(ipl)%p = pl_mass(j)%stem(ipl)%p + 0.6 * pl_mass(j)%leaf(ipl)%p
          pl_mass(j)%leaf(ipl)%n = 0.4 * pl_mass(j)%leaf(ipl)%n
          pl_mass(j)%leaf(ipl)%p = 0.4 * pl_mass(j)%leaf(ipl)%p

          !! drop remaining fraction of leaf n and p to residue pool
          leaf_drop%n = pl_mass(j)%leaf(ipl)%n * leaf_drop%m / pl_mass(j)%leaf(ipl)%m
          leaf_drop%n = max (0., leaf_drop%n)
          leaf_drop%p = pl_mass(j)%leaf(ipl)%p * leaf_drop%m / pl_mass(j)%leaf(ipl)%m
          leaf_drop%p = max (0., leaf_drop%p)

        end if
      end if
```

Moisture-driven perennial leaf turnover (`trig == "moisture_gro"`) and surface residue/carbon pool updates execute in [`pl_leaf_senes.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_leaf_senes.f90#L87-L141):

```fortran
      if (pldb(idp)%typ == "perennial" .and. pldb(idp)%trig == "moisture_gro") then
        iob = hru(j)%obj_no
        iwst = ob(iob)%wst
        iwgn = wst(iwst)%wco%wgn
        !! linear lai decline based on soil moisture (max loss at p/pet=0.1, min loss at p/pet=0.5)
        ppet = wgn_pms(iwgn)%precip_sum / wgn_pms(iwgn)%pet_sum
        if (ppet < 0.5) then
          coef = 1. ! / .36
          exp_co = -10. * ppet + 6.
          leaf_tov_mon = coef * exp (-exp_co) * (pldb(idp)%leaf_tov_min - pldb(idp)%leaf_tov_max) + pldb(idp)%leaf_tov_max
          !leaf_tov_mon = pldb(idp)%leaf_tov_min - (0.5 - ppet) * (pldb(idp)%leaf_tov_min - pldb(idp)%leaf_tov_max) / 0.4
        else
          leaf_tov_mon = pldb(idp)%leaf_tov_min
        end if
        leaf_tov_mon = amin1 (leaf_tov_mon, pldb(idp)%leaf_tov_min)
        leaf_tov_mon = max (leaf_tov_mon, pldb(idp)%leaf_tov_max)
        !! daily turnover - from monthly turnover rate
        pcom(j)%plcur(ipl)%leaf_tov = (1. / (30. * leaf_tov_mon))

        !! assume an lai-biomass relationship - linear with slope = 0.0002 LAI/leaf biomass(kg/ha) ***should be plant parm in plants.plt
        pcom(j)%plg(ipl)%lai = pcom(j)%plg(ipl)%lai - pcom(j)%plcur(ipl)%leaf_tov
        pcom(j)%plg(ipl)%lai = max (pcom(j)%plg(ipl)%lai, pldb(idp)%alai_min)

        !! compute leaf biomass drop
        leaf_drop%m = pcom(j)%plcur(ipl)%leaf_tov * pl_mass(j)%leaf(ipl)%m
        leaf_drop%c = pcom(j)%plcur(ipl)%leaf_tov * pl_mass(j)%leaf(ipl)%c

        !! 60% of leaf drop n and p are translocated to stem (woody biomass)
        pl_mass(j)%stem(ipl)%n = pl_mass(j)%stem(ipl)%n + 0.6 * pl_mass(j)%leaf(ipl)%n
        pl_mass(j)%stem(ipl)%p = pl_mass(j)%stem(ipl)%p + 0.6 * pl_mass(j)%leaf(ipl)%p
        pl_mass(j)%leaf(ipl)%n = 0.4 * pl_mass(j)%leaf(ipl)%n
        pl_mass(j)%leaf(ipl)%p = 0.4 * pl_mass(j)%leaf(ipl)%p

        !! drop remaining fraction of leaf n and p to residue pool
        leaf_drop%n = pl_mass(j)%leaf(ipl)%n * leaf_drop%m / pl_mass(j)%leaf(ipl)%m
        leaf_drop%n = max (0., leaf_drop%n)
        leaf_drop%p = pl_mass(j)%leaf(ipl)%p * leaf_drop%m / pl_mass(j)%leaf(ipl)%m
        leaf_drop%p = max (0., leaf_drop%p)

      end if

      !! update plant and residue masses
      if (leaf_drop%m > 0.) then
        !! update individual plant masses
        pl_mass(j)%leaf(ipl) = pl_mass(j)%leaf(ipl) - leaf_drop
        pl_mass(j)%tot(ipl) = pl_mass(j)%tot(ipl) - leaf_drop
        pl_mass(j)%ab_gr(ipl) = pl_mass(j)%ab_gr(ipl) - leaf_drop

        !! Add leaf drop to surface soil residue
        pl_mass(j)%abg_rsd(ipl) = pl_mass(j)%abg_rsd(ipl) + leaf_drop
        pl_mass(j)%abg_rsd_tot = pl_mass(j)%abg_rsd_tot + leaf_drop

        hrc_d(j)%plant_surf_c = hrc_d(j)%plant_surf_c + leaf_drop%c
        hpc_d(j)%drop_c = hpc_d(j)%drop_c + leaf_drop%c
      end if
```

By source reading, three implementation defects appear across `pl_leaf_gro` and `pl_leaf_senes`:

- `pl_leaf_gro` (`#L137`, `#L146`) hardcodes `leaf_frac = 0.03` for all perennials instead of reading `lmf_mat`, and sums `pcom(j)%plg(ipl)%lai * pcom(j)%plg(jpl)%cht` (using loop invariant `ipl` rather than `jpl` for `%lai`).
- Temperature-driven perennial senescence in `pl_leaf_senes` (`#L69`) evaluates `leaf_drop%c = pcom(j)%plcur(ipl)%leaf_tov * pl_mass(j)%leaf(ipl)%c` where `leaf_tov` stays `0.` under `temp_gro` (`leaf_drop%m` uses `lai_drop`).
- Both perennial senescence paths (`#L72-L75` and `#L115-L118`) translocate `0.6` of the entire remaining `pl_mass(j)%leaf(ipl)%n` and `%p` pools into `stem` on every senescence day rather than `0.6` of the dropped fraction.

Table: SWAT+ input variables that pertain to canopy cover and height.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $fr_{\text{PHU},1}$, $fr_{\text{PHU},2}$ | `pldb(idp)%frgrw1`, `pldb(idp)%frgrw2` | Development fractions in [plants.plt](../../../../introduction-1/databases/plants.plt/README.md) |
| $fr_{\text{LAI},1}$, $fr_{\text{LAI},2}$ | `pldb(idp)%laimx1`, `pldb(idp)%laimx2` | [frac\_la1](../../../../introduction-1/databases/plants.plt/frac_la1.md), [frac\_lai2](../../../../introduction-1/databases/plants.plt/frac_lai2.md) in `plants.plt` |
| $h_{c,\text{mx}}$ (m), $LAI_{\text{mx}}$ | `pldb(idp)%chtmx`, `pldb(idp)%blai` | Canopy height and max LAI in [plants.plt](../../../../introduction-1/databases/plants.plt/README.md) |
| $LAI_{\text{min}}$, leaf turnover bounds (mo) | `pldb(idp)%alai_min`, `%leaf_tov_min`, `%leaf_tov_max` | [lai\_min](../../../../introduction-1/databases/plants.plt/lai_min.md), [leaf\_tov\_min](../../../../introduction-1/databases/plants.plt/leaf_tov_min.md), [leaf\_tov\_max](../../../../introduction-1/databases/plants.plt/leaf_tov_max.md) in `plants.plt` |
| Mature leaf fraction, years to maturity | `pldb(idp)%lmf_mat`, `pldb(idp)%mat_yrs` | [lmf\_mat](../../../../introduction-1/databases/plants.plt/lmf_mat.md), [yrs\_mat](../../../../introduction-1/databases/plants.plt/yrs_mat.md) in `plants.plt` |

### Related literature

Leaf area index definition and optimal canopy development curves follow Watson (1947) and Neitsch et al. (2011).

### Changes from SWAT 2009

- Computes canopy height via `chtmx * sqrt(f_p)` for perennials (`5:2.1.14`–`5:2.1.15` unified), scales `deltalai` by `sqrt(strsw)` and `laimax` by `10 ** (log10(curyr_mat/mat_yrs) * laixco_tree)`, and clamps `leaf1 - leaf2 * phuacc >= -16.0`.
- Generalizes annual senescence with `rto ** dlai_rate` and introduces 15-day (`temp_gro`) and aridity-driven (`moisture_gro`) perennial leaf drop into surface residue and carbon balance pools.
