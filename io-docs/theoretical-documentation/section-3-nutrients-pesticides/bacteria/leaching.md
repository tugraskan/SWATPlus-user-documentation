# Leaching

Pathogens can be transported with percolation from the surface soil layer into the soil profile. Only pathogens present in the soil solution are susceptible to leaching. Pathogens removed from the surface layer by leaching are not tracked further and are assumed to die in the deeper soil layers.

The amount of pathogen leached from the first soil layer on a day is proportional to the amount in the layer and to the percolation water leaving it:

$$N_{perc} = \frac{k_{d}\,N_{soil}\,w_{perc}}{c_{1}\,k_{perco}}$$

where $N_{perc}$ is the amount of pathogen leached from the first soil layer (cfu/m$^2$), $k_{d}$ is the pathogen partition coefficient between the solution and sorbed phases, $N_{soil}$ is the amount of pathogen in the first soil layer (cfu/m$^2$), $w_{perc}$ is the water percolating out of the first soil layer on the day (mm H$_2$O), $c_{1}$ is the soil mass conversion factor of the first layer, and $k_{perco}$ is the pathogen percolation coefficient, the ratio of solution pathogen in the surface layer.

The conversion factor is the bulk density times the layer thickness, scaled to the units of the percolation term:

$$c_{1} = \frac{\rho_{b}\,z_{1}}{10^{5}}$$

where $\rho_{b}$ is the bulk density of the first layer (Mg/m$^3$) and $z_{1}$ is the thickness of the first layer (mm).

The leached amount is removed from the first layer. It cannot exceed the amount present and cannot be negative.

### Source Code Implementation

**Classification: Modified.** This page owns the percolation routine of the daily pathogen dispatch. The routine runs first of the three pathogen routines (see the [Bacteria overview](README.md)), so percolation is computed on the amount present at the start of the day. For each pathogen the routine computes the leached amount from the first layer, bounds it to the amount present, and subtracts it:

[path_ls_swrouting.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/path_ls_swrouting.f90#L20-L28)

```fortran
        isp_ini = hru(ihru)%dbs%soil_plant_init
        ipath_db = sol_plt_ini(isp_ini)%path
        path_kd = path_db(ipath_db)%kd
        !! compute pathogen incorporated into the soil
        hpath_bal(j)%path(ipath)%perc1 = path_kd * cs_soil(j)%ly(1)%path(ipath) * soil(j)%ly(1)%prk / &
           ((soil(j)%phys(1)%conv_wt / 1000.) * path_db(ipath_db)%perco)
        hpath_bal(j)%path(ipath)%perc1 = Min(hpath_bal(j)%path(ipath)%perc1, cs_soil(j)%ly(1)%path(ipath))
        hpath_bal(j)%path(ipath)%perc1 = Max(hpath_bal(j)%path(ipath)%perc1, 0.)
        cs_soil(j)%ly(1)%path(ipath) = cs_soil(j)%ly(1)%path(ipath) - hpath_bal(j)%path(ipath)%perc1
```

The conversion factor `soil(j)%phys(1)%conv_wt` is computed once during soil initialization from layer bulk density and thickness in [`soil_nutcarb_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soil_nutcarb_init.f90#L54); see [Initialization of Soil Nitrogen Levels](../chapter-3-1-nitrogen/3-1.1-nitrogen-cycle-in-the-soil/3-1.1.1-initialization-of-soil-nitrogen-levels.md).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $N_{perc}$ | `hpath_bal(j)%path(ipath)%perc1` | Computed; the only record of leached pathogen is this daily balance term |
| $k_{d}$ | `path_db(ipath_db)%kd` | [kd](../../../introduction-1/databases/pathogens.pth/kd.md) |
| $N_{soil}$ | `cs_soil(j)%ly(1)%path(ipath)` | Initial value from [soil](../../../introduction-1/initialization/path_hru.ini/soil.md) in path\_hru.ini; updated daily |
| $w_{perc}$ | `soil(j)%ly(1)%prk` | Percolation out of the first layer on the day, from the soil water routine |
| $c_{1}$ | `soil(j)%phys(1)%conv_wt / 1000.` | Built from the two rows below |
| $\rho_{b}$ | `soil(j)%phys(1)%bd` | [bd](../../../introduction-1/soils/soils.sol/bd.md) |
| $z_{1}$ | `soil(j)%phys(1)%thick` | First-layer thickness from the layer depths [dp](../../../introduction-1/soils/soils.sol/dp.md) |
| $k_{perco}$ | `path_db(ipath_db)%perco` | [perco](../../../introduction-1/databases/pathogens.pth/perco.md) |

The following differences from the theory above apply in SWAT+ at this commit (from source reading).

* With the kd default of zero in the pathogen database structure, nothing is leached. If the percolation coefficient is left at its default of zero, the denominator is zero and the leached amount is not defined; no check or fallback is applied.
* The bounds act after the division. Because the conversion factor of a thin first layer is small, the quotient is large for most nonzero percolation and partition values, and the leached amount then equals the whole first-layer amount. The bound is therefore likely to determine the result rather than the equation; this was not confirmed by a model run.
* The leached amount is only subtracted from the first layer; it is not added to the second layer or to any other pool. Percolated pathogen is therefore removed from the model, consistent with the assumption of die-off in deeper layers, and is not transferred to groundwater or lateral flow.
* The pathogen database row is the same for every pathogen in the loop, as on the die-off page.
* The balance-term comment in the output module gives the leached amount in kg/ha, while the pools it is taken from are cfu/m$^2$.
* In the same dispatch, the runoff routine is called next and works on the amount left after leaching. In that routine the soluble runoff term is overwritten by the whole remaining first-layer amount ([path_ls_runoff.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/path_ls_runoff.f90#L28-L30)), so that whatever is not leached is removed with runoff; the runoff equation is owned by the [Bacteria Transport](../../section-4-erosion/bacteria-transport/README.md) and [Bacteria in Surface Runoff](../../section-4-erosion/bacteria-transport/bacteria-in-surface-runoff.md) pages.

### Related literature

The leaching equation is a modification of the SWAT 2009 bacteria percolation equations; no literature is cited for the SWAT+ form.

### Changes from SWAT 2009

SWAT 2009 equations 3:4.3.1 and 3:4.3.2 divided the solution amount of each bacteria population, times the percolation from the top 10 mm, by 10 times the bulk density, the 10 mm depth and the percolation coefficient of 10 m$^3$/Mg. SWAT+ applies one equation to every pathogen, uses the whole first soil layer and its thickness rather than a fixed 10 mm surface layer, multiplies by the partition coefficient to represent the solution fraction, and divides by a per-pathogen percolation coefficient taken from the pathogen database. It has no separate solution pool, so the whole first-layer amount is the leachable pool. The changed equation has no fixed SWAT 2009 number in SWAT+ and is left unnumbered.
