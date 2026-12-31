# Canopy Cover and Height

The change in canopy height and leaf area for annuals and perennials through the growing season as modeled by SWAT+ is illustrated using parameters for Alamo Switchgrass in Figures 5:2-1 and 5:2-2.

![Figure 5:2-1: Seasonal change in annual and perennial plant canopy height during the growing season](../../../../.gitbook/assets/og1.jpg)

![Figure 5:2-2: Seasonal change in annual and perennial plant leaf area index during the growing season](../../../../.gitbook/assets/og2.jpg)

In the initial period of plant growth, canopy height and leaf area development are controlled by the optimal leaf area development curve:

$$fr_{\text{LAImx}} = \frac{fr_{\text{PHU}}}{fr_{\text{PHU}} + \exp(\ell_1 - \ell_2\,fr_{\text{PHU}})} \qquad \text{5:2.1.9}$$

where:

- $fr_{\text{LAImx}}$ is the fraction of the plant's maximum leaf area index corresponding to a given fraction of potential heat units
- $fr_{\text{PHU}}$ is the fraction of potential heat units accumulated for the plant on a given day in the growing season
- $\ell_1$ and $\ell_2$ are shape coefficients

The fraction of potential heat units accumulated by a given date is calculated:

$$fr_{\text{PHU}} = \frac{\sum_{i=1}^{d} HU_i}{PHU} \qquad \text{5:2.1.10}$$

where:

- $fr_{\text{PHU}}$ is the fraction of potential heat units accumulated on day $d$ of the growing season
- $HU_i$ is the [heat units](../../growth-cycle/heat-units/README.md) accumulated on day $i$
- $PHU$ is the total potential heat units for the plant

The shape coefficients are calculated by solving equation 5:2.1.9 using two known points, $(fr_{\text{LAI},1}, fr_{\text{PHU},1})$ and $(fr_{\text{LAI},2}, fr_{\text{PHU},2})$:

$$\ell_1 = \ln\!\left[\frac{fr_{\text{PHU},1}}{fr_{\text{LAI},1}} - fr_{\text{PHU},1}\right] + \ell_2\,fr_{\text{PHU},1} \qquad \text{5:2.1.11}$$

where:

- $\ell_1$ and $\ell_2$ are the first and second shape coefficients
- $fr_{\text{PHU},1}$ is the fraction of potential heat units at the first point on the optimal leaf area development curve
- $fr_{\text{LAI},1}$ is the fraction of maximum leaf area index at the first point

$$\ell_2 = \frac{\ln\!\left[\dfrac{fr_{\text{PHU},1}}{fr_{\text{LAI},1}} - fr_{\text{PHU},1}\right] - \ln\!\left[\dfrac{fr_{\text{PHU},2}}{fr_{\text{LAI},2}} - fr_{\text{PHU},2}\right]}{fr_{\text{PHU},2} - fr_{\text{PHU},1}} \qquad \text{5:2.1.12}$$

where:

- $\ell_2$ is the second shape coefficient
- $fr_{\text{PHU},1}$ and $fr_{\text{PHU},2}$ are the fractions of potential heat units at the two points
- $fr_{\text{LAI},1}$ and $fr_{\text{LAI},2}$ are the fractions of maximum leaf area index at the two points

## Canopy Height

The canopy height on a given day is calculated:

$$h_c = h_{c,\text{mx}}\,\sqrt{fr_{\text{LAImx}}} \qquad \text{5:2.1.13}$$

where:

- $h_c$ is the canopy height for a given day (m)
- $h_{c,\text{mx}}$ is the plant's maximum canopy height (m)
- $fr_{\text{LAImx}}$ is the fraction of maximum leaf area index from equation 5:2.1.9

As can be seen from Figure 5:2-1, once the maximum canopy height is reached, $h_c$ remains constant until the plant is killed.

For perennials, including trees, the canopy height follows the plant's lifetime development: $fr_{\text{LAImx}}$ in equation 5:2.1.13 is found from equation 5:2.1.9 using the fraction of the heat units needed to reach full development:

$$fr_{\text{PHU,p}} = \frac{\sum HU}{PHU \cdot yr_{\text{fulldev}}} \qquad \text{5:2.1.14}$$

where:

- $fr_{\text{PHU,p}}$ is the lifetime fraction of heat units
- $\sum HU$ is the heat units accumulated over the life of the plant
- $PHU$ is the potential heat units for one growing season
- $yr_{\text{fulldev}}$ is the number of years for the species to reach full development (years)

## Leaf Area Expansion

The amount of canopy cover is expressed as the leaf area index. The leaf area added on day $i$ is calculated:

$$\Delta LAI_i = \left(fr_{\text{LAImx},i} - fr_{\text{LAImx},i-1}\right)\,LAI_{\text{mx}}\,\left(1 - \exp\!\left[5\left(LAI_{i-1} - LAI_{\text{mx}}\right)\right]\right) \qquad \text{5:2.1.15}$$

where:

- $\Delta LAI_i$ is the leaf area added on day $i$
- $fr_{\text{LAImx},i}$ and $fr_{\text{LAImx},i-1}$ are the fractions from equation 5:2.1.9 for days $i$ and $i-1$
- $LAI_{\text{mx}}$ is the maximum leaf area index for the plant
- $LAI_{i-1}$ is the leaf area index on day $i-1$

For perennials, including trees, the maximum leaf area index depends on the age of the plant. This value replaces $LAI_{\text{mx}}$ in equation 5:2.1.15:

$$LAI_{\text{mx,yr}} = LAI_{\text{mx}}\,\left(\frac{yr_{\text{cur}}}{yr_{\text{fulldev}}}\right)^{\lambda} \qquad \text{5:2.1.16}$$

where:

- $LAI_{\text{mx,yr}}$ is the maximum leaf area index at the plant's current age
- $LAI_{\text{mx}}$ is the maximum leaf area index for the plant
- $yr_{\text{cur}}$ is the age of the plant (years), no greater than $yr_{\text{fulldev}}$
- $yr_{\text{fulldev}}$ is the number of years for the species to reach full development (years)
- $\lambda$ is the coefficient for leaf area development with age

The total leaf area index is calculated:

$$LAI_i = LAI_{i-1} + \Delta LAI_i \qquad \text{5:2.1.17}$$

where:

- $LAI_i$ and $LAI_{i-1}$ are the leaf area indices for days $i$ and $i-1$
- $\Delta LAI_i$ is the leaf area added on day $i$

The leaf area added is reduced when the plant is short of [water](../../actual-growth/actual-growth/README.md). The loss of leaf area later in the season is described under [Leaf Senescence](leaf-senescence.md).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Optimal leaf area curve | 5:2.1.9 | Implemented |
| Heat unit fraction | 5:2.1.10 | Implemented as a running total |
| Shape coefficients | 5:2.1.11, 5:2.1.12 | Implemented once for each plant at startup |
| Canopy height | 5:2.1.13 | Implemented; perennials use the lifetime fraction |
| Lifetime heat unit fraction | 5:2.1.14 | SWAT+ equation for perennials; SWAT 2009 equation 5:2.1.15 is not used; see known implementation issues below |
| Daily leaf area | 5:2.1.15, 5:2.1.17 | Implemented; see known implementation issues below |
| Age-limited maximum leaf area | 5:2.1.16 | SWAT+ power form, in place of SWAT 2009 equation 5:2.1.17 |

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $fr_{\text{LAImx}}$ | `f`, `f_p` | Calculated in `pl_leaf_gro` |
| $fr_{\text{PHU}}$, $fr_{\text{PHU,p}}$ | `phuacc`, `phuacc_p` | Accumulated in `pl_nut_demand` |
| $\ell_1$, $\ell_2$ | `plcp(idp)%leaf1`, `leaf2` | Fitted in `plantparm_init` |
| $HU$, $HU_i$, $PHU$ | daily `w%tave - t_base`, `phumat` | See [Heat Units](../../growth-cycle/heat-units/README.md) |
| $fr_{\text{PHU},1}$, $fr_{\text{PHU},2}$ | `frgrw1`, `frgrw2` | [frac_hu1](../../../../introduction-1/databases/plants.plt/untitled-14.md), [frac_hu2](../../../../introduction-1/databases/plants.plt/untitled-12.md) |
| $fr_{\text{LAI},1}$, $fr_{\text{LAI},2}$ | `laimx1`, `laimx2` | [lai_max1](../../../../introduction-1/databases/plants.plt/untitled-13.md), [lai_max2](../../../../introduction-1/databases/plants.plt/untitled-11.md) |
| $h_c$ | `pcom(j)%plg(ipl)%cht` | Calculated in `pl_leaf_gro` |
| $h_{c,\text{mx}}$ | `pldb(idp)%chtmx` | [can_ht_max](../../../../introduction-1/databases/plants.plt/untitled-8.md) |
| $yr_{\text{cur}}$ | `curyr_mat` | Plant age; see [Trees](biomass-production/modification-of-biomass-calculation-for-trees.md) |
| $yr_{\text{fulldev}}$ | `pldb(idp)%mat_yrs` | [yrs_mat](../../../../introduction-1/databases/plants.plt/yrs_mat.md) |
| $LAI_i$, $LAI_{i-1}$ | `pcom(j)%plg(ipl)%lai` | Plant leaf area index |
| $\Delta LAI_i$ | `deltalai` | Calculated in `pl_leaf_gro` |
| $LAI_{\text{mx}}$ | `pcom(j)%plcur(ipl)%lai_pot` | [lai_pot](../../../../introduction-1/databases/plants.plt/untitled-15.md), reduced for plant population |
| $LAI_{\text{mx,yr}}$ | `laimax` | Calculated in `pl_leaf_gro` |
| $\lambda$ | `pldb(idp)%laixco_tree` | [bm_tree_acc](../../../../introduction-1/databases/plants.plt/bm_tree_acc.md) |

**Shape coefficients.** [plantparm_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plantparm_init.f90#L50-L51):

```fortran
          call ascrv(pldb(ic)%laimx1,pldb(ic)%laimx2,pldb(ic)%frgrw1,       &
              pldb(ic)%frgrw2,plcp(ic)%leaf1,plcp(ic)%leaf2)
```

**Heat unit fractions.** [pl_nut_demand.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_nut_demand.f90#L65-L72):

```fortran
        if (pcom(j)%plcur(ipl)%phumat > 0.1) then
          delg = (w%tave - pldb(idp)%t_base) / pcom(j)%plcur(ipl)%phumat
          delg_p = (w%tave - pldb(idp)%t_base) / pcom(j)%plcur(ipl)%phumat_p
        end if
        if (delg < 0.) delg = 0.
        if (delg_p < 0.) delg_p = 0.
        pcom(j)%plcur(ipl)%phuacc = pcom(j)%plcur(ipl)%phuacc + delg
        pcom(j)%plcur(ipl)%phuacc_p = pcom(j)%plcur(ipl)%phuacc_p + delg_p
```

**Leaf area curve.** The exponent is held at -16 or more to avoid underflow. The day's increase in the fraction is measured from the previous day's value. [pl_leaf_gro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_leaf_gro.f90#L94-L97):

```fortran
          f = pcom(j)%plcur(ipl)%phuacc / (pcom(j)%plcur(ipl)%phuacc + Exp(exponent))
          pcom(j)%plg(ipl)%laimxfr = amin1 (f, pcom(j)%plg(ipl)%laimxfr)    !dormancy and grazing lower phuacc
          ff = f - pcom(j)%plg(ipl)%laimxfr
          pcom(j)%plg(ipl)%laimxfr = f
```

The lifetime value uses the same curve. [pl_leaf_gro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_leaf_gro.f90#L106-L107):

```fortran
          f_p = pcom(j)%plcur(ipl)%phuacc_p / (pcom(j)%plcur(ipl)%phuacc_p +            &  ! fg change
              Exp(exponent))
```

**Maximum leaf area with age.** [pl_leaf_gro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_leaf_gro.f90#L117-L126):

```fortran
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
```

**Canopy height.** Leaf area and height are updated only while the heat unit fraction is below the senescence point. [pl_leaf_gro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_leaf_gro.f90#L128-L133):

```fortran
            !! calculate new canopy height
            if (pldb(idp)%typ == "perennial") then
              pcom(j)%plg(ipl)%cht = pldb(idp)%chtmx * Sqrt(f_p)
            else
              pcom(j)%plg(ipl)%cht = pldb(idp)%chtmx * Sqrt(f)
            end if
```

**Daily leaf area.** The increase is multiplied by the square root of the water stress factor. [pl_leaf_gro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_leaf_gro.f90#L140-L142):

```fortran
            if (pcom(j)%plg(ipl)%lai > laimax) pcom(j)%plg(ipl)%lai = laimax
            !! only apply water stress to lai
            deltalai = ff * laimax * (1.0 - Exp(5.0 * (pcom(j)%plg(ipl)%lai - laimax))) * Sqrt(pcom(j)%plstr(ipl)%strsw)
```

In a mixed community the increase is then [scaled by the plant's share of canopy height](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_leaf_gro.f90#L143-L153). The result is added to the plant. [pl_leaf_gro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_leaf_gro.f90#L154-L158):

```fortran
            pcom(j)%plg(ipl)%lai = pcom(j)%plg(ipl)%lai + deltalai

            if (pcom(j)%plg(ipl)%lai > laimax) pcom(j)%plg(ipl)%lai = laimax
            pcom(j)%plg(ipl)%olai = pcom(j)%plg(ipl)%lai
            pcom(j)%plg(ipl)%dphu = pcom(j)%plcur(ipl)%phuacc
```

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (2)</summary>

* **Lifetime heat units survive a kill:** Killing a perennial does not reset its lifetime heat unit fraction ([`mgt_killop.f90#L71-L74`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_killop.f90#L71-L74)), so a replanted perennial keeps its earlier canopy development (from source reading).
* **Canopy share in mixed communities:** The sum behind a plant's share of canopy height uses that plant's own leaf area for every neighbor ([`pl_leaf_gro.f90#L144-L153`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_leaf_gro.f90#L144-L153)). The share therefore depends on canopy height alone, whatever the leaf area of the other plants (from source reading).

</details>

### Changes from SWAT 2009

- Perennial canopy height follows lifetime heat units instead of rising in a straight line with age.
- The maximum leaf area of young perennials follows a power of age instead of a straight line.
- Leaf area growth is reduced by water stress.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 5:2.1.2, Equations 5:2.1.10–5:2.1.18, pp. 321–323. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=347)
