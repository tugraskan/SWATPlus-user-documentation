# Burn Operation

A burn operation removes a specified fraction of surface soil humus, surface plant residue, and live aboveground plant biomass. SWAT+ accounts for the carbon removed from these three pools as separate emission fluxes, reduces organic nitrogen accordingly, and returns non-volatilized phosphorus from burned surface humus and residue to the top-layer passive humus pool. A fire-specific increment to the moisture-condition-II runoff curve number represents increased surface runoff potential after fire.

### Biomass and Nutrient Accounting

Each affected organic pool is reduced by the same burn fraction in a single application:

$$
X_{\text{burned}} = f_{\text{burn}}\,X_{\text{before}}, \qquad X_{\text{after}} = (1 - f_{\text{burn}})\,X_{\text{before}}
$$

where:

* $X_{\text{burned}}$ is the pool mass removed by burning (kg/ha of dry matter, C, N, or P),
* $X_{\text{after}}$ is the pool mass remaining after burning (kg/ha of dry matter, C, N, or P),
* $X_{\text{before}}$ is the pool mass before burning (kg/ha of dry matter, C, N, or P), and
* $f_{\text{burn}}$ is the burn fraction (dimensionless).

Phosphorus removed from surface humus and surface residue is returned to the passive (stable) humus phosphorus pool in the surface soil layer:

$$
P_{\text{humus,new}} = (1 - f_{\text{burn}})\,P_{\text{humus,old}} + P_{\text{humus,burned}} + P_{\text{residue,burned}}
$$

where:

* $P_{\text{humus,new}}$ is the surface passive humus phosphorus stock after the burn (kg P/ha),
* $P_{\text{humus,old}}$ is the surface passive humus phosphorus stock before the burn (kg P/ha),
* $f_{\text{burn}}$ is the burn fraction (dimensionless),
* $P_{\text{humus,burned}}$ is the phosphorus removed from surface slow and passive humus pools (kg P/ha), and
* $P_{\text{residue,burned}}$ is the phosphorus removed from all plants' surface residues (kg P/ha).

### Runoff Curve Number

The burn adds a fixed increment to the current moisture-condition-II runoff curve number and caps the result at 98:

$$
CN_{\text{new}} = \min\!\left(98,\;CN_{\text{old}} + \Delta CN\right)
$$

where:

* $CN_{\text{new}}$ is the moisture-condition-II curve number after burning (dimensionless),
* $CN_{\text{old}}$ is the moisture-condition-II curve number before burning (dimensionless), and
* $\Delta CN$ is the fire-induced curve number increment (dimensionless).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Fractional pool removal and C emissions | Unnumbered | Direct in [`pl_burnop.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_burnop.f90#L45-L70); live `tot` is not updated inside `pl_burnop`. |
| Passive humus P return | Unnumbered | Direct for humus and residue P in [`pl_burnop.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_burnop.f90#L45-L73); live-shoot P is omitted from `burn_p`. |
| Curve number increment | Unnumbered | Direct with `98.0` cap in [`pl_burnop.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_burnop.f90#L33-L38). |

#### Dispatch and pool updates

Scheduled `burn` operations ([`mgt_sched.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L466-L476)) call `pl_burnop` once per event. In contrast, decision-table `burn` actions ([`actions.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L1263-L1282)) call the HRU-wide `pl_burnop` inside a loop over `ipl = 1, pcom(j)%npl` while both routines share the module-level `ipl` ([`pl_burnop.f90#L16`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_burnop.f90#L16)), burning the entire HRU repeatedly and corrupting the outer loop index.

[`pl_burnop.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_burnop.f90#L33-L38)

```fortran
      !!update curve number
      cnop = cn2(j) + fire_db(iburn)%cn2_upd
      if (cnop > 98.0) then
        cnop = 98.0
      end if
      call curno(cnop, j)
```

[`pl_burnop.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_burnop.f90#L45-L49)

```fortran
      pl_burn = fire_db(iburn)%fr_burn * (soil1(j)%hs(1) + soil1(j)%hp(1))
      soil1(j)%hs(1) = (1. - fire_db(iburn)%fr_burn) * soil1(j)%hs(1)
      soil1(j)%hp(1) = (1. - fire_db(iburn)%fr_burn) * soil1(j)%hp(1)
      burn_p = burn_p + pl_burn%p                          ! + humus P
      hsc_d(j)%emit_c = hsc_d(j)%emit_c + pl_burn%c        ! burned humus C -> soil carbon emission
```

[`pl_burnop.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_burnop.f90#L52-L73)

```fortran
      do ipl = 1, pcom(j)%npl

        !! burn this plant's surface residue; C -> residue emission, P returns to humus
        pl_burn = fire_db(iburn)%fr_burn * pl_mass(j)%abg_rsd(ipl)
        pl_mass(j)%abg_rsd(ipl) = pl_mass(j)%abg_rsd(ipl) - pl_burn
        pl_mass(j)%abg_rsd_tot = pl_mass(j)%abg_rsd_tot - pl_burn      ! decrement total by burned (was: overwrite with one plant)
        hrc_d(j)%emit_c = hrc_d(j)%emit_c + pl_burn%c          ! burned residue C -> residue carbon emission
        burn_p = burn_p + pl_burn%p                            ! + surface residue P

        !! burn all above ground plant components
        pl_burn = fire_db(iburn)%fr_burn * pl_mass(j)%ab_gr(ipl)
        pl_mass(j)%ab_gr(ipl) = (1. - fire_db(iburn)%fr_burn) * pl_mass(j)%ab_gr(ipl)
        pl_mass(j)%stem(ipl) = (1. - fire_db(iburn)%fr_burn) * pl_mass(j)%stem(ipl)
        pl_mass(j)%leaf(ipl) = (1. - fire_db(iburn)%fr_burn) * pl_mass(j)%leaf(ipl)
        pl_mass(j)%seed(ipl) = (1. - fire_db(iburn)%fr_burn) * pl_mass(j)%seed(ipl)
        !! burned above-ground plant C -> plant carbon emission
        hpc_d(j)%emit_c = hpc_d(j)%emit_c + pl_burn%c

      end do     ! npl loop

      !! return all burned (non-volatilized) P to the stable humus P pool - single update point
      soil1(j)%hp(1)%p = soil1(j)%hp(1)%p + burn_p
```

The source comment labels `soil1(j)%hp(1)%p` as stable humus P; in `cswat == 2`, `hp(1)` is the layer-1 passive humus pool. Notice also that burned live-shoot phosphorus (`pl_burn%p` at line 62) is never added to `burn_p`, no separate gaseous-N emission flux is tracked, and `pl_mass(j)%tot(ipl)` is not adjusted during lines 62–68. The nested-loop and live-shoot P defects are logged in [Model issues](../../../../MODEL_ISSUES.md).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $X_{\text{before}}$, $X_{\text{burned}}$, $X_{\text{after}}$ | `hs(1)`, `hp(1)`, `abg_rsd(ipl)`, `ab_gr`, `stem`, `leaf`, `seed` (`pl_burn`) | Surface humus, surface residue, and aboveground pools in [`pl_burnop.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_burnop.f90#L45-L68) |
| $f_{\text{burn}}$ | `fire_db(iburn)%fr_burn` | [frac_burn](../../../introduction-1/management-practices/fire.ops/frac_burn.md) in `fire.ops` |
| $P_{\text{humus,old}}$, $P_{\text{humus,new}}$ | `soil1(j)%hp(1)%p` (before and after burn) | Layer-1 passive humus P pool |
| $P_{\text{humus,burned}}$ | `pl_burn%p` at [`#L48`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_burnop.f90#L48) | Burned `hs(1) + hp(1)` phosphorus |
| $P_{\text{residue,burned}}$ | Sum of `pl_burn%p` at [`#L59`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_burnop.f90#L59) | Burned `abg_rsd(ipl)` phosphorus across plants |
| $CN_{\text{old}}$, $CN_{\text{new}}$ | `cn2(j)`, `cnop` (passed to `curno`) | Moisture-condition-II curve number (`98.0` upper cap) |
| $\Delta CN$ | `fire_db(iburn)%cn2_upd` | [chg_cn2](../../../introduction-1/management-practices/fire.ops/chg_cn2.md) in `fire.ops` |

### Changes from SWAT 2009

* Adds a dedicated burn operation (absent from SWAT 2009 Chapter 6:1) supporting fractional removal of surface humus, surface residue, and aboveground biomass, explicit carbon-emission accounting across three pools, passive-humus phosphorus return, and a fire-specific curve number increment.
* Supports triggering burns through either ordered management schedules or decision-table actions.

### Related literature

* Arnold, J. G., K. Bieger, M. J. White, R. Srinivasan, J. D. Dunbar, and P. M. Allen. (2018). Use of decision tables to simulate management in SWAT+. *Water*, 10(6), 713. [DOI](https://doi.org/10.3390/w10060713)
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Chapter 6:1, p. 355. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=382)
