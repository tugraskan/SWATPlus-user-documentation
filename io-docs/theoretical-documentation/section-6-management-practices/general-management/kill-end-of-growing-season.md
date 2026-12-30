# Kill/End of Growing Season

The kill operation terminates plant growth and converts the targeted plant's standing biomass to residue. Leaves, stems, and other aboveground material are added to the surface residue pool, while dead roots enter the soil layers they occupied. Both transfers carry the plant's associated organic carbon, nitrogen, and phosphorus.

Aboveground live material becomes surface residue:

$$
\Delta R_{\text{surf}} = A
$$

where:

* $\Delta R_{\text{surf}}$ is the mass added to surface residue (kg/ha), and
* $A$ is the live aboveground biomass immediately before kill (kg/ha).

Live root material is distributed into belowground soil residue pools according to each soil layer's root fraction:

$$
\Delta R_{\text{root},\ell} = f_{\ell}\,B
$$

where:

* $\Delta R_{\text{root},\ell}$ is the mass added to belowground residue in soil layer $\ell$ (kg/ha),
* $f_{\ell}$ is the fraction of total roots residing in soil layer $\ell$ (dimensionless), and
* $B$ is the live root biomass immediately before kill (kg/ha).

When effective rooting depth is near zero, all root material is assigned to the first soil layer. Following these transfers, the plant's living pools, canopy, and seasonal growth state are cleared, while surface residue and buried roots remain available for decomposition.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Surface residue addition | Unnumbered | Direct transfer of `ab_gr` to `abg_rsd` in [`mgt_killop.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_killop.f90#L31-L38). |
| Layered root residue addition | Unnumbered | Direct distribution of `root` by `rtfr(ly)` in [`mgt_killop.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_killop.f90#L40-L44); deepest-layer root fraction calculation in [`pl_rootfr.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_rootfr.f90#L50-L82) subtracts full layer thickness. |

#### Scheduling and dispatch

Scheduled `kill` operations ([`mgt_operatn.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_operatn.f90#L46-L85), [`mgt_sched.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L244-L263)) require `gro == "y"` and match `op_data1` or `"all"`. Decision-table `kill` actions ([`actions.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L602-L630)) match `option` or `"all"` without checking `gro`, set `days_kill = 1` before plant matching, and record `last_kill`. Both callers reset `phuacc = 0.` outside the crop-name match (`mgt_sched` [`#L262`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L262), `actions` [`#L624-L625`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L624-L625), where `actions` also zeroes HRU-wide `phubase`). In `mgt_out.txt` logging, `mgt_sched` prints shared `pl_yield%m` (cleared later at [`hru_control.f90#L848`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L848)), `actions` prints local `yield` (`0.`), and both print `plstr(ipl)%sum_*` after `mgt_killop` has already cleared `plstr`.

#### Residue transfer and plant reset

[`mgt_killop.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_killop.f90#L31-L44) transfers aboveground and root pools (including C, N, and P), then zeroes all living pools, transfers plant foliar and internal pesticides to soil layer 1 (`#L59-L64`), and resets growth, stress, and phenology state (`#L66-L74`). Note two suspected defects tracked in [Model issues](../../../../MODEL_ISSUES.md): for tuber crops with a separate `seed` pool partitioned outside `ab_gr` and `root`, `mgt_killop` zeroes `seed` without transferring it; and when rooting depth ends inside a soil layer, [`pl_rootfr.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_rootfr.f90#L50-L82) subtracts the full layer thickness `soil(j)%phys(ly)%thick` from the clipped bottom depth `cum_rd` (shifting the upper integration limit upward and distorting layer shares). Below `1.e-6` mm rooting depth, [`pl_rootfr.f90#L32-L35`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_rootfr.f90#L32-L35) sets `rtfr(1) = 1.`.

[`mgt_killop.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_killop.f90#L31-L44)

```fortran
      !! add above ground biomass to surface residue pools
      pl_mass(j)%abg_rsd(ipl) = pl_mass(j)%abg_rsd(ipl) + pl_mass(j)%ab_gr(ipl)

      !! update total surface residue pool
      pl_mass(j)%abg_rsd_tot = orgz
      do npl = 1, pcom(j)%npl
        pl_mass(j)%abg_rsd_tot = pl_mass(j)%abg_rsd_tot + pl_mass(j)%abg_rsd(npl)
      end do

      !! add dead roots to soil residue pools
      do ly = 1, soil(j)%nly
        soil1(j)%pl(ipl)%rsd(ly)%blg = soil1(j)%pl(ipl)%rsd(ly)%blg + pcom(j)%plg(ipl)%rtfr(ly)  &
                                                                  * pl_mass(j)%root(ipl)
      end do
```

[`mgt_killop.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_killop.f90#L66-L74)

```fortran
      !! reset plant variables
      call plg_zero (pcom(j)%plg(ipl))
      pcom(j)%plm(ipl) = plmz
      pcom(j)%plstr(ipl) = plstrz
      !! can't reset entire plcur - harv_num can't be zero'd
      pcom(j)%plcur(ipl)%gro = "n"
      pcom(j)%plcur(ipl)%idorm = "n"
      pcom(j)%plcur(ipl)%phuacc = 0.
      pcom(j)%plcur(ipl)%curyr_mat = 1
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $\Delta R_{\text{surf}}$ | Addition to `pl_mass(j)%abg_rsd(ipl)` | Computed in [`mgt_killop.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_killop.f90#L32) |
| $A$ | `pl_mass(j)%ab_gr(ipl)` | Live aboveground mass immediately before kill |
| $\Delta R_{\text{root},\ell}$ | Addition to `soil1(j)%pl(ipl)%rsd(ly)%blg` | Computed in [`mgt_killop.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_killop.f90#L41-L44) |
| $f_{\ell}$ | `pcom(j)%plg(ipl)%rtfr(ly)` | Layer root fraction from `pl_rootfr` ([`mgt_killop.f90#L29`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_killop.f90#L29)) |
| $B$ | `pl_mass(j)%root(ipl)` | Live root mass immediately before kill |

### Changes from SWAT 2009

* Distinguishes aboveground surface residue from belowground root residue distributed across soil layers by root fraction.
* Supports targeting individual species within a multi-plant community (or all species) via scheduled operations or decision-table actions.
* Moves foliar and internal plant pesticides associated with the killed plant into soil layer 1.

Table 6:1-5: SWAT 2009 kill variables mapped to SWAT+ equivalents (replaces legacy Table 6:1-5 image).

| SWAT 2009 variable (`.mgt`) | SWAT+ field | Origin |
| --- | --- | --- |
| `MONTH/DAY` or `HUSC` | `mon`/`day` or `hu_sch` | `management.sch` (`mgt_operatn`) |
| `MGT_OP = 8` | `op_typ = kill` (or `kill` action) | `management.sch` or `lum.dtl` |

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §6:1.5, Table 6:1-5, p. 360. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=387)
