# Bacteria Die-off/Re-growth

Chick's Law first-order decay is used to determine the quantity of bacteria removed from the system through die-off and added through re-growth. The die-off/re-growth equation was taken from Reddy et al. (1981) as modified by Crane and Moore (1986) and later by Moore et al. (1989), and includes a user-defined minimum daily loss. Die-off and re-growth are applied to the amount of each pathogen on plant foliage and in the surface soil layer.

For a pathogen pool, the amount on day $i$ is calculated from the amount on the previous day:

$$N_{i} = N_{i-1}\exp\left(-\mu_{net}\right) - N_{min}$$

where $N_{i}$ is the amount of pathogen in the pool on day $i$ (cfu/m$^2$), $N_{i-1}$ is the amount on day $i-1$ (cfu/m$^2$), $\mu_{net}$ is the overall rate constant for die-off/re-growth (1/day), and $N_{min}$ is the minimum daily loss (cfu/m$^2$). A positive $\mu_{net}$ gives net die-off and a negative $\mu_{net}$ gives net re-growth.

The overall rate constant is the difference between the die-off and growth rate constants defined by the user at 20°C:

$$\mu_{net,20} = \mu_{die,20} - \mu_{gro,20}$$

where $\mu_{net,20}$ is the overall rate constant at 20°C (1/day), $\mu_{die,20}$ is the die-off rate constant at 20°C (1/day), and $\mu_{gro,20}$ is the re-growth rate constant at 20°C (1/day).

The impact of temperature on die-off and re-growth is accounted for with the equation proposed by Mancini (1978):

$$\mu_{net} = \mu_{net,20}\,\theta^{\,T_{av}-20}$$

where $\mu_{net}$ is the overall rate constant at the current temperature (1/day), $\theta$ is the temperature adjustment factor for die-off/re-growth, and $T_{av}$ is the mean daily air temperature (°C).

### Source Code Implementation

**Classification: Modified.** The die-off and re-growth steps of the daily pathogen routine are owned by this page; the foliage wash-off lines of the same routine are owned by [Wash-off](wash-off.md), and the dispatch of the routine is owned by the [Bacteria overview](README.md). The routine loops over the pathogens and, for each, first applies the foliage step to every plant in the HRU and then the soil step to the first soil layer. The temperature adjustment is the function in [theta.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/theta.f90#L17), which is documented there as equation III-52 of QUAL2E:

[theta.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/theta.f90#L17)

```fortran
      theta = r20 * thk ** (tmp - 20.)
```

Foliage die-off and re-growth, applied to each plant of the HRU after wash-off:

[path_ls_process.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/path_ls_process.f90#L49-L57)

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

Surface soil layer die-off and re-growth, and the daily net balance term:

[path_ls_process.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/path_ls_process.f90#L60-L70)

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
| $N_{i-1}$, foliage | `cs_pl(j)%pl_on(ipl)%path(ipath)` before the step | Initial value from [plt](../../../introduction-1/initialization/path_hru.ini/plt.md) in path\_hru.ini; updated daily |
| $N_{i-1}$, soil | `cs_soil(j)%ly(1)%path(ipath)` before the step | Initial value from [soil](../../../introduction-1/initialization/path_hru.ini/soil.md) in path\_hru.ini; updated daily |
| $\mu_{die,20}$, foliage | `path_db(ipath_db)%do_plnt` | [do\_plnt](../../../introduction-1/databases/pathogens.pth/do_plnt.md) |
| $\mu_{gro,20}$, foliage | `path_db(ipath_db)%gr_plnt` | [gr\_plnt](../../../introduction-1/databases/pathogens.pth/gr_plnt.md) |
| $\mu_{die,20}$, soil | `path_db(ipath_db)%do_soln` | [do\_soln](../../../introduction-1/databases/pathogens.pth/do_soln.md) |
| $\mu_{gro,20}$, soil | `path_db(ipath_db)%gr_soln` | [gr\_soln](../../../introduction-1/databases/pathogens.pth/gr_soln.md) |
| $\mu_{net,20}$ | `pl_die_gro`, `sol_die_gro` | Die-off minus growth, as above |
| $\theta$ | `path_db(ipath_db)%t_adj` | [t\_adj](../../../introduction-1/databases/pathogens.pth/t_adj.md) |
| $T_{av}$ | `w%tave` | Daily mean air temperature from the weather generator or weather input |
| $N_{min}$ | `path_db(ipath_db)%conc_min` | [conc\_min](../../../introduction-1/databases/pathogens.pth/conc_min.md) |
| $\mu_{net}$ | `Theta(rate, t_adj, tave)` | $r_{20}\,\theta^{T-20}$ from the function above |
| Net die-off for the day | `hpath_bal(j)%path(ipath)%die_off` | Sum of the foliage and soil decreases; negative means a net increase |

The following differences from the theory above apply in SWAT+ at this commit.

* The die-off result is not allowed to fall below the minimum: the minimum loss is subtracted, any negative value is set to zero, and a value below the minimum is then reset to the minimum. The pool therefore never ends the day below the minimum value, and a pool that was zero or below the minimum ends the day at the minimum, which the balance term records as an increase. With a minimum of zero this has no effect.
* Both steps use the air temperature, not the soil temperature, and the same temperature factor for die-off and re-growth. Growth and die-off rates enter only as their difference. If the temperature factor is left at its default of zero, the power in the temperature function is undefined or infinite for temperatures below 20°C, so a positive value is needed for a meaningful result.
* The soil step applies only to the first soil layer; amounts that have moved deeper are not decayed. The sorbed die-off and growth rates and the detection threshold in the pathogen database are not used by this routine.
* The pathogen database row is chosen with an index taken from the soil-plant initialization of the HRU, which is the position of the named set in path\_hru.ini. The same row is used for every pathogen in the loop, so the pathogen counter selects only the pool, not the parameters. The index therefore refers to a different list from the one the database rows are read into, so a model with more than one pathogen, or with different list lengths, may use unintended parameters.

### Related literature

Reddy et al. (1981), Crane and Moore (1986), Moore et al. (1989) and Mancini (1978) are the sources of the first-order die-off equation and the temperature adjustment; the same temperature form is used for other first-order rate constants in SWAT+.

### Changes from SWAT 2009

The six SWAT 2009 pools (persistent and less persistent bacteria on foliage, in soil solution and sorbed to soil, equations 3:4.2.1 to 3:4.2.18) are replaced by one foliage pool per plant and one surface-soil pool for each pathogen. The single set of equations above applies to each pool; the separate solution and sorbed rate constants of SWAT 2009 are not used. The temperature adjustment uses mean daily air temperature in both versions. Because the changed equations have no fixed SWAT 2009 numbers in SWAT+, they are left unnumbered here.
