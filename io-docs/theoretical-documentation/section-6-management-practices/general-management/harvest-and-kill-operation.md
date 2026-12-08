# Harvest & Kill Operation

Harvest and kill collects crop material and ends growth of the targeted plants. Harvest type determines which pool supplies the yield. Grain comes from accumulated seed, forage comes from standing shoots, and stover comes from existing surface residue. Tuber and peanut harvest use the root pool and perform their own residue transfers before the plant is reset.

After the harvest step, remaining aboveground material becomes surface residue.

$$
\Delta R_{\text{surf}} = A_{\text{left}}
$$

where $\Delta R_{\text{surf}}$ is the addition to surface residue (kg/ha) and $A_{\text{left}}$ is live aboveground material at the start of the kill step (kg/ha).

$$
\Delta R_{\text{root},\ell} = f_{\ell} B_{\text{left}}
$$

where $\Delta R_{\text{root},\ell}$ is the addition to belowground residue in soil layer $\ell$ (kg/ha), $f_{\ell}$ is the dimensionless root fraction in that layer, and $B_{\text{left}}$ is the live root pool at the start of the kill step (kg/ha). Layer $\ell$ is counted from the surface. Both transfers apply to dry biomass and the associated carbon, nitrogen, and phosphorus. See [Harvest Operation](harvest-operation.md) for yield calculations and [Kill/End of Growing Season](kill-end-of-growing-season.md) for the plant reset.

![](../../../.gitbook/assets/gm4.jpg)

### Source Code Implementation

#### Scheduling and operation inputs

In [management.sch](../../../introduction-1/landuse-and-management/management.sch/README.md), [mgt_operatn.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_operatn.f90#L46-L71) runs the current operation on a matching month and day or when a positive threshold is strictly exceeded. The heat-unit comparison uses the selected plant’s accumulated fraction while it is growing and the HRU base fraction otherwise. The plant slot defaults to the first when no slot is resolved. For [lum.dtl](../../../introduction-1/decision-tables/lum.dtl/README.md), [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L183-L190) evaluates conditions, and [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L99-L109) runs an action when a satisfied alternative enables it. The scheduled branch in [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L265-L304) requires a growing plant for harvest followed by kill. The automatic branch in [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L633-L685) matches a plant name or `all` without a growth check. Both branches attempt harvest only when total plant dry mass exceeds the operation minimum, then call the kill routine for the accepted plant even when no harvest routine ran. A scheduled `residue` operation also calls the residue routine for non-growing plants, with the targeting caveat below.

| Input | How SWAT+ uses it |
| --- | --- |
| [`op_typ`](../../../introduction-1/landuse-and-management/management.sch/op_typ.md), [`mon`](../../../introduction-1/landuse-and-management/management.sch/mon.md), [`day`](../../../introduction-1/landuse-and-management/management.sch/day.md), [`hu_sch`](../../../introduction-1/landuse-and-management/management.sch/hu_sch.md) | Select `hvkl` and schedule it by date or heat-unit threshold. |
| [`op_data1`](../../../introduction-1/landuse-and-management/management.sch/op_data1.md), [`op_data2`](../../../introduction-1/landuse-and-management/management.sch/op_data2.md), [`op_data3`](../../../introduction-1/landuse-and-management/management.sch/op_data3.md) | Plant name or `all`, named harvest record resolved in [read_mgtops.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/read_mgtops.f90#L78-L84), and efficiency override for residue removal. |
| [`act_typ`](../../../introduction-1/decision-tables/lum.dtl/act_typ.md), [`option`](../../../introduction-1/decision-tables/lum.dtl/option.md), [`fp`](../../../introduction-1/decision-tables/lum.dtl/fp.md), [`const`](../../../introduction-1/decision-tables/lum.dtl/const.md), [`const2`](../../../introduction-1/decision-tables/lum.dtl/const2.md) | Select `harvest_kill`, target a plant or `all`, name the harvest record resolved in [dtbl_lum_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/dtbl_lum_read.f90#L122-L128), supply residue efficiency, and set the action-count threshold (tested as count less than or equal to the truncated value). |
| [Operation name](../../../introduction-1/management-practices/harv.ops/name_harvops.md), [`harv_typ`](../../../introduction-1/management-practices/harv.ops/harv_typ.md), [`harv_idx`](../../../introduction-1/management-practices/harv.ops/harv_idx.md), [`harv_eff`](../../../introduction-1/management-practices/harv.ops/harv_eff.md), [`harv_bm_min`](../../../introduction-1/management-practices/harv.ops/harv_bm_min.md) | Select the harvest branch and provide its index, efficiency, and minimum biomass. |

#### Harvest dispatch and turnover

[mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L283-L298) shows the scheduled dispatch from residue through picker and the kill call after the minimum-biomass block.

```fortran
                      case ("residue")
                        harveff = mgt%op3
                        call mgt_harvresidue (j, ipl, harveff, iharvop)
                      case ("tree")
                      case ("tuber")
                        call mgt_harvtuber (j, ipl, iharvop)
                      case ("peanuts")
                        call mgt_harvtuber (j, ipl, iharvop)
                      case ("stripper")
                        call mgt_harvgrain (j, ipl, iharvop)
                      case ("picker")
                        call mgt_harvgrain (j, ipl, iharvop)
                    end select
                  end if

                  call mgt_killop (j, ipl)
```

| Equation or behavior | Status | SWAT+ implementation at 43ce5456 |
| --- | --- | --- |
| Yield from crop-specific pools | Modified | Biomass uses `hi_ovr * eff`. Grain, stripper, and picker collect from seed. Tuber and peanuts take the efficient fraction of root mass and route their own remaining aboveground and root pools before clearing them. Residue removal uses the surface pool present before kill. [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L275-L298), [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L655-L679), [mgt_harvbiomass.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvbiomass.f90#L37-L52), [mgt_harvgrain.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvgrain.f90#L39-L60), [mgt_harvtuber.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvtuber.f90#L40-L61), [mgt_harvtuber.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvtuber.f90#L97-L107), [mgt_harvresidue.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvresidue.f90#L45-L81) |
| Surface residue and layered root residue | Direct | [mgt_killop.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_killop.f90#L28-L44) adds the remaining aboveground pool to surface residue and apportions remaining root mass by layer. The operation uses the pools as left by harvest, including any inconsistencies in the biomass branch described in [Harvest Operation](harvest-operation.md). |
| Minimum biomass and plant reset | Code-only safeguard | The harvest gate uses a strict greater-than test. [mgt_killop.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_killop.f90#L51-L74) clears living pools and sets `gro` and `idorm` to `n`, `phuacc` to zero and the maturity-year counter to one. [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L639-L640) and [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L678-L685) record the automatic action's harvest day and last-killed crop. [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L271-L276) resets both day counters in the scheduled branch. |
| Tree harvest before kill | Not implemented | The `tree` branch is empty in [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L283-L298) and [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L663-L679), so it proceeds to kill without tree yield. Harvest-only dispatches `tree` to biomass harvest. The empty branch is a suspected omission. |
| Optional curve-number update from SWAT 2009 | Not implemented | The harvest-and-kill branches have no curve-number update. Automatic management can use the separate `cn_update` action. [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L1284-L1292) |
| Untargeted plants in the scheduled operation | Modified | Suspected bugs in [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L329-L341). The non-growing residue branch does not check the crop name, so its residue call can remove another plant's stover. The growing branch clears plant stress and heat-unit accumulation outside the name match, and resets the HRU's base heat-unit fraction. The automatic harvest-and-kill branch does not perform these extra resets. [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L651-L679), [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L703-L715) |
| Yield bookkeeping after dispatch | Modified | Suspected accounting bug. [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L275-L309) and [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L655-L690) accumulate `pl_yield` outside the harvest gate. A skipped harvest, empty tree branch, or residue-only call can carry earlier yield into plant and basin totals. The kill routine leaves the yield variable alone. [mgt_harvresidue.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvresidue.f90#L58-L85), [mgt_killop.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_killop.f90#L28-L74), [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L846-L848) |

### Changes from SWAT 2009

SWAT 2009 described removing a fraction of biomass based on the plant harvest index, placing the remainder in surface residue, and optionally updating the moisture condition II curve number. SWAT+ uses the selected harvest routine and distributes remaining root material by soil layer. Curve-number updates are separate actions. [SWAT 2009 Theoretical Documentation, p. 359](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=386).

### Related literature

**Tier A (original model documentation).** Neitsch et al. (2011), §6:1.4, describes the legacy harvest-and-kill sequence and curve-number option. The section presents the operation in prose. [References](../../references.md) · [TR-406, p. 359](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=386).
