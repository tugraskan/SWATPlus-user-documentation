# Kill/End of Growing Season

A kill operation terminates growth and transfers the targeted plant's standing material to residue. Leaves, stems, and other aboveground material are added to surface residue. Dead roots enter the soil layers they occupied. The same transfers carry the carbon, nitrogen, and phosphorus in the plant tissue.

$$
\Delta R_{\text{surf}} = A
$$

where $\Delta R_{\text{surf}}$ is the addition to surface residue (kg/ha) and $A$ is aboveground material immediately before kill (kg/ha).

$$
\Delta R_{\text{root},\ell} = f_{\ell} B
$$

where $\Delta R_{\text{root},\ell}$ is the addition to belowground residue in soil layer $\ell$ (kg/ha), $f_{\ell}$ is the dimensionless root fraction in that layer, and $B$ is root material immediately before kill (kg/ha). Layer $\ell$ is counted from the surface. Where root depth is effectively zero, all root material is assigned to the first soil layer.

The operation ends growth for the selected plants and clears their current canopy and season development. Surface residue and buried roots remain available for decomposition.

![](../../../.gitbook/assets/gm5.jpg)

### Source Code Implementation

#### Scheduling and operation inputs

In [management.sch](../../../introduction-1/landuse-and-management/management.sch/README.md), [mgt_operatn.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_operatn.f90#L46-L71) runs the current operation on a matching month and day or when a positive threshold is strictly exceeded. The heat-unit comparison uses the selected plant’s accumulated fraction while it is growing and the HRU base fraction otherwise. The plant slot defaults to the first when no slot is resolved. For [lum.dtl](../../../introduction-1/decision-tables/lum.dtl/README.md), [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L183-L190) evaluates conditions, and [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L99-L109) runs an action when a satisfied alternative enables it. Scheduled `kill` requires a growing crop that matches the specified plant or `all`, and sets `days_kill` to one before the call in [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L244-L250). Automatic `kill` matches plants by name or `all` without testing growth status, sets `days_kill` to one before plant selection, and records the last matched crop. [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L602-L613)

| Input | How SWAT+ uses it |
| --- | --- |
| [`op_typ`](../../../introduction-1/landuse-and-management/management.sch/op_typ.md), [`mon`](../../../introduction-1/landuse-and-management/management.sch/mon.md), [`day`](../../../introduction-1/landuse-and-management/management.sch/day.md), [`hu_sch`](../../../introduction-1/landuse-and-management/management.sch/hu_sch.md) | Select `kill` and schedule it by date or heat-unit threshold. |
| [`op_data1`](../../../introduction-1/landuse-and-management/management.sch/op_data1.md) | Name the plant to kill or select `all`. |
| [`act_typ`](../../../introduction-1/decision-tables/lum.dtl/act_typ.md), [`option`](../../../introduction-1/decision-tables/lum.dtl/option.md), [`const2`](../../../introduction-1/decision-tables/lum.dtl/const2.md) | Select the `kill` action, target a plant or `all`, and set the action-count threshold (tested as count less than or equal to the truncated value). |
| [`rt_depco`](../../../introduction-1/databases/plants.plt/rt_depco.md), [`dp`](../../../introduction-1/soils/soils.sol/dp.md) | Indirect inputs. Root growth uses the depth-rate coefficient for the nonannual branch. Soil layer depths help determine the root fractions used by kill. [pl_root_gro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_root_gro.f90#L22-L35), [pl_rootfr.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_rootfr.f90#L50-L74) |

#### Residue and plant state

[mgt_killop.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_killop.f90#L40-L44) applies each layer's root fraction to the entire root organic-mass record.

```fortran
      !! add dead roots to soil residue pools
      do ly = 1, soil(j)%nly
        soil1(j)%pl(ipl)%rsd(ly)%blg = soil1(j)%pl(ipl)%rsd(ly)%blg + pcom(j)%plg(ipl)%rtfr(ly)  &
                                                                  * pl_mass(j)%root(ipl)
      end do
```

[mgt_killop.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_killop.f90#L66-L74) resets the killed plant's growth, stress, and development.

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

| Equation or behavior | Status | SWAT+ implementation at 43ce5456 |
| --- | --- | --- |
| Surface residue addition | Direct | [mgt_killop.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_killop.f90#L31-L38) adds the standing aboveground record to the plant's residue pool and recomputes the community total. |
| Layered root residue addition | Direct | [mgt_killop.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_killop.f90#L28-L44) uses the root fraction for each layer to route root dry mass, C, N, and P to belowground residue. Organic mass scaling applies a trace cutoff of $10^{-30}$ per component. [organic_mineral_mass_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/organic_mineral_mass_module.f90#L387-L394), [organic_mineral_mass_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/organic_mineral_mass_module.f90#L488-L496) |
| Separate tuber seed pool | Modified | Suspected mass loss when a tuber plant has a separate seed pool. [pl_partition.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_partition.f90#L51-L59) partitions that pool outside roots and shoots, while [mgt_killop.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_killop.f90#L31-L57) transfers shoots and roots and clears seed without a separate transfer. |
| Root fractions at small or finite depth | Code-only safeguard | [pl_rootfr.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_rootfr.f90#L29-L35) assigns the entire root pool to the first layer at depths below 0.000001 mm. [pl_rootfr.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_rootfr.f90#L37-L82) uses an exponential root profile, caps the exponential arguments and cumulative share, and normalizes the visited layers. When roots end inside a layer, the lower integration limit is calculated by subtracting full layer thickness from the clipped bottom, moving the upper boundary of that layer's interval upward. This can distort the layer shares and is a suspected bug. |
| Living pools and growth state | Direct | [mgt_killop.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_killop.f90#L51-L74) zeroes total, aboveground, leaf, stem, seed, and root pools, and resets plant growth, nutrient state, and stress records. It sets `gro` and `idorm` to `n`, `phuacc` to zero, and `curyr_mat` to one. [plant_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plant_module.f90#L151-L168) clears canopy height, leaf area, and root depth, among other growth variables. |
| Heat-unit reset outside plant selection | Modified | Suspected targeting bug. [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L244-L263) and [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L602-L626) reset `phuacc` even for plants outside the name match. The decision-table branch also zeroes the HRU-wide `phubase`. |
| No yield export and management logging | Direct | [mgt_killop.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_killop.f90#L28-L74) transfers standing pools without computing yield. The scheduled log nevertheless prints shared `pl_yield`, cleared only later in the HRU routine, so an earlier same-day harvest can appear on a kill line. The automatic log uses local `yield` initialized to zero. The scheduled value is a suspected reporting bug. [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L252-L258), [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L846-L848), [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L88-L90), [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L615-L621) |
| Plant-associated pesticide | Direct | [mgt_killop.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_killop.f90#L59-L64) adds the internal and foliar pools to the first soil layer and zeroes both plant pools. |

### Changes from SWAT 2009

Both versions terminate growth and convert plant material to residue. SWAT+ distinguishes aboveground residue from root residue by layer and supports plant-level targeting through scheduled and automatic actions. [SWAT 2009 Theoretical Documentation, p. 360](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=387).

### Related literature

**Tier A (original model documentation).** Neitsch et al. (2011), §6:1.5, describes termination and residue return in prose. [References](../../references.md) · [TR-406, p. 360](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=387).
