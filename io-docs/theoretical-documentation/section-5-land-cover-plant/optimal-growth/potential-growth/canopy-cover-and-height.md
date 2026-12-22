# Canopy Cover and Height

Canopy height and leaf area index (LAI) regulate light interception, aerodynamic canopy resistance, and soil shading through the growing season, as illustrated for Alamo Switchgrass in Figures 5:2-1 and 5:2-2.

![](../../../../.gitbook/assets/og1.jpg)

![](../../../../.gitbook/assets/og2.jpg)

### Optimal Leaf Area Curve and Canopy Height

During early growth, canopy development follows a logistic optimal leaf area curve:

$$
fr_{\text{LAImx}} = \frac{fr_{\text{PHU}}}{fr_{\text{PHU}} + \exp(\ell_1 - \ell_2\,fr_{\text{PHU}})} \qquad \text{5:2.1.10}
$$

where:

- $fr_{\text{LAImx}}$ is the fraction of the maximum leaf area index reached at a given fraction of potential heat units (dimensionless).
- $fr_{\text{PHU}}$ is the fraction of potential heat units accumulated by the plant on a given day (dimensionless).
- $\ell_1$ is the first shape coefficient (dimensionless).
- $\ell_2$ is the second shape coefficient (dimensionless).

The accumulated heat unit fraction by day $d$ is:

$$
fr_{\text{PHU}} = \frac{\sum_{i=1}^{d} HU_i}{PHU} \qquad \text{5:2.1.11}
$$

where:

- $fr_{\text{PHU}}$ is the fraction of potential heat units accumulated by the plant on a given day (dimensionless).
- $HU_i$ is the number of heat units accumulated on day $i$ (heat units).
- $PHU$ is the potential heat units to maturity (heat units).

The shape coefficients are solved from two known points on the curve:

$$
\ell_1 = \ln\!\left[\frac{fr_{\text{PHU},1}}{fr_{\text{LAI},1}} - fr_{\text{PHU},1}\right] + \ell_2\,fr_{\text{PHU},1} \qquad \text{5:2.1.12}
$$

where:

- $\ell_1$ is the first shape coefficient (dimensionless).
- $fr_{\text{PHU},1}$ is the heat unit fraction at the first point on the curve (dimensionless).
- $fr_{\text{LAI},1}$ is the fraction of maximum leaf area index at the first point (dimensionless).
- $\ell_2$ is the second shape coefficient (dimensionless).

$$
\ell_2 = \frac{\ln\!\left[\dfrac{fr_{\text{PHU},1}}{fr_{\text{LAI},1}} - fr_{\text{PHU},1}\right] - \ln\!\left[\dfrac{fr_{\text{PHU},2}}{fr_{\text{LAI},2}} - fr_{\text{PHU},2}\right]}{fr_{\text{PHU},2} - fr_{\text{PHU},1}} \qquad \text{5:2.1.13}
$$

where:

- $\ell_2$ is the second shape coefficient (dimensionless).
- $fr_{\text{PHU},1}$ is the heat unit fraction at the first point on the curve (dimensionless).
- $fr_{\text{LAI},1}$ is the fraction of maximum leaf area index at the first point (dimensionless).
- $fr_{\text{PHU},2}$ is the heat unit fraction at the second point on the curve (dimensionless).
- $fr_{\text{LAI},2}$ is the fraction of maximum leaf area index at the second point (dimensionless).

Canopy height increases with the square root of the leaf area fraction:

$$
h_c = h_{c,\text{mx}}\,\sqrt{fr_{\text{LAImx}}} \qquad \text{5:2.1.14}
$$

where:

- $h_c$ is the canopy height on a given day (m).
- $h_{c,\text{mx}}$ is the maximum canopy height of the plant (m).
- $fr_{\text{LAImx}}$ is the fraction of the maximum leaf area index reached at a given fraction of potential heat units (dimensionless).

Annual plants use the heat unit fraction accumulated since planting. Perennials and trees use a separate fraction that accumulates over all the years to maturity, so a young stand stays short.

### Leaf Area Expansion

Prior to the senescence threshold ($fr_{\text{PHU}} < fr_{\text{PHU,sen}}$), the potential leaf area added on a day is:

$$
\Delta LAI_i = \left(fr_{\text{LAImx},i} - fr_{\text{LAImx},i-1}\right)\,LAI_{\text{mx}}\,\left(1 - \exp\!\left[5\left(LAI_{i-1} - LAI_{\text{mx}}\right)\right]\right) \qquad \text{5:2.1.15}
$$

where:

- $\Delta LAI_i$ is the potential leaf area index added on day $i$ (dimensionless).
- $fr_{\text{LAImx},i}$ is the fraction of maximum leaf area index on day $i$ (dimensionless).
- $fr_{\text{LAImx},i-1}$ is the fraction of maximum leaf area index on day $i-1$ (dimensionless).
- $LAI_{\text{mx}}$ is the potential maximum leaf area index of the plant (dimensionless).
- $LAI_{i-1}$ is the leaf area index on day $i-1$ (dimensionless).

For annuals, the maximum leaf area is the potential maximum for the crop. For perennials, SWAT+ replaces $LAI_{\text{mx}}$ in this equation with a maximum that rises with stand age:

$$
LAI_{\text{mx,yr}} = LAI_{\text{mx}}\,10^{\,\lambda\,\log_{10}\left(yr_{\text{cur}}/yr_{\text{fulldev}}\right)} \qquad \text{5:2.1.16}
$$

where:

- $LAI_{\text{mx,yr}}$ is the maximum leaf area index of a perennial at its current age (dimensionless).
- $LAI_{\text{mx}}$ is the potential maximum leaf area index of the plant (dimensionless).
- $\lambda$ is the exponent of the tree leaf area curve (dimensionless).
- $yr_{\text{cur}}$ is the age of the stand (years).
- $yr_{\text{fulldev}}$ is the number of years to full development (years).

Leaf area index is then updated as:

$$
LAI_i = LAI_{i-1} + \Delta LAI_i \qquad \text{5:2.1.17}
$$

where:

- $LAI_i$ is the leaf area index on day $i$ (dimensionless).
- $LAI_{i-1}$ is the leaf area index on day $i-1$ (dimensionless).
- $\Delta LAI_i$ is the potential leaf area index added on day $i$ (dimensionless).

Leaf area index is defined as the area of green leaf per unit area of land (Watson, 1947). Water stress reduces the potential increment; see [Actual Growth](../../actual-growth/actual-growth/README.md).

### Leaf Senescence

Once accumulated heat units exceed $fr_{\text{PHU,sen}}$, leaf senescence exceeds leaf growth. For annual crops ($fr_{\text{PHU,sen}} < fr_{\text{PHU}} < 1$), leaf area falls from its last active-growth value to zero at maturity:

$$
LAI = LAI_{\text{dphu}}\,\left(\frac{1 - fr_{\text{PHU}}}{1 - fr_{\text{PHU,dphu}}}\right)^{r_{\text{sen}}} \qquad \text{5:2.1.18}
$$

where:

- $LAI$ is the leaf area index on a given day (dimensionless).
- $LAI_{\text{dphu}}$ is the leaf area index on the last day of active leaf growth (dimensionless).
- $fr_{\text{PHU}}$ is the fraction of potential heat units accumulated by the plant on a given day (dimensionless).
- $fr_{\text{PHU,dphu}}$ is the heat unit fraction on the last day of active leaf growth (dimensionless).
- $r_{\text{sen}}$ is the exponent of the senescence curve (dimensionless).

Temperature-driven perennials drop their leaves linearly over a 15-day period:

$$
LAI = LAI_{\text{min}} + \left(LAI_{\text{dphu}} - LAI_{\text{min}}\right)\left(1 - \frac{d_{\text{sen}}}{15}\right) \qquad \text{5:2.1.19}
$$

where:

- $LAI$ is the leaf area index on a given day (dimensionless).
- $LAI_{\text{min}}$ is the minimum leaf area index of the plant during dormancy (dimensionless).
- $LAI_{\text{dphu}}$ is the leaf area index on the last day of active leaf growth (dimensionless).
- $d_{\text{sen}}$ is the number of days since senescence began (days).

Moisture-driven perennials lose leaf area continuously. The turnover period shortens as the climate dries, following the ratio of precipitation to potential evapotranspiration:

$$
\tau_{\text{leaf}} = \tau_{\text{mx}} + \left(\tau_{\text{mn}} - \tau_{\text{mx}}\right)\exp\!\left(10\,\frac{P}{PET} - 6\right) \qquad \text{when } \frac{P}{PET} < 0.5 \qquad \text{5:2.1.20}
$$

where:

- $\tau_{\text{leaf}}$ is the leaf turnover period (months).
- $\tau_{\text{mx}}$ is the turnover period under maximum stress (months).
- $\tau_{\text{mn}}$ is the turnover period under minimum stress (months).
- $P$ is the running total of precipitation (mm).
- $PET$ is the running total of potential evapotranspiration (mm).

When $P/PET$ is 0.5 or more, the turnover period equals $\tau_{\text{mn}}$. The daily loss of leaf area is:

$$
LAI_i = LAI_{i-1} - \frac{1}{30\,\tau_{\text{leaf}}} \qquad \text{5:2.1.21}
$$

where:

- $LAI_i$ is the leaf area index on day $i$ (dimensionless).
- $LAI_{i-1}$ is the leaf area index on day $i-1$ (dimensionless).
- $\tau_{\text{leaf}}$ is the leaf turnover period (months).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 5:2.1.10 Optimal leaf area curve | $fr_{\text{LAImx}} = \frac{fr_{\text{PHU}}}{fr_{\text{PHU}} + \exp(\ell_1 - \ell_2\,fr_{\text{PHU}})}$ | **Exact match in `pl_leaf_gro`** with the exponent held at or above `-16.` to avoid underflow; evaluated once with `phuacc` and once with `phuacc_p` |
| 5:2.1.11 Accumulated heat unit fraction | $fr_{\text{PHU}} = \frac{\sum_{i=1}^{d} HU_i}{PHU}$ | **Accumulated daily in `pl_nut_demand`** as `phuacc` |
| 5:2.1.12 First shape coefficient | $\ell_1 = \ln\!\left[\frac{fr_{\text{PHU},1}}{fr_{\text{LAI},1}} - fr_{\text{PHU},1}\right] + \ell_2\,fr_{\text{PHU},1}$ | **Exact match in `ascrv`**, called by `plantparm_init` |
| 5:2.1.13 Second shape coefficient | $\ell_2 = \frac{\ln\!\left[\dfrac{fr_{\text{PHU},1}}{fr_{\text{LAI},1}} - fr_{\text{PHU},1}\right] - \ln\!\left[\dfrac{fr_{\text{PHU},2}}{fr_{\text{LAI},2}} - fr_{\text{PHU},2}\right]}{fr_{\text{PHU},2} - fr_{\text{PHU},1}}$ | **Exact match in `ascrv`**, called by `plantparm_init` |
| 5:2.1.14 Canopy height | $h_c = h_{c,\text{mx}}\,\sqrt{fr_{\text{LAImx}}}$ | **Extended in `pl_leaf_gro`**: annuals use `f`; perennials use `f_p` |
| 5:2.1.15 Potential leaf area increment | $\Delta LAI_i = \left(fr_{\text{LAImx},i} - fr_{\text{LAImx},i-1}\right)\,LAI_{\text{mx}}\,\left(1 - \exp\!\left[5\left(LAI_{i-1} - LAI_{\text{mx}}\right)\right]\right)$ | **Modified in `pl_leaf_gro`**: also multiplied by `Sqrt(strsw)` and a community height weight |
| 5:2.1.16 Age-limited maximum leaf area | $LAI_{\text{mx,yr}} = LAI_{\text{mx}}\,10^{\,\lambda\,\log_{10}\left(yr_{\text{cur}}/yr_{\text{fulldev}}\right)}$ | **Added in `pl_leaf_gro`** for perennials; limited to `lai_pot` |
| 5:2.1.17 Leaf area update | $LAI_i = LAI_{i-1} + \Delta LAI_i$ | **Exact match in `pl_leaf_gro`**, limited to `laimax` |
| 5:2.1.18 Annual leaf senescence | $LAI = LAI_{\text{dphu}}\,\left(\frac{1 - fr_{\text{PHU}}}{1 - fr_{\text{PHU,dphu}}}\right)^{r_{\text{sen}}}$ | **Generalized in `pl_leaf_senes`**: exponent `dlai_rate` added |
| 5:2.1.19 Temperature-driven perennial leaf drop | $LAI = LAI_{\text{min}} + \left(LAI_{\text{dphu}} - LAI_{\text{min}}\right)\left(1 - \frac{d_{\text{sen}}}{15}\right)$ | **Added in `pl_leaf_senes`** for `trig == "temp_gro"` |
| 5:2.1.20 Moisture-driven leaf turnover period | $\tau_{\text{leaf}} = \tau_{\text{mx}} + \left(\tau_{\text{mn}} - \tau_{\text{mx}}\right)\exp\!\left(10\,\frac{P}{PET} - 6\right) \qquad \text{when } \frac{P}{PET} < 0.5$ | **Added in `pl_leaf_senes`** for `trig == "moisture_gro"`; held between `leaf_tov_max` and `leaf_tov_min` |
| 5:2.1.21 Moisture-driven leaf area loss | $LAI_i = LAI_{i-1} - \frac{1}{30\,\tau_{\text{leaf}}}$ | **Added in `pl_leaf_senes`**; leaf area is not allowed below `alai_min` |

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

- `pl_leaf_gro` hardcodes `leaf_frac = 0.03` for all perennials ([line 137](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_leaf_gro.f90#L137)) instead of reading [`lmf_mat`](../../../../introduction-1/databases/plants.plt/lmf_mat.md), and sums `pcom(j)%plg(ipl)%lai * pcom(j)%plg(jpl)%cht` with `ipl` rather than `jpl` on `%lai` ([line 146](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_leaf_gro.f90#L146)).
- Temperature-driven perennial senescence in [`pl_leaf_senes.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_leaf_senes.f90#L69) evaluates `leaf_drop%c = pcom(j)%plcur(ipl)%leaf_tov * pl_mass(j)%leaf(ipl)%c` where `leaf_tov` stays `0.` under `temp_gro` (`leaf_drop%m` uses `lai_drop`).
- Both perennial senescence paths ([lines 72–75](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_leaf_senes.f90#L72-L75) and [lines 115–118](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_leaf_senes.f90#L115-L118)) translocate `0.6` of the entire remaining `pl_mass(j)%leaf(ipl)%n` and `%p` pools into `stem` on every senescence day rather than `0.6` of the dropped fraction.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $fr_{\text{PHU},1}$, $fr_{\text{PHU},2}$ | `pldb(idp)%frgrw1`, `pldb(idp)%frgrw2` | Development fractions in [plants.plt](../../../../introduction-1/databases/plants.plt/README.md) |
| $fr_{\text{LAI},1}$, $fr_{\text{LAI},2}$ | `pldb(idp)%laimx1`, `pldb(idp)%laimx2` | [frac\_la1](../../../../introduction-1/databases/plants.plt/frac_la1.md), [frac\_lai2](../../../../introduction-1/databases/plants.plt/frac_lai2.md) in `plants.plt` |
| $h_{c,\text{mx}}$ (m), $LAI_{\text{mx}}$ | `pldb(idp)%chtmx`, `pldb(idp)%blai` | Canopy height and max LAI in [plants.plt](../../../../introduction-1/databases/plants.plt/README.md) |
| $LAI_{\text{min}}$ | `pldb(idp)%alai_min` | [lai\_min](../../../../introduction-1/databases/plants.plt/lai_min.md) in `plants.plt` |
| $\tau_{\text{mn}}$, $\tau_{\text{mx}}$ (months) | `pldb(idp)%leaf_tov_min`, `pldb(idp)%leaf_tov_max` | [leaf\_tov\_min](../../../../introduction-1/databases/plants.plt/leaf_tov_min.md), [leaf\_tov\_max](../../../../introduction-1/databases/plants.plt/leaf_tov_max.md) in `plants.plt` |
| $yr_{\text{cur}}$, $yr_{\text{fulldev}}$ (years) | `pcom(j)%plcur(ipl)%curyr_mat`, `pldb(idp)%mat_yrs` | Stand age advanced at year end; [yrs\_mat](../../../../introduction-1/databases/plants.plt/yrs_mat.md) in `plants.plt` |
| $\ell_1$, $\ell_2$ | `plcp(ic)%leaf1`, `plcp(ic)%leaf2` | Fitted by `ascrv` in `plantparm_init` |
| $fr_{\text{PHU}}$ | `pcom(j)%plcur(ipl)%phuacc`, `phuacc_p` | Annual and perennial heat unit fractions; see [Heat Units](../../growth-cycle/heat-units/README.md) |
| $HU_i$, $PHU$ | `w%tave - pldb(idp)%t_base`, `phumat` | See [Heat Units](../../growth-cycle/heat-units/README.md) |
| $fr_{\text{LAImx}}$, $fr_{\text{LAImx},i}$, $fr_{\text{LAImx},i-1}$ | `f`, `f_p`, `pcom(j)%plg(ipl)%laimxfr` | Current and stored leaf area fractions in `pl_leaf_gro` |
| $h_c$ (m) | `pcom(j)%plg(ipl)%cht` | Updated daily in `pl_leaf_gro` |
| $\Delta LAI_i$, $LAI$, $LAI_i$, $LAI_{i-1}$ | `deltalai`, `pcom(j)%plg(ipl)%lai` | Updated in `pl_leaf_gro` and `pl_leaf_senes` |
| $LAI_{\text{mx,yr}}$ | `laimax` | Local value in `pl_leaf_gro` |
| $\lambda$, $r_{\text{sen}}$ | `pldb(idp)%laixco_tree`, `pldb(idp)%dlai_rate` | [plants.plt](../../../../introduction-1/databases/plants.plt/README.md) |
| $LAI_{\text{dphu}}$, $fr_{\text{PHU,dphu}}$ | `pcom(j)%plg(ipl)%olai`, `%dphu` | Stored on each day of active leaf growth |
| $d_{\text{sen}}$ (days) | `pcom(j)%plg(ipl)%d_senes` | Senescence day counter |
| $\tau_{\text{leaf}}$ (months) | `leaf_tov_mon` | Converted to the daily rate `leaf_tov` |
| $P$, $PET$ (mm) | `wgn_pms(iwgn)%precip_sum`, `%pet_sum` | Running weather totals; their ratio is `ppet` |

### Changes from SWAT 2009

- Canopy height of trees no longer scales linearly with stand age (SWAT 2009 equation 5:2.1.15, $h_c = h_{c,\text{mx}}\,yr_{\text{cur}}/yr_{\text{fulldev}}$). Perennials use the same square-root curve as annuals, driven by the multi-year fraction `phuacc_p`.
- The age limit on tree leaf area is a power function with exponent `laixco_tree` instead of the linear ratio $yr_{\text{cur}}/yr_{\text{fulldev}}$.
- Leaf area growth is scaled by the square root of the water stress factor alone.
- Annual senescence gains the exponent `dlai_rate`, and perennials gain the 15-day and aridity-driven leaf drop, which feed surface residue and carbon pools.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §5:2.1.2, Eqs. 5:2.1.10–5:2.1.20 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Watson, D.J. 1947. Comparative physiological studies on the growth of field crops. 1. Variation in net assimilation rate and leaf area index between species and varieties and within and between years. Ann. Bot. N.S. 11:41-76.
