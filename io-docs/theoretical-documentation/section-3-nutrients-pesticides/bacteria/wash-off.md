# Wash-off

A portion of the pathogens on plant foliage may be washed off during rain events. The fraction washed off depends on plant morphology, organism characteristics, and the timing and intensity of the rainfall event. Wash-off occurs on a day when precipitation reaches 2.54 mm.

On such a day the amount of a pathogen washed off the foliage of a plant is a fixed fraction of the amount on that plant's foliage:

$$W_{wsh} = f_{wsh}\,N_{fol}$$

where:

* $W_{wsh}$ is the amount of pathogen washed off the foliage on the day ($\text{cfu/m}^{2}$)
* $f_{wsh}$ is the wash-off fraction of the pathogen, the portion of the foliar pathogen that is dislodgeable (dimensionless)
* $N_{fol}$ is the amount of the pathogen on the foliage before wash-off ($\text{cfu/m}^{2}$)

The washed-off amount is removed from the foliage:

$$N_{fol}^{\,new} = N_{fol} - W_{wsh}$$

where:

* $N_{fol}^{\,new}$ is the foliar pathogen amount after wash-off ($\text{cfu/m}^{2}$)
* $N_{fol}$ is the amount of the pathogen on the foliage before wash-off ($\text{cfu/m}^{2}$)
* $W_{wsh}$ is the amount of pathogen washed off the foliage on the day ($\text{cfu/m}^{2}$)

The washed-off amount is added to the pathogen amount in the surface soil layer:

$$N_{soil}^{\,new} = N_{soil} + W_{wsh}$$

where:

* $N_{soil}^{\,new}$ is the surface-soil pathogen amount after wash-off ($\text{cfu/m}^{2}$)
* $N_{soil}$ is the amount in the surface soil layer before wash-off ($\text{cfu/m}^{2}$)
* $W_{wsh}$ is the amount of pathogen washed off the foliage on the day ($\text{cfu/m}^{2}$)

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Foliar pathogen wash-off | $W_{wsh}$ (unnumbered) | Modified from SWAT 2009. Applies one wash-off equation per pathogen and per plant in the HRU when `w%precip >= 2.54` mm, capping transfer at the foliar pool. |
| Foliage and soil pool updates | $N_{fol}^{\,new}$, $N_{soil}^{\,new}$ (unnumbered) | Modified from SWAT 2009. Subtracts `wash_off` from `cs_pl(j)%pl_on(ipl)%path(ipath)` and adds it to the single surface-soil pool `cs_soil(j)%ly(1)%path(ipath)`. |

This page owns only the wash-off lines of [`path_ls_process.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/path_ls_process.f90#L40-L47); die-off and re-growth in the same loop are owned by [Die-off and re-growth](bacteria-die-off-re-growth.md), and the daily dispatch is owned by the [Bacteria overview](README.md). For each pathogen and each plant in the HRU, the routine checks whether daily precipitation `w%precip` reaches `2.54` mm and moves `wash_off` from foliage to surface soil layer 1:

[`path_ls_process.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/path_ls_process.f90#L40-L47)

```fortran
        !! compute pathogen wash off
        if (w%precip >= 2.54) then
          wash_off = path_db(ipath_db)%washoff * cs_pl(j)%pl_on(ipl)%path(ipath)
          if (wash_off > cs_pl(j)%pl_on(ipl)%path(ipath)) wash_off = cs_pl(j)%pl_on(ipl)%path(ipath)
          cs_soil(j)%ly(1)%path(ipath) = cs_soil(j)%ly(1)%path(ipath) + wash_off
          cs_pl(j)%pl_on(ipl)%path(ipath) = cs_pl(j)%pl_on(ipl)%path(ipath) - wash_off
          hpath_bal(j)%path(ipath)%wash = hpath_bal(j)%path(ipath)%wash + wash_off
        end if
```

The daily wash-off balance `hpath_bal(j)%path(ipath)%wash` is zeroed at the start of each pathogen loop ([`path_ls_process.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/path_ls_process.f90#L36)) and accumulated across plants.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $W_{wsh}$ | `wash_off` | Computed daily wash-off ($\text{cfu/m}^{2}$); accumulated into `hpath_bal(j)%path(ipath)%wash` |
| $f_{wsh}$ | `path_db(ipath_db)%washoff` | Input: [`washoff`](../../../introduction-1/databases/pathogens.pth/washoff.md) in `pathogens.pth` |
| $N_{fol}$, $N_{fol}^{\,new}$ | `cs_pl(j)%pl_on(ipl)%path(ipath)` before and after subtraction | Foliar pool ($\text{cfu/m}^{2}$); `pathogen_init` writes [`plt`](../../../introduction-1/initialization/path_hru.ini/plt.md) only to `hpath_bal%plant` |
| $N_{soil}$, $N_{soil}^{\,new}$ | `cs_soil(j)%ly(1)%path(ipath)` before and after addition | Surface soil pool ($\text{cfu/m}^{2}$); initialized from [`soil`](../../../introduction-1/initialization/path_hru.ini/soil.md) in `path_hru.ini` |

The following implementation details apply in SWAT+ at this commit (from source reading):

* The `2.54` mm precipitation threshold is hardcoded and applies to total daily precipitation with no dependence on rainfall intensity.
* `path_db(ipath_db)%washoff` defaults to `0.` in [`pathogen_data_module.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pathogen_data_module.f90#L14), and values above `1.` are capped at the available foliar amount.
* [`pathogen_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pathogen_init.f90#L65) allocates `cs_pl(ihru)%pl_on(ipl)%path` to `0.` and [`pathogen_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pathogen_init.f90#L83) assigns initial [`plt`](../../../introduction-1/initialization/path_hru.ini/plt.md) values only to `hpath_bal(ihru)%path(ipath)%plant`, so foliar wash-off remains zero unless another operation populates `cs_pl%pl_on%path`.
* `ipath_db` is set from `sol_plt_ini(isp_ini)%path` rather than `cs_db%path_num(ipath)`, so every simulated pathogen reuses the same `path_db` row (see [Die-off and re-growth](bacteria-die-off-re-growth.md)).

### Changes from SWAT 2009

* SWAT 2009 gave separate equations `3:4.1.1` and `3:4.1.2` for less persistent and persistent bacteria, each with its own wash-off fraction. SWAT+ applies one unnumbered equation per simulated pathogen and per plant in the HRU using `washoff` from `pathogens.pth`, and transfers washed-off amounts into a single surface-soil pool rather than separate solution and sorbed pools.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §3:4.1, Eqs. 3:4.1.1–3:4.1.2. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
