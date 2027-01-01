# Kill/End of Growing Season

The kill operation ends the growth of a plant and turns all of its biomass into residue. Leaves, stems, and seed become residue on the soil surface. Roots become residue in the soil layers they occupied. The residue keeps the carbon, nitrogen, and phosphorus of the plant.

A kill can be used to end a cover crop, a weed, or a perennial stand. When a crop is harvested at the same time, the [Harvest & Kill Operation](harvest-and-kill-operation.md) does both steps.

### Root Residue in Soil Layers

The dead roots are divided among the soil layers by the fraction of root mass in each layer:

$$
\Delta R_{l} = f_{l}\,B
$$

where:

* $\Delta R_{l}$ is the residue added to soil layer $l$ (kg/ha),
* $f_{l}$ is the fraction of the root mass in soil layer $l$ (dimensionless), and
* $B$ is the root biomass before the kill (kg/ha).

Root density is highest near the surface and falls off exponentially with depth. The fraction of root mass above a given depth is:

$$
F(z) = \frac{\dfrac{1.15}{11.7}\left(1 - \exp(-11.7\,z)\right) + 0.022\,z}{0.12029}
$$

where:

* $F(z)$ is the fraction of root mass between the surface and relative depth $z$ (dimensionless), and
* $z$ is depth divided by rooting depth, from 0 at the surface to 1 at the bottom of the roots (dimensionless).

The fraction in a layer is the difference between its bottom and its top:

$$
f_{l} = F(z_{\text{bot}}) - F(z_{\text{top}})
$$

where:

* $f_{l}$ is the fraction of the root mass in soil layer $l$ (dimensionless),
* $F$ is the fraction of root mass above a given relative depth (dimensionless),
* $z_{\text{bot}}$ is the relative depth of the bottom of the layer, or 1 if the roots end inside it (dimensionless), and
* $z_{\text{top}}$ is the relative depth of the top of the layer (dimensionless).

About half of the root mass is in the top 8 percent of the rooting depth.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Root residue in each layer | Unnumbered | Direct in [`mgt_killop.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_killop.f90#L40-L44) |
| Fraction of root mass by depth | Unnumbered | Calculated within each layer fraction in [`pl_rootfr.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_rootfr.f90#L60-L72) |
| Fraction of root mass in a layer | Unnumbered | Same result in [`pl_rootfr.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_rootfr.f90#L50-L82); the total is held to 1 |

**Starting a kill.** A `kill` operation in [management.sch](../../../introduction-1/landuse-and-management/management.sch/README.md) or a `kill` action in [lum.dtl](../../../introduction-1/decision-tables/lum.dtl/README.md) names one plant, or `all`. A scheduled kill [acts only on growing plants](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L245-L250).

**Residue.** The plant's biomass is moved to the residue pools. Seed is [part of the aboveground mass](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_partition.f90#L99-L101), so it goes to surface residue, also for tuber crops. [`mgt_killop.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_killop.f90#L31-L44):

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

**Root fractions.** The constants are [built in](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_rootfr.f90#L37-L43). In the layer where the roots end, the top of the layer is placed too high, but the limit on the running total then gives that layer exactly what is left. [`pl_rootfr.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_rootfr.f90#L60-L72):

```fortran
      x1 = (cum_rd - soil(j)%phys(ly)%thick) / pcom(j)%plg(ipl)%root_dep
      x2 = cum_rd / pcom(j)%plg(ipl)%root_dep
      xx1 = -b * x1
      if (xx1 > 20.) xx1 = 20.
      xx2 = -b * x2
      if (xx2 > 20.) xx2 = 20.
      pcom(j)%plg(ipl)%rtfr(ly) = (a/b*(Exp(xx1) - Exp(xx2)) + c *(x2 - x1))/d
      xx = cum_rf
      cum_rf = cum_rf + pcom(j)%plg(ipl)%rtfr(ly)
      if (cum_rf > 1.) then
        pcom(j)%plg(ipl)%rtfr(ly) = 1. - xx
        cum_rf = 1.0
      end if
```

**Reset.** Plant masses are [set to zero](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_killop.f90#L51-L57), pesticide in and on the plant moves to the [top soil layer](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_killop.f90#L59-L64), and leaf area, stress, and heat units are [cleared](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_killop.f90#L66-L74). The plant can then be planted again.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $\Delta R_{l}$ | Addition to `soil1(j)%pl(ipl)%rsd(ly)%blg` | Calculated |
| $f_{l}$ | `pcom(j)%plg(ipl)%rtfr(ly)` | Calculated |
| $B$ | `pl_mass(j)%root(ipl)` | Current plant biomass |
| $F(z)$ | Not stored | Part of the layer fraction |
| $z_{\text{top}}$, $z_{\text{bot}}$ | `x1`, `x2` | Soil layer depths and current rooting depth |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (4)</summary>

* **Other plants in the community:** A kill sets the accumulated heat units of [every plant](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L261-L263) in the community to zero, including plants it does not name. [Decision tables](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L623-L626) do the same (from source reading).
* **Later heat unit operations:** A decision-table kill also [restarts the base zero heat units](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L625) used when nothing is growing. A later operation set at a high fraction may not be reached that year and holds back the rest of the schedule. A scheduled kill does not do this (from source reading).
* **Lifetime heat units:** For perennials, the fraction of lifetime heat units is [not reset](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_killop.f90#L70-L74), so a replanted stand starts with the canopy height of the earlier one (from source reading).
* **Management output:** The heat unit fraction and stress totals printed for a kill are always zero, because they are [written after the reset](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L250-L259) (from source reading).

</details>

### Changes from SWAT 2009

* Dead roots stay in the soil layers they occupied. SWAT 2009 converted all plant biomass to residue without separating the roots.
* A kill can end one plant while others in the community keep growing.
* A decision table can trigger a kill.

The kill inputs of SWAT 2009 (Table 6:1-5) correspond to these SWAT+ inputs:

| SWAT 2009 input | SWAT+ input |
| --- | --- |
| MONTH/DAY or HUSC | [mon](../../../introduction-1/landuse-and-management/management.sch/mon.md) and [day](../../../introduction-1/landuse-and-management/management.sch/day.md), or [hu_sch](../../../introduction-1/landuse-and-management/management.sch/hu_sch.md) |
| MGT_OP = 8 | [op_typ](../../../introduction-1/landuse-and-management/management.sch/op_typ.md) `kill`, or decision-table action `kill` |

### Related literature

* Dwyer, L. M., B. L. Ma, D. W. Stewart, H. N. Hayhoe, D. Balchin, J. L. B. Culley, and M. McGovern. (1996). Root mass distribution under conventional and conservation tillage. *Canadian Journal of Soil Science*, 76(1), 23–28. [DOI](https://doi.org/10.4141/cjss96-004)
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 6:1.5, Table 6:1-5, p. 360. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=387)
