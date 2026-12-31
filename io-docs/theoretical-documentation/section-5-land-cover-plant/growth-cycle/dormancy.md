# Dormancy

SWAT+ assumes trees, perennials, and cool season annuals can go dormant as the daylength nears the shortest or minimum daylength for the year. During dormancy, plants do not grow.

The beginning and end of dormancy are defined by a threshold daylength. The threshold daylength is calculated:

$$T_{DL,\text{thr}} = T_{DL,\text{mn}} + t_{\text{dorm}} \qquad \text{5:1.2.1}$$

where:

- $T_{DL,\text{thr}}$ is the threshold daylength to initiate dormancy (hr)
- $T_{DL,\text{mn}}$ is the minimum daylength at the location during the year (hr)
- $t_{\text{dorm}}$ is the dormancy threshold (hr)

When the daylength becomes shorter than $T_{DL,\text{thr}}$ in the fall, growing trees and perennials enter dormancy, as do cool season annuals that have not yet reached 75% of their potential heat units. Plants come out of dormancy once the daylength reaches $T_{DL,\text{thr}}$ again in the spring, and their accumulated heat units start again from zero. This applies to plants whose growth is triggered by temperature; plants triggered by moisture do not go dormant because of daylength.

The dormancy threshold, $t_{\text{dorm}}$, varies with latitude.

$$t_{\text{dorm}} = 1.0 \qquad \text{if } \phi > 40^{\circ} \text{ N or S} \qquad \text{5:1.2.2}$$

where:

- $t_{\text{dorm}}$ is the dormancy threshold (hr)
- $\phi$ is the latitude expressed as a positive value (degrees)

$$t_{\text{dorm}} = \frac{\phi - 20}{20} \qquad \text{if } 20^{\circ} \le \phi \le 40^{\circ} \text{ N or S} \qquad \text{5:1.2.3}$$

where:

- $t_{\text{dorm}}$ is the dormancy threshold (hr)
- $\phi$ is the latitude expressed as a positive value (degrees)

$$t_{\text{dorm}} = -1.0 \qquad \text{if } \phi < 20^{\circ} \text{ N or S} \qquad \text{5:1.2.4}$$

where:

- $t_{\text{dorm}}$ is the dormancy threshold (hr)
- $\phi$ is the latitude expressed as a positive value (degrees)

With a value of $-1.0$, the daylength never falls below the threshold, so plants in the tropics do not go dormant. A single value for the whole basin can be entered in place of the latitude-based threshold.

At the beginning of the dormant period for trees and perennials, the seed or fruit is converted to residue and the leaf area index is limited to the minimum value allowed for the species. Leaf fall of these plants is simulated separately from dormancy, as they approach maturity. The aboveground biomass of herbaceous perennials dies back to residue, part of its nitrogen and phosphorus is moved to the roots, and the leaf area index is set to zero. For cool season annuals, none of the biomass is converted to residue.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Threshold daylength | 5:1.2.1 | Implemented as a comparison: daylength minus $t_{\text{dorm}}$ against the minimum daylength; see known implementation issues below |
| Threshold by latitude | 5:1.2.2, 5:1.2.3 | Implemented |
| Low latitudes | 5:1.2.4 | Implemented with $-1.0$ |

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $T_{DL,\text{thr}}$ | `wgn_pms(iwgn)%daylmn + dormhr(j)` | Formed in the comparison; not stored |
| $T_{DL,\text{mn}}$ | `wgn_pms(iwgn)%daylmn` | Calculated from the [latitude](../../../introduction-1/climate/weather-wgn.cli/latitude.md) of the weather generator station |
| $t_{\text{dorm}}$ | `dormhr(j)`, copied from `wgn_pms(iwgn)%daylth` | [dorm_hr](../../../introduction-1/basin-1/parameters.bsn/dorm_hr.md), or the latitude rule when it is below 0.000001 |
| $\phi$ | `Abs(wgn(iwgn)%lat)` | [latitude](../../../introduction-1/climate/weather-wgn.cli/latitude.md) in weather-wgn.cli |

**Minimum daylength.** [cli_initwgn.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_initwgn.f90#L131-L133):

```fortran
      x1 = .4348 * Abs(lattan)
      if (x1 < 1.) x2 = Acos(x1)
      wgn_pms(iwgn)%daylmn = 7.6394 * x2
```

**Threshold.** [cli_initwgn.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_initwgn.f90#L136-L148):

```fortran
      if (bsn_prm%dorm_hr < 1.e-6) then
        dl = 0.
         if (Abs(wgn(iwgn)%lat) > 40.) then
          dl = 1.
         else if (Abs(wgn(iwgn)%lat) < 20.) then
          dl = -1.
         else
         dl = (Abs(wgn(iwgn)%lat) - 20.) / 20.
         end if
      else
         dl = bsn_prm%dorm_hr
      end if
      wgn_pms(iwgn)%daylth = dl
```

**Which plants are tested.** Only growing plants with a `temp_gro` [trigger](../../../introduction-1/databases/plants.plt/untitled-20.md) are tested each day. [pl_grow.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_grow.f90#L32-L37):

```fortran
        if (pcom(j)%plcur(ipl)%gro == "y") then
            idp = pcom(j)%plcur(ipl)%idplt
            if (pldb(idp)%trig == "temp_gro") then
              call pl_dormant
            end if
        end if
```

**Entering dormancy.** The rules depend on the [plant type](../../../introduction-1/databases/plants.plt/untitled-21.md). For `perennial`, which includes trees, the seed pool moves to residue, the heat unit fraction is set to zero, and LAI is capped at [lai_min](../../../introduction-1/databases/plants.plt/lai_min.md). [pl_dormant.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_dormant.f90#L29-L50):

```fortran
      if (pcom(j)%plcur(ipl)%idorm == "n" .and. wst(iwst)%weat%daylength - dormhr(j) < wgn_pms(iwgn)%daylmn) then

        !! beginning of temperature based perennial dormant period - above ground senescence
        if (pldb(idp)%typ == "perennial") then
          pcom(j)%plcur(ipl)%idorm = "y"

          !! subtract seed/fruit mass from pools
          seed_drop = pl_mass(j)%seed(ipl)
          pl_mass(j)%seed(ipl) = plt_mass_z
          pl_mass(j)%ab_gr(ipl) = pl_mass(j)%ab_gr(ipl) - seed_drop
          pl_mass(j)%tot(ipl) = pl_mass(j)%tot(ipl) - seed_drop

          !! add seed/fruit mass to residue pool
          pl_mass(j)%abg_rsd(ipl) = pl_mass(j)%abg_rsd(ipl) + seed_drop
          pl_mass(j)%abg_rsd_tot = pl_mass(j)%abg_rsd_tot + seed_drop

          pcom(j)%plcur(ipl)%idorm = "y"
          pcom(j)%plcur(ipl)%phuacc = 0.
          pcom(j)%plstr(ipl)%strsw = 1.
          !! cap winter LAI at lai_min - only acts if autumn senescence did not finish (issue #245)
          pcom(j)%plg(ipl)%lai = min (pcom(j)%plg(ipl)%lai, pldb(idp)%alai_min)
        end if   ! beginning of dormancy for perennial
```

A cool season annual of type `cold_annual` becomes dormant only while its heat unit fraction is below 0.75. Type `cold_annual_tuber` has no dormancy rule. [pl_dormant.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_dormant.f90#L79-L85):

```fortran
        !! beginning of cool season annual dormant period
        if (pldb(idp)%typ == "cold_annual") then
          if (pcom(j)%plcur(ipl)%phuacc < 0.75) then
            pcom(j)%plcur(ipl)%idorm = "y"
            pcom(j)%plstr(ipl)%strsw = 1.
          end if
        end if  ! beginning of cool season annual dormant period
```

For `herb_perennial`, the [entry rules](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_dormant.f90#L53-L77) add the aboveground biomass to residue and 60% of its N and P to the roots, and set LAI to zero.

**Leaving dormancy.** [pl_dormant.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_dormant.f90#L89-L105):

```fortran
      !! check if end of dormant period
      if (pcom(j)%plcur(ipl)%idorm == "y" .and. wst(iwst)%weat%daylength - dormhr(j) >=   &
                                                                wgn_pms(iwgn)%daylmn) then
        if (pldb(idp)%typ == "perennial" .or. pldb(idp)%typ == "herb_perennial") then
          !! end of perennial dormant period
          pcom(j)%plcur(ipl)%idorm = "n"
          pcom(j)%plcur(ipl)%phuacc = 0.
          pcom(j)%plg(ipl)%d_senes = 0
        end if

        !! end of cool season annual dormant period
        if (pldb(idp)%typ == "cold_annual") then
          pcom(j)%plcur(ipl)%idorm = "n"
          pcom(j)%plcur(ipl)%phuacc = 0.
        end if

      end if    ! end of dormant period
```

**Start of the simulation.** Every plant that is growing at the start is made dormant if the daylength test is met, whatever its type or trigger. The test runs before the simulation date is set, so it uses [day 0](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/time_control.f90#L98), a late December daylength, whatever the start date. [hydro_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hydro_init.f90#L118-L124):

```fortran
      do ipl = 1, pcom(j)%npl
        if (pcom(j)%plcur(ipl)%gro == "y" .and. daylength - dormhr(j) < wgn_pms(iwgn)%daylmn) then
          pcom(j)%plcur(ipl)%idorm = "y"
        else
          pcom(j)%plcur(ipl)%idorm = "n"
        end if
      end do
```

**Water use while dormant.** Dormant plants do not grow or take up nutrients, but a growing plant with leaf area [still takes up water](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_community.f90#L104-L110).

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (2)</summary>

* **Herbaceous perennial biomass counted twice:** On entering dormancy, the aboveground biomass of a `herb_perennial` is added to residue and 60% of its N and P to the roots, but it is not removed from the plant ([`pl_dormant.f90#L56-L77`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_dormant.f90#L56-L77)) (from source reading).
* **Plants dormant from the start:** The start-of-simulation test uses a late December daylength and does not check the plant type or trigger ([`hydro_init.f90#L118-L124`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hydro_init.f90#L118-L124)). North of about 20° latitude, a warm season annual, a `cold_annual_tuber`, or a moisture-triggered plant that starts as growing is therefore dormant with no daylength rule to release it; it does not grow until a later operation or rule restarts it. A temperature-triggered perennial or cool season annual in a run that starts in summer is released on the first day, which sets its initial heat unit fraction to zero (from source reading).

</details>

### Changes from SWAT 2009

- The threshold below 20° latitude is $-1.0$ instead of $0.0$.
- Only plants with a temperature growth trigger go dormant on daylength.
- Cool season annuals go dormant only before 75% of their potential heat units.
- Dormancy no longer removes a fixed fraction of tree or perennial biomass.

| SWAT 2009 variable (file) | SWAT+ |
| --- | --- |
| SUB_LAT (.sub) | [latitude](../../../introduction-1/climate/weather-wgn.cli/latitude.md) in weather-wgn.cli |
| IDC (crop.dat) | [plnt_typ](../../../introduction-1/databases/plants.plt/untitled-21.md) and [gro_trig](../../../introduction-1/databases/plants.plt/untitled-20.md) in plants.plt |
| ALAI_MIN (crop.dat) | [lai_min](../../../introduction-1/databases/plants.plt/lai_min.md) in plants.plt |
| BIO_LEAF (crop.dat) | Not used at dormancy; see [bm_dieoff](../../../introduction-1/databases/plants.plt/bm_dieoff.md) |

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 5:1.2, Equations 5:1.2.1–5:1.2.4, pp. 310–311. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=336)
