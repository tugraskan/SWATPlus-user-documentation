# Street Cleaning

Street cleaning removes accumulated solids from impervious surfaces and lowers the mass available for wash-off during the next runoff event. Parked vehicles and other obstacles restrict the fraction of curb length a sweeper can reach, while equipment type, surface loading, and flushing govern removal efficiency. Although street sweeping is often expected to improve runoff quality, U.S. Environmental Protection Agency (1983) studies found limited impact unless sweeping occurs daily.

Following Huber and Dickinson (1988), solids remaining after a sweeping pass on a dry day (less than 0.1 mm of surface runoff) are given by:

$$
S_{\text{after}} = S_{\text{before}}\left(1 - f_{\text{av}} e_{\text{r}}\right)
\qquad \text{6:3.4.4}
$$

where:

* $S_{\text{after}}$ is the solids mass remaining per unit curb length after sweeping (kg per curb km),
* $S_{\text{before}}$ is the solids mass per unit curb length prior to sweeping (kg per curb km),
* $f_{\text{av}}$ is the fraction of curb length available for sweeping (0 to 1, dimensionless), and
* $e_{\text{r}}$ is the removal efficiency of the sweeping equipment along the accessible curb (0 to 1, dimensionless).

Because the [build-up/wash-off model](README.md) assigns fixed nutrient concentrations to deposited solids, sweeping reduces associated nutrient stocks by the same fraction as solids. In field measurements, removal efficiencies vary by constituent and are typically higher for particulates than for nitrogen or phosphorus (Pitt, 1979).

**Table 6:3-5.** Removal efficiencies (fraction removed) from the street cleaner path (from Pitt, 1979; Neitsch et al., 2011, p. 390).

| Street Cleaning Program and Surface Loading | Total Solids | $\text{BOD}_{5}$ | COD | KN | $\text{PO}_{4}$ | Pesticides |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Vacuum Street Cleaner (5.5–55 kg/curb km), 1 pass | 0.31 | 0.24 | 0.16 | 0.26 | 0.08 | 0.33 |
| Vacuum Street Cleaner (5.5–55 kg/curb km), 2 passes | 0.45 | 0.35 | 0.22 | 0.37 | 0.12 | 0.50 |
| Vacuum Street Cleaner (5.5–55 kg/curb km), 3 passes | 0.53 | 0.41 | 0.27 | 0.45 | 0.14 | 0.59 |
| Vacuum Street Cleaner (55–280 kg/curb km), 1 pass | 0.37 | 0.29 | 0.21 | 0.31 | 0.12 | 0.40 |
| Vacuum Street Cleaner (55–280 kg/curb km), 2 passes | 0.51 | 0.42 | 0.29 | 0.46 | 0.17 | 0.59 |
| Vacuum Street Cleaner (55–280 kg/curb km), 3 passes | 0.58 | 0.47 | 0.35 | 0.51 | 0.20 | 0.67 |
| Vacuum Street Cleaner (280–2820 kg/curb km), 1 pass | 0.48 | 0.38 | 0.33 | 0.43 | 0.20 | 0.57 |
| Vacuum Street Cleaner (280–2820 kg/curb km), 2 passes | 0.60 | 0.50 | 0.42 | 0.54 | 0.25 | 0.72 |
| Vacuum Street Cleaner (280–2820 kg/curb km), 3 passes | 0.63 | 0.52 | 0.44 | 0.57 | 0.26 | 0.75 |
| Mechanical Street Cleaner (50–500 kg/curb km), 1 pass | 0.54 | 0.40 | 0.31 | 0.40 | 0.20 | 0.40 |
| Mechanical Street Cleaner (50–500 kg/curb km), 2 passes | 0.75 | 0.58 | 0.48 | 0.58 | 0.35 | 0.60 |
| Mechanical Street Cleaner (50–500 kg/curb km), 3 passes | 0.85 | 0.69 | 0.59 | 0.69 | 0.46 | 0.72 |
| Flusher | 0.30 | *a* | *a* | *a* | *a* | *a* |
| Mechanical Street Cleaner followed by a Flusher | 0.80 | *b* | *b* | *b* | *b* | *b* |

*a*: efficiency fraction estimated 0.15 to 0.40. *b*: efficiency fraction estimated 0.35 to 1.00.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Solids remaining after sweeping $S_{\text{after}}$ | 6:3.4.4 | Modified in [`hru_sweep.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_sweep.f90#L40-L50); shadows `fr_curb` with a zero local variable (`#L34`). |
| Effective buildup age after sweeping | Direct | [`hru_sweep.f90#L48-L50`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_sweep.f90#L48-L50) inverts the buildup curve to update `twash(j)`. |
| Daily sweeping | Not implemented | [`hru_control.f90#L589-L596`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L589-L596) routes single-step runs to `hru_urban`, which contains no `hru_sweep` call. |
| Subdaily sweep timing | Modified | [`hru_urbanhr.f90#L128-L138`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urbanhr.f90#L128-L138) checks inside non-wash-off steps (even on wet days); [`#L147-L162`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urbanhr.f90#L147-L162) checks again when `surfq(j) < 0.1` mm. |
| Scheduled activation (`swep`) | Not implemented | [`mgt_sched.f90#L478-L482`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L478-L482) loads factors without setting `isweep` or `phusw`, which stay `0` from [`allocate_parms.f90#L92-L93`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/allocate_parms.f90#L92-L93). |
| Small-residual cutoff | Code-only safeguard | [`hru_sweep.f90#L46`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_sweep.f90#L46) zeroes remaining solids below `1.e-6` kg per curb km. |

#### Schedule, call sites, and sweep routine

[`mgt_read_sweepops.f90#L46-L49`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_read_sweepops.f90#L46-L49) reads `sweep.ops`, and [`read_mgtops.f90#L175-L182`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/read_mgtops.f90#L175-L182) resolves named `swep` operations. When dispatched on a schedule, [`mgt_sched.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L478-L482) assigns the two parameters without setting `isweep` or `phusw`:

[`mgt_sched.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L478-L482)

```fortran
          case ("swep")   !! street sweeping (only if iurban=2)
            ipl = Max(1, mgt%op2)
            sweepop = sweepop_db(mgt%op1)
            sweepeff = sweepop%eff
            fr_curb = sweepop%fr_curb
```

Only [`hru_urbanhr.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urbanhr.f90#L129-L137) calls `hru_sweep` (both inside non-wash-off steps and after the loop when `surfq(j) < 0.1` mm at [`#L148-L162`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urbanhr.f90#L148-L162)):

[`hru_urbanhr.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urbanhr.f90#L129-L137)

```fortran
          if (isweep(j) > 0 .and. time%day >= isweep(j)) then
            call hru_sweep
          else if (phusw(j) > 0.0001) then
            if (pcom(j)%plcur(ipl)%gro == "n") then
              if (phubase(j) > phusw(j)) call hru_sweep
            else
              if (pcom(j)%plcur(1)%phuacc > phusw(j)) call hru_sweep
            end if
          end if
```

Inside [`hru_sweep.f90#L26-L35`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_sweep.f90#L26-L35), `fr_curb` is declared as a local variable initialized to `0.` rather than imported from `hru_module`, so Eq. 6:3.4.4 would leave `dirt` unchanged even if called:

[`hru_sweep.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_sweep.f90#L40-L50)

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

These disconnected scheduling triggers and the shadowed zero `fr_curb` variable are recorded in [MODEL_ISSUES.md](../../../../../MODEL_ISSUES.md).

#### Input parameter mapping

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Solids before and after sweeping $S_{\text{before}}, S_{\text{after}}$ | `dirt` | Computed from `dirtmx`, `thalf`, and `twash` (kg per curb km) |
| Available curb fraction $f_{\text{av}}$ | Local `fr_curb = 0.` in `hru_sweep` | Input ([frac_curb](../../../../introduction-1/management-practices/sweep.ops/frac_curb.md)), shadowed locally |
| Solids removal efficiency $e_{\text{r}}$ | `sweepeff` (`sweepop%eff`) | Input ([swp_eff](../../../../introduction-1/management-practices/sweep.ops/swp_eff.md)) |
| Scheduled sweep and timing | `op_typ = "swep"`, `op_data1`, `mon`, `day`, `hu_sch` | Input ([op_typ](../../../../introduction-1/landuse-and-management/management.sch/op_typ.md), [op_data1](../../../../introduction-1/landuse-and-management/management.sch/op_data1.md), [name_sweep](../../../../introduction-1/management-practices/sweep.ops/name_sweep.md), [mon](../../../../introduction-1/landuse-and-management/management.sch/mon.md), [day](../../../../introduction-1/landuse-and-management/management.sch/day.md), [hu_sch](../../../../introduction-1/landuse-and-management/management.sch/hu_sch.md)) |
| Max solids and half-time | `urbdb(ulu)%dirtmx`, `%thalf` | Input ([dirt_max](../../../../introduction-1/databases/urban.urb/dirt_max.md), [t_halfmax](../../../../introduction-1/databases/urban.urb/t_halfmax.md)) |
| Urban dispatch and time step | `urb_ro`, `time%step` | Input ([urb_ro](../../../../introduction-1/landuse-and-management/landuse.lum/urb_ro.md), [step](../../../../introduction-1/simulation-settings/time.sim/step.md)) |

### Changes from SWAT 2009

* SWAT 2009 executed street sweeping on days with less than 0.1 mm of surface runoff when build-up/wash-off was selected.
* SWAT+ places sweep checks inside the subdaily build-up/wash-off routine (both on qualifying non-wash-off steps and after the step loop when daily runoff is below 0.1 mm) and stores sweeper parameters in a reusable sweeping-operations database.
* Legacy SWAT 2009 build-up/wash-off and sweeping inputs from Table 6:3-6 (Neitsch et al., 2011, p. 391) are preserved below for reference:

| Variable Name | Definition | Input File |
| --- | --- | --- |
| IURBAN | Urban simulation code | .mgt |
| URBLU | Urban land type identification number from urban database | .mgt |
| DIRTMX | $S_{\max}$: maximum solids allowed to build up on impervious areas (kg/curb km) | urban.dat |
| THALF | $t_{\text{half}}$: days for solids on impervious area to build up from 0 to $\frac{1}{2} S_{\max}$ | urban.dat |
| URBCOEF | $c_{\text{w}}$: wash-off coefficient (1/mm) | urban.dat |
| CURBDEN | Curb length density in urban land type (km/ha) | urban.dat |
| TNCONC | Concentration of total nitrogen in suspended solid load (mg N/kg) | urban.dat |
| TPCONC | Concentration of total phosphorus in suspended solid load (mg P/kg; printed as mg N/kg in TR-406) | urban.dat |
| TNO3CONC | Concentration of nitrate in suspended solid load (mg N/kg) | urban.dat |
| SWEEPEFF | $e_{\text{r}}$: removal efficiency of sweeping equipment | .mgt |
| FR_CURB | $f_{\text{av}}$: fraction of curb length that is sweepable | .mgt |

### Related literature

* Neitsch et al. (2011), Section 6:3.4.1, Eq. 6:3.4.4, and Tables 6:3-5 and 6:3-6, pp. 389–391, presents the sweeping equation, example efficiencies, and legacy inputs. Included in the [theory references](../../../references.md). [SWAT 2009 Theoretical Documentation, pp. 389–391](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=416).
* Huber and Dickinson (1988), Pitt (1979), and U.S. Environmental Protection Agency (1983) are cited for the sweeping equation, removal efficiencies, and frequency findings (included in the [theory references](../../../references.md)).
