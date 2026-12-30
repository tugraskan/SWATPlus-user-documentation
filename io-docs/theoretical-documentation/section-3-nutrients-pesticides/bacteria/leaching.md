# Leaching

Pathogens can be transported with percolation from the surface soil layer into the soil profile. Only pathogens present in the soil solution are susceptible to leaching. Pathogens removed from the surface layer by leaching are not tracked further and are assumed to die in the deeper soil layers.

The amount of pathogen leached from the first soil layer on a day is proportional to the amount in the layer and to the percolation water leaving it:

$$N_{perc} = \frac{k_{d}\,N_{soil}\,w_{perc}}{10\,\rho_{b}\,z_{1}\,k_{perco}} \qquad \text{3:4.3.1}$$

where:

* $N_{perc}$ is the amount of pathogen leached from the first soil layer ($\text{cfu/m}^{2}$)
* $k_{d}$ is the pathogen partition coefficient between the solution and sorbed phases (dimensionless)
* $N_{soil}$ is the amount of pathogen in the first soil layer ($\text{cfu/m}^{2}$)
* $w_{perc}$ is the water percolating out of the first soil layer on the day (millimeters of water)
* $\rho_{b}$ is the bulk density of the first layer ($\text{Mg/m}^{3}$)
* $z_{1}$ is the thickness of the first layer (millimeters)
* $k_{perco}$ is the pathogen percolation coefficient, the ratio of the pathogen concentration in the surface layer to that in the percolating water ($\text{m}^{3}/\text{Mg}$)

The leached amount is removed from the first layer. It cannot exceed the amount present and cannot be negative.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Surface-layer pathogen leaching | 3:4.3.1 | Modified from SWAT 2009. Runs first in the daily pathogen dispatch (`path_ls_swrouting`), bounds `perc1` between `0.` and the layer-1 pool, and removes it from layer 1 without adding it to deeper layers; see known implementation issues below. |

The percolation calculation is in [`path_ls_swrouting.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/path_ls_swrouting.f90#L20-L28), part of the daily calling order on the [Bacteria overview](README.md):

[`path_ls_swrouting.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/path_ls_swrouting.f90#L20-L28)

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

The conversion factor `soil(j)%phys(1)%conv_wt` (`bd * thick / 100.`) is computed once during soil initialization in [`soil_nutcarb_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soil_nutcarb_init.f90#L54); see [Initialization of Soil Nitrogen Levels](../chapter-3-1-nitrogen/3-1.1-nitrogen-cycle-in-the-soil/3-1.1.1-initialization-of-soil-nitrogen-levels.md).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $N_{perc}$ | `hpath_bal(j)%path(ipath)%perc1` | Computed daily leached pathogen ($\text{cfu/m}^{2}$) |
| $k_{d}$ | `path_db(ipath_db)%kd` | Input: [`kd`](../../../introduction-1/databases/pathogens.pth/kd.md) in `pathogens.pth` |
| $N_{soil}$ | `cs_soil(j)%ly(1)%path(ipath)` | Surface soil pool ($\text{cfu/m}^{2}$); initialized from [`soil`](../../../introduction-1/initialization/path_hru.ini/soil.md) in `path_hru.ini` |
| $w_{perc}$ | `soil(j)%ly(1)%prk` | Daily percolation out of soil layer 1 (`mm`) |
| $\rho_{b}$ | `soil(j)%phys(1)%bd` | Input: [`bd`](../../../introduction-1/soils/soils.sol/bd.md) in `soils.sol` ($\text{Mg/m}^{3}$) |
| $z_{1}$ | `soil(j)%phys(1)%thick` | First-layer thickness derived from [`dp`](../../../introduction-1/soils/soils.sol/dp.md) in `soils.sol` (`mm`) |
| $k_{perco}$ | `path_db(ipath_db)%perco` | Input: [`perco`](../../../introduction-1/databases/pathogens.pth/perco.md) in `pathogens.pth` |

Leached pathogens are subtracted from layer 1 and not added to deeper soil layers or groundwater, consistent with assumed die-off below the surface layer.

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (3)</summary>

* **Leaching denominator is a million times too small:** [`path_ls_swrouting.f90#L24-L25`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/path_ls_swrouting.f90#L24-L25) divides by `conv_wt / 1000.`, which equals bulk density times thickness divided by $100{,}000$, instead of $10$ times bulk density times thickness as in Equation 3:4.3.1. Far more pathogen leaches, and the `Min` cap often limits `perc1` to the entire layer-1 pool (from source reading).
* **Unguarded division by zero:** `kd` and `perco` default to `0.` in [`pathogen_data_module.f90#L11-L17`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pathogen_data_module.f90#L11-L17), and `perco = 0.` divides by zero (from source reading).
* **Output unit labels:** Comments in [`output_ls_pathogen_module.f90#L8-L18`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/output_ls_pathogen_module.f90#L8-L18) label the `hpath_bal` fields `kg/ha`, although the underlying HRU pools are in $\text{cfu/m}^{2}$ (from source reading).

</details>

### Changes from SWAT 2009

* One equation is applied to each pathogen, instead of SWAT 2009 Eqs. 3:4.3.1 and 3:4.3.2 for the two fixed populations.
* The first soil layer's own thickness is used, the amount in the layer is multiplied by a partition coefficient, and the percolation coefficient is set for each pathogen instead of being fixed at $10\ \text{m}^{3}/\text{Mg}$.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §3:4.3, Eqs. 3:4.3.1–3:4.3.2, pp. 233–234. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=257)
