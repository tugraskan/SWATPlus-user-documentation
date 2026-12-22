# Street Cleaning

Street sweeping removes accumulated solids from impervious surfaces and reduces the mass available for wash-off during the next runoff event. Parked vehicles and other obstructions limit the curb length a sweeper can reach. Equipment type, street loading, and whether the street is also flushed affect how much material a pass removes.

$$
S_{\text{after}} = S_{\text{before}}\left(1-f_{\text{av}} e_{\text{r}}\right)
\qquad \text{6:3.4.8}
$$

where:

- $S_{\text{after}}$ and $S_{\text{before}}$ are the solids per unit curb length after and before sweeping (kg per curb km).
- $f_{\text{av}}$ is the dimensionless fraction of curb length available for sweeping.
- $e_{\text{r}}$ is the dimensionless fraction of solids removed from the accessible curb.

Both fractions are between 0 and 1.

The [build-up/wash-off model](README.md) assumes fixed nutrient concentrations in the deposited solids. Under that assumption, removing part of the solids reduces all associated nutrient stocks by the same proportion. Field removal efficiencies can differ by constituent and sweeping program.

![Table 6:3-5. Example removal efficiencies from the street cleaner path.](../../../../.gitbook/assets/ua4.jpg)

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 6:3.4.8 Solids remaining after sweeping | $S_{\text{after}} = S_{\text{before}}\left(1-f_{\text{av}} e_{\text{r}}\right)$ | **Modified**. [hru_sweep.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_sweep.f90#L40-L50) retains the equation, but the local availability factor in [hru_sweep.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_sweep.f90#L26-L35) is zero. Suspected bug. |
| Effective age after sweeping | Not an equation | **Direct**. [hru_sweep.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_sweep.f90#L48-L50) inverts the build-up equation to represent the solids remaining. |
| Daily sweeping | Not an equation | **Not implemented**. [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L589-L596) dispatches by time step. Only the subdaily routine contains sweep calls. |
| Subdaily sweep timing | Not an equation | **Modified**. [hru_urbanhr.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urbanhr.f90#L124-L137) checks within non-wash-off intervals, and [hru_urbanhr.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urbanhr.f90#L147-L162) checks again when daily runoff is below 0.1 mm. |
| Scheduled activation | Not an equation | **Not implemented**. [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L478-L482) loads the factors without activating `isweep` or `phusw`. Both are initialized to zero in [allocate_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/allocate_parms.f90#L92-L93). Suspected bug. |
| Small residual cutoff | Not an equation | **Code-only safeguard**. [hru_sweep.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_sweep.f90#L44-L46) zeroes remaining solids below `1.e-6` kg per curb km. |

#### Schedule and call sites

[mgt_read_sweepops.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_read_sweepops.f90#L46-L49) reads the sweeping records. [read_mgtops.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/read_mgtops.f90#L175-L182) resolves the named `swep` operation to a database index. [mgt_operatn.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_operatn.f90#L46-L51) and [mgt_operatn.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_operatn.f90#L64-L72) dispatch scheduled operations on a calendar date or when the heat-unit threshold is exceeded. For a sweep operation, [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L478-L482) selects a plant slot and loads the two factors:

```fortran
          case ("swep")   !! street sweeping (only if iurban=2)
            ipl = Max(1, mgt%op2)
            sweepop = sweepop_db(mgt%op1)
            sweepeff = sweepop%eff
            fr_curb = sweepop%fr_curb
```

The calendar or heat-unit schedule dispatches the parameter assignment. A source search of the decision-table action routine in [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L108-L109) found no sweep case. The source-wide call search found only the subdaily urban routine calling `hru_sweep`. [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L589-L596) sends an urban HRU to the daily routine when there is one step per day. The daily build-up branch increments `twash` in dry conditions and contains no sweep call, as shown by [hru_urban.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L173-L179) and the daily wash-off path above it.

The first subdaily sweep check runs inside each interval that fails either wash-off condition in [hru_urbanhr.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urbanhr.f90#L87-L88). A positive day-of-year trigger takes precedence once the simulation reaches the specified date. When the latter is active, the routine tests the base heat-unit fraction for a non-growing plant and plant slot 1 for the growing case.

[hru_urbanhr.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urbanhr.f90#L129-L133)

```fortran
          if (isweep(j) > 0 .and. time%day >= isweep(j)) then
            call hru_sweep
          else if (phusw(j) > 0.0001) then
            if (pcom(j)%plcur(ipl)%gro == "n") then
              if (phubase(j) > phusw(j)) call hru_sweep
```

[hru_urbanhr.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urbanhr.f90#L135-L137)

```fortran
              if (pcom(j)%plcur(1)%phuacc > phusw(j)) call hru_sweep
            end if
          end if
```

[hru_urbanhr.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urbanhr.f90#L147-L162) repeats the date or heat-unit check after the interval loop when daily HRU surface runoff is strictly below 0.1 mm. On an otherwise wet day, the in-loop check can still be reached during intervals at or below 0.025 mm/h. The two checks use a day-of-year trigger `isweep` or a heat-unit trigger `phusw`. [allocate_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/allocate_parms.f90#L92-L93) initializes both to zero, and a source-wide search found no later assignments to either trigger. The scheduled `swep` operation sets factors but never activates those triggers (**disconnected scheduling path, suspected bug**).

#### Solids remaining after a sweep

[hru_sweep.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_sweep.f90#L40-L50) reconstructs the stored solids, applies the sweeping equation, zeroes tiny residuals, and converts the result back to an effective build-up age:

```fortran
!! calculate amount of dirt on streets prior to sweeping
      dirt = 0.
      dirt = urbdb(ulu)%dirtmx * twash(j) / (urbdb(ulu)%thalf +twash(j))

!! calculate reduced amount of solid built up on impervious areas
      dirt = dirt * (1. - fr_curb * sweepeff)
      if (dirt < 1.e-6) dirt = 0.

!! set time to correspond to lower amount of dirt
      twash(j) = 0.
      twash(j) = urbdb(ulu)%thalf * dirt / (urbdb(ulu)%dirtmx - dirt)
```

[hru_sweep.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_sweep.f90#L26-L35) imports `sweepeff` from the HRU module and declares a separate local `fr_curb` initialized to zero. The scheduled curb fraction is assigned to a local variable in [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L478-L482). The zero in the sweep routine makes the multiplier unity if a call is reached with finite inputs. The small-residual cutoff and the age conversion still execute (**unused curb-fraction input, suspected bug**).

Inputs and state used on this page:

- Scheduled sweep & timing: `op_typ = "swep"`, `op_data1`, `mon`, `day`, `hu_sch`. [`op_typ`](../../../../introduction-1/landuse-and-management/management.sch/op_typ.md), [`op_data1`](../../../../introduction-1/landuse-and-management/management.sch/op_data1.md) -> [`name_sweep`](../../../../introduction-1/management-practices/sweep.ops/name_sweep.md), [`mon`](../../../../introduction-1/landuse-and-management/management.sch/mon.md), [`day`](../../../../introduction-1/landuse-and-management/management.sch/day.md), [`hu_sch`](../../../../introduction-1/landuse-and-management/management.sch/hu_sch.md)
- Max solids & half-time: `urbdb(ulu)%dirtmx`, `%thalf`. [`dirt_max`](../../../../introduction-1/databases/urban.urb/dirt_max.md) and [`t_halfmax`](../../../../introduction-1/databases/urban.urb/t_halfmax.md) in `urban.urb` (kg/curb km, d)
- Urban dispatch & time step: `urb_ro`, `time%step`. [`urb_ro`](../../../../introduction-1/landuse-and-management/landuse.lum/urb_ro.md) and [`step`](../../../../introduction-1/simulation-settings/time.sim/step.md) (`step > 1` reaches `hru_urbanhr`)

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Solids before & after sweeping $S_{\text{before}}, S_{\text{after}}$ | `dirt` before/after `dirt * (1. - fr_curb * sweepeff)` | Computed in `hru_sweep` from `dirtmx`, `thalf`, and `twash` (kg per curb km) |
| Available curb fraction $f_{\text{av}}$ | Local `fr_curb = 0.` in `hru_sweep` | [`frac_curb`](../../../../introduction-1/management-practices/sweep.ops/frac_curb.md) read in `mgt_sched`, shadowed by zero local in `hru_sweep` |
| Solids removal efficiency $e_{\text{r}}$ | `sweepeff` (`sweepop%eff`) | [`swp_eff`](../../../../introduction-1/management-practices/sweep.ops/swp_eff.md) in `sweep.ops` via `mgt_sched` |

### Changes from SWAT 2009

The SWAT 2009 manual describes sweeping on days with surface runoff below 0.1 mm when build-up/wash-off is selected. SWAT+ places the calls in the subdaily build-up/wash-off routine. One check can occur on a wet day during a non-wash-off interval. In the current version, the scheduled operation and the sweep triggers are disconnected, and the removal calculation uses a zero curb fraction.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §6:3.4, Eq. 6:3.4.4 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Huber, W.C. and R.E. Dickinson. 1988. Storm water management model, version 4: user’s manual. U.S. Environmental Protection Agency, Athens, GA.
- Pitt, R. 1979. Demonstration of non-point pollution abatement through improved street cleaning practices. EPA-600/2-79-161 (NTIS PB80-108988), U.S. Environmental Protection Agency, Cincinnati, OH.
