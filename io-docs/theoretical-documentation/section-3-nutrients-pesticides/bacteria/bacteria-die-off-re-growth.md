# Bacteria Die-off/Re-growth

Chick's Law first-order decay is used to determine the quantity of bacteria removed from the system through die-off and added through re-growth. The die-off/re-growth equation was taken from Reddy et al. (1981) as modified by Crane and Moore (1986) and later by Moore et al. (1989), and includes a user-defined minimum daily loss. Die-off and re-growth are applied to the amount of each pathogen on plant foliage and in the surface soil layer.

For a pathogen pool, the amount on day $i$ is calculated from the amount on the previous day:

$$N_{i} = N_{i-1}\exp\left(-\mu_{net}\right) - N_{min} \qquad \text{3:4.2.1}$$

where:

* $N_{i}$ is the amount of pathogen in the pool on day $i$ ($\text{cfu/m}^{2}$)
* $N_{i-1}$ is the amount of pathogen in the pool on day $i-1$ ($\text{cfu/m}^{2}$)
* $\mu_{net}$ is the overall rate constant for die-off/re-growth (1/day)
* $N_{min}$ is the minimum daily loss ($\text{cfu/m}^{2}$)

A positive $\mu_{net}$ gives net die-off and a negative $\mu_{net}$ gives net re-growth.

The overall rate constant is the difference between the die-off and growth rate constants defined by the user at 20 °C:

$$\mu_{net,20} = \mu_{die,20} - \mu_{gro,20} \qquad \text{3:4.2.2}$$

where:

* $\mu_{net,20}$ is the overall rate constant at 20 °C (1/day)
* $\mu_{die,20}$ is the die-off rate constant at 20 °C (1/day)
* $\mu_{gro,20}$ is the re-growth rate constant at 20 °C (1/day)

The impact of temperature on die-off and re-growth is accounted for with the equation proposed by Mancini (1978):

$$\mu_{net} = \mu_{net,20}\,\theta^{\,T_{av}-20} \qquad \text{3:4.2.3}$$

where:

* $\mu_{net}$ is the overall rate constant at the current temperature (1/day)
* $\theta$ is the temperature adjustment factor for die-off/re-growth (dimensionless)
* $T_{av}$ is the mean daily air temperature (°C)

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Temperature-adjusted rate constant | 3:4.2.3 | Direct helper (`theta`). Evaluates QUAL2E equation III-52 using mean daily air temperature `w%tave` and `path_db(ipath_db)%t_adj`. |
| Foliar pathogen die-off and re-growth | 3:4.2.1, 3:4.2.2 | Modified from SWAT 2009. Loops over simulated pathogens and plants (`cs_pl(j)%pl_on(ipl)%path(ipath)`), subtracts `conc_min`, and floors the ending pool at `conc_min`; see known implementation issues below. |
| Surface-soil die-off and re-growth | 3:4.2.1, 3:4.2.2 | Modified from SWAT 2009. Applies the same net rate and `conc_min` floor to surface soil layer 1 (`cs_soil(j)%ly(1)%path(ipath)`). |

The die-off and re-growth steps are in `path_ls_process` and use the temperature helper `theta`. Foliar wash-off in the same loop is described on [Wash-off](wash-off.md), and the daily calling order on the [Bacteria overview](README.md). The temperature adjustment in [`theta.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/theta.f90#L17) implements QUAL2E equation III-52:

[`theta.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/theta.f90#L17)

```fortran
      theta = r20 * thk ** (tmp - 20.)
```

Foliage die-off and re-growth are applied to each plant in the HRU immediately after wash-off:

[`path_ls_process.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/path_ls_process.f90#L49-L57)

```fortran
        !! compute pathogen die-off and re-growth on foilage
        pl_ini = cs_pl(j)%pl_on(ipl)%path(ipath)
        pl_die_gro = path_db(ipath_db)%do_plnt - path_db(ipath_db)%gr_plnt
        cs_pl(j)%pl_on(ipl)%path(ipath) = cs_pl(j)%pl_on(ipl)%path(ipath) *                                 &
                Exp(-Theta(pl_die_gro, path_db(ipath_db)%t_adj, w%tave)) - path_db(ipath_db)%conc_min
        cs_pl(j)%pl_on(ipl)%path(ipath) = Max(0., cs_pl(j)%pl_on(ipl)%path(ipath))
        if (cs_pl(j)%pl_on(ipl)%path(ipath) < path_db(ipath_db)%conc_min)                                   &
                                         cs_pl(j)%pl_on(ipl)%path(ipath) = path_db(ipath_db)%conc_min
        bacdiegroplt_out = bacdiegroplt_out + (pl_ini - cs_pl(j)%pl_on(ipl)%path(ipath))
```

Surface soil layer die-off and re-growth follow, and the combined daily foliage-plus-soil change is stored in `hpath_bal(j)%path(ipath)%die_off` (positive for net die-off, negative for net re-growth):

[`path_ls_process.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/path_ls_process.f90#L60-L70)

```fortran
        !! compute pathogen die-off and re-growth in surface soil layer
        sol_ini = cs_soil(j)%ly(1)%path(ipath)
        sol_die_gro = path_db(ipath_db)%do_soln - path_db(ipath_db)%gr_soln
        cs_soil(j)%ly(1)%path(ipath) = cs_soil(j)%ly(1)%path(ipath) * Exp(-Theta(sol_die_gro, path_db(ipath_db)%t_adj,  &
                                                w%tave)) - path_db(ipath_db)%conc_min
        cs_soil(j)%ly(1)%path(ipath) = Max(0., cs_soil(j)%ly(1)%path(ipath))
        if (cs_soil(j)%ly(1)%path(ipath) < path_db(ipath_db)%conc_min) cs_soil(j)%ly(1)%path(ipath) = path_db(ipath_db)%conc_min

        bacdiegrosol_out = sol_ini - cs_soil(j)%ly(1)%path(ipath)
        !! net die_off - negative is regrowth
        hpath_bal(j)%path(ipath)%die_off = bacdiegrosol_out + bacdiegroplt_out
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $N_{i-1}$, $N_{i}$ (foliage) | `cs_pl(j)%pl_on(ipl)%path(ipath)` before and after update | Foliar pool ($\text{cfu/m}^{2}$); `pathogen_init` writes [`plt`](../../../introduction-1/initialization/path_hru.ini/plt.md) only to `hpath_bal%plant` |
| $N_{i-1}$, $N_{i}$ (soil) | `cs_soil(j)%ly(1)%path(ipath)` before and after update | Surface soil pool ($\text{cfu/m}^{2}$); initialized from [`soil`](../../../introduction-1/initialization/path_hru.ini/soil.md) in `path_hru.ini` |
| $\mu_{die,20}$, foliage | `path_db(ipath_db)%do_plnt` | Input: [`do\_plnt`](../../../introduction-1/databases/pathogens.pth/do_plnt.md) in `pathogens.pth` |
| $\mu_{gro,20}$, foliage | `path_db(ipath_db)%gr_plnt` | Input: [`gr\_plnt`](../../../introduction-1/databases/pathogens.pth/gr_plnt.md) in `pathogens.pth` |
| $\mu_{die,20}$, soil | `path_db(ipath_db)%do_soln` | Input: [`do\_soln`](../../../introduction-1/databases/pathogens.pth/do_soln.md) in `pathogens.pth` |
| $\mu_{gro,20}$, soil | `path_db(ipath_db)%gr_soln` | Input: [`gr\_soln`](../../../introduction-1/databases/pathogens.pth/gr_soln.md) in `pathogens.pth` |
| $\mu_{net,20}$ | `pl_die_gro`, `sol_die_gro` | Difference `do_plnt - gr_plnt` and `do_soln - gr_soln` (`1/day`) |
| $\theta$ | `path_db(ipath_db)%t_adj` | Input: [`t\_adj`](../../../introduction-1/databases/pathogens.pth/t_adj.md) in `pathogens.pth` |
| $T_{av}$ | `w%tave` | Daily mean air temperature from weather input or generator (`deg C`) |
| $N_{min}$ | `path_db(ipath_db)%conc_min` | Input: [`conc\_min`](../../../introduction-1/databases/pathogens.pth/conc_min.md) in `pathogens.pth` |
| $\mu_{net}$ | `Theta(rate, t_adj, tave)` | Computed as $r_{20}\,\theta^{T-20}$ in [`theta.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/theta.f90#L17) (`1/day`) |

The following implementation details apply at this commit:

* Both foliage and surface soil use mean daily air temperature `w%tave` (not soil temperature) and the single temperature factor `t_adj`.
* Soil die-off applies only to layer 1; `do_sorb`, `gr_sorb`, and `det_thrshd` in `pathogens.pth` are not used here.

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (3)</summary>

* **Empty pools are raised to `conc_min`:** After subtracting `conc_min` and clamping at `0.`, [`path_ls_process.f90#L51-L56`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/path_ls_process.f90#L51-L56) and [`path_ls_process.f90#L63-L66`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/path_ls_process.f90#L63-L66) reset any pool below `conc_min` up to `conc_min`. When `conc_min > 0.`, a zero pool is raised and recorded as negative `die_off` (from source reading).
* **`t_adj = 0.` is not guarded:** `t_adj` defaults to `0.` in [`pathogen_data_module.f90#L12`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pathogen_data_module.f90#L12), so [`theta.f90#L17`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/theta.f90#L17) evaluates `0 ** (w%tave - 20.)`, which is infinite when `w%tave` is below `20.` °C and zero when it is above (from source reading).
* **All pathogens use one parameter record:** `ipath_db` is taken from `sol_plt_ini(isp_ini)%path` rather than `cs_db%path_num(ipath)` ([`path_ls_process.f90#L34-L35`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/path_ls_process.f90#L34-L35)), so every pathogen reuses the same `path_db` row. The same lookup is used for wash-off, leaching, runoff, and initialization (from source reading).

</details>

### Changes from SWAT 2009

* One foliage amount per plant and one surface-soil amount replace the six SWAT 2009 pools (Eqs. 3:4.2.1–3:4.2.18), so there are no separate die-off and growth rates for sorbed bacteria.

### Related literature

* Crane, S. R., and J. A. Moore. (1986). Modeling enteric bacterial die-off: A review. *Water, Air, and Soil Pollution*, 27(3–4), 411–439.
* Mancini, J. L. (1978). Numerical estimates of coliform mortality rates under various conditions. *Journal of the Water Pollution Control Federation*, 50(11), 2477–2484.
* Moore, J. A., J. D. Smyth, E. S. Baker, J. R. Miner, and D. C. Moffitt. (1989). Modeling bacteria movement in livestock manure systems. *Transactions of the ASAE*, 32(3), 1049–1053.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §3:4.2, Eqs. 3:4.2.1–3:4.2.18, pp. 229–232. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=253)
* Reddy, K. R., R. Khaleel, and M. R. Overcash. (1981). Behavior and transport of microbial pathogens and indicator organisms in soils treated with organic wastes. *Journal of Environmental Quality*, 10(3), 255–266.
