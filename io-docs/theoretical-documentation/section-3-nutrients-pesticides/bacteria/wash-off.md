# Wash-off

A portion of the pathogens on plant foliage may be washed off during rain events. The fraction washed off depends on plant morphology, organism characteristics, and the timing and intensity of the rainfall event. Wash-off occurs on a day when precipitation reaches 2.54 mm.

On such a day the amount of a pathogen washed off the foliage of a plant is a fixed fraction of the amount on that plant's foliage:

$$W_{wsh} = f_{wsh}\,N_{fol}$$

where $W_{wsh}$ is the amount of pathogen washed off the foliage on the day (cfu/m$^2$), $f_{wsh}$ is the wash-off fraction of the pathogen, the portion of the foliar pathogen that is dislodgeable (fraction), and $N_{fol}$ is the amount of the pathogen on the foliage before wash-off (cfu/m$^2$).

The washed-off amount is removed from the foliage and added to the pathogen amount in the surface soil layer:

$$N_{fol}^{\,new} = N_{fol} - W_{wsh}, \qquad N_{soil}^{\,new} = N_{soil} + W_{wsh}$$

where $N_{fol}^{\,new}$ is the foliar amount after wash-off (cfu/m$^2$), $N_{soil}$ is the amount in the surface soil layer before wash-off (cfu/m$^2$), and $N_{soil}^{\,new}$ is the amount in the surface soil layer after wash-off (cfu/m$^2$).

### Source Code Implementation

**Classification: Modified.** This page owns only the wash-off lines of the daily pathogen routine. Die-off and re-growth, applied in the same loop immediately after wash-off, are owned by [Die-off and re-growth](bacteria-die-off-re-growth.md), and the dispatch of the routine is owned by the [Bacteria overview](README.md). For each pathogen and each plant in the HRU, the routine tests the day's precipitation against 2.54 mm and, if reached, moves a fraction of the foliar amount to the first soil layer:

[path_ls_process.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/path_ls_process.f90#L40-L47)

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

The daily wash-off total of the pathogen over all plants is zeroed at the start of each pathogen loop ([line 36](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/path_ls_process.f90#L36)) and accumulated in the last statement above.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $W_{wsh}$ | `wash_off` | Computed; added to the daily wash-off balance `hpath_bal(j)%path(ipath)%wash` |
| $f_{wsh}$ | `path_db(ipath_db)%washoff` | [washoff](../../../introduction-1/databases/pathogens.pth/washoff.md) |
| $N_{fol}$ | `cs_pl(j)%pl_on(ipl)%path(ipath)` | Initial value from [plt](../../../introduction-1/initialization/path_hru.ini/plt.md) in path\_hru.ini; updated daily |
| $N_{soil}$ | `cs_soil(j)%ly(1)%path(ipath)` | Initial value from [soil](../../../introduction-1/initialization/path_hru.ini/soil.md) in path\_hru.ini; updated daily |
| Precipitation threshold | `2.54` in the test on `w%precip` | Built-in constant in mm; `w%precip` is the daily precipitation of the weather input or generator |

The following differences from the theory above apply in SWAT+ at this commit (from source reading).

* The threshold is a fixed 2.54 mm and cannot be changed by input. The test is on total daily precipitation, with no dependence on rainfall intensity.
* The wash-off fraction defaults to zero in the pathogen database structure, so a pathogen with no wash-off fraction entered is never washed off. A fraction above one is limited so that no more than the foliar amount is moved.
* The washed-off amount is added to the single surface-soil pool of the pathogen, so it is subject to percolation, runoff and die-off like any other soil amount. The rates of the following day start from this combined pool.
* The pathogen database row is chosen from the soil-plant initialization of the HRU and is the same for every pathogen in the loop, so the wash-off fraction of one row is applied to all pathogens. This is the same indexing behavior described on the die-off page.

### Related literature

The wash-off equation is carried over from the SWAT 2009 bacteria wash-off equations; no literature is cited for the SWAT+ form.

### Changes from SWAT 2009

SWAT 2009 gave separate equations 3:4.1.1 and 3:4.1.2 for the less persistent and persistent bacteria, each with its own wash-off fraction. SWAT+ applies one equation to every pathogen in the user-defined list, with the wash-off fraction taken from the pathogen database, and applies it to the foliage of each plant in the HRU separately. Wash-off moves the pathogen into the single surface-soil pool of the pathogen; SWAT+ does not keep the separate solution and sorbed pools of SWAT 2009. The changed equations have no fixed SWAT 2009 numbers in SWAT+ and are left unnumbered.
