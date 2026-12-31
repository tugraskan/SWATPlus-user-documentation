# Planting/Beginning of Growing Season

The planting operation starts the growth of one plant in the plant community of a hydrologic response unit (HRU). It can mark the planting date of an agricultural crop or the start of spring growth for a land cover that needs several years to reach maturity, such as a forest or orchard. It can be triggered by a calendar date, a heat unit fraction, or a decision table.

A plant that is already growing is not planted again. It must first be ended with a kill or harvest-and-kill operation. Other plants in the community can keep growing when a new one is planted.

The heat units each plant needs to reach maturity are set when the simulation starts, not by the planting operation. See [Heat Units](../../section-5-land-cover-plant/growth-cycle/heat-units/README.md).

A plant can also be growing when the simulation starts. It then begins with the leaf area index, biomass, and heat unit fraction given for the plant community, with the leaf area index limited to the maximum for the species.

### Transplanting

A crop such as rice or tomato is often started elsewhere and moved to the field as a young plant. Transplanting gives the plant a starting biomass and a fraction of its heat units already accumulated.

A sparse stand may not develop the full leaf area of its species. The population of the transplanted stand sets its maximum leaf area index:

$$
LAI_{\text{pot}} = LAI_{\text{max}}\,\frac{P}{P + \exp(s_1 - s_2\,P)}
$$

where:

* $LAI_{\text{pot}}$ is the maximum leaf area index of the transplanted stand ($\text{m}^{2}\text{/m}^{2}$),
* $LAI_{\text{max}}$ is the maximum leaf area index of the species ($\text{m}^{2}\text{/m}^{2}$),
* $P$ is the plant population (plants per square meter), and
* $s_1$ and $s_2$ are shape parameters fitted to two points on the species' population curve.

If no population is given, the stand can reach the maximum for the species. [Canopy Cover and Height](../../section-5-land-cover-plant/optimal-growth/potential-growth/canopy-cover-and-height.md) describes how leaf area then develops.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Maximum leaf area index of a transplanted stand | Unnumbered | Direct in [`mgt_transplant.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_transplant.f90#L46-L53); populations below $10^{-6}$ use $LAI_{\text{max}}$. See known implementation issues below. |

**Scheduled planting.** A `plnt` operation in [management.sch](../../../introduction-1/landuse-and-management/management.sch/README.md) names the plant in [op_data1](../../../introduction-1/landuse-and-management/management.sch/op_data1.md). If that plant is [not growing](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L90-L99), it is marked as growing, and its heat unit fraction, masses, water use sums, and stress totals are [set to zero](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_plantop.f90#L48-L64). When [op_data3](../../../introduction-1/landuse-and-management/management.sch/op_data3.md) is above zero, the [transplant.ops](../../../introduction-1/landuse-and-management/transplant.ops/README.md) record named in [op_data2](../../../introduction-1/landuse-and-management/management.sch/op_data2.md) is [applied](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L101-L110).

**Decision tables.** A `plant` action in [lum.dtl](../../../introduction-1/decision-tables/lum.dtl/README.md) names the plant in [option](../../../introduction-1/decision-tables/lum.dtl/option.md) and an optional transplant record in [fp](../../../introduction-1/decision-tables/lum.dtl/fp.md). It [marks the plant as growing](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L470-L480) without the reset above; a kill has normally zeroed the plant already.

**Plants growing at the start.** [plant.ini](../../../introduction-1/landuse-and-management/plant.ini/README.md) supplies the growth status, leaf area index, biomass, and heat unit fraction. The leaf area index is [capped at the species maximum](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plant_init.f90#L308-L312) and is zero for a plant that is not growing.

**Transplanted stand.** The [phuacc](../../../introduction-1/landuse-and-management/transplant.ops/phuacc.md) and [bioms](../../../introduction-1/landuse-and-management/transplant.ops/bioms.md) values become the plant's [heat unit fraction and biomass](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_transplant.f90#L24-L32), and the biomass is then [divided among the plant parts](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_transplant.f90#L55-L58). The population sets the maximum leaf area index. [`mgt_transplant.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_transplant.f90#L46-L53):

```fortran
      !! check plant population to set max lai
      if (transpl(itrans)%pop < 1.e-6) then
        laimx_pop = pldb(idp)%blai
      else
        xx = transpl(itrans)%pop
        laimx_pop = pldb(idp)%blai * xx / (xx + exp(plcp(idp)%popsc1 - plcp(idp)%popsc2 * xx))
      end if
      pcom(j)%plcur(ipl)%lai_pot = laimx_pop
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $LAI_{\text{pot}}$ | `pcom(j)%plcur(ipl)%lai_pot` | Calculated |
| $LAI_{\text{max}}$ | `pldb(idp)%blai` | [lai_pot](../../../introduction-1/databases/plants.plt/untitled-15.md) |
| $P$ | `transpl(itrans)%pop` | [pop](../../../introduction-1/landuse-and-management/transplant.ops/pop.md) |
| $s_1$, $s_2$ | `plcp(idp)%popsc1`, `plcp(idp)%popsc2` | [Fitted](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plantparm_init.f90#L42-L48) from [plnt_pop1](../../../introduction-1/databases/plants.plt/plnt_pop1.md), [frac_lai1](../../../introduction-1/databases/plants.plt/frac_la1.md), [plnt_pop2](../../../introduction-1/databases/plants.plt/plnt_pop2.md), and [frac_lai2](../../../introduction-1/databases/plants.plt/frac_lai2.md) |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (8)</summary>

* **Population units do not match:** The shape parameters are fitted to populations [divided by 1001](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plantparm_init.f90#L44-L47), but the transplant population is [used as entered](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_transplant.f90#L50-L51). With a fitted curve, realistic populations give the species maximum. With no curve points entered, the maximum is multiplied by $P/(P + 1)$ (from source reading).
* **Transplants start without leaves:** The transplant [lai](../../../introduction-1/landuse-and-management/transplant.ops/lai.md) value is [not applied](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_transplant.f90#L31). Leaf area starts at zero and gains only the growth expected [after the starting heat unit fraction](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_leaf_gro.f90#L94-L97), so it tends to stay below that of a crop grown from seed (from source reading).
* **Transplant record carried over:** After a scheduled transplant, the record number is [not cleared](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L100-L110). Later scheduled plantings, in any HRU, are treated as transplants with the same record unless they name another one (from source reading).
* **Transplant nitrogen and phosphorus:** Starting nitrogen is calculated [before its concentration is set](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_transplant.f90#L36-L44), so it uses the previous concentration, which is zero after a kill. Starting phosphorus is not set (from source reading).
* **Heat unit timing follows the first plant:** A planting scheduled by heat units is [timed by the first plant](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_operatn.f90#L64-L79) in the community. If that plant is growing, its own heat unit fraction is used instead of the base zero fraction (from source reading).
* **Planting limit in decision tables:** The yearly limit in [const2](../../../introduction-1/decision-tables/lum.dtl/const2.md) is [not checked](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L454-L514) for planting, so a rule that is met every day replants the day after a kill (confirmed by run).
* **Days since planting:** The counter restarts [before the plant is checked](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L88-L95), also in [decision tables](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L459-L475). A planting that is skipped still resets the `days_plant` condition (from source reading).
* **HRU without a plant community:** A scheduled operation stops the run with an error, because the [plant arrays it reads](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_operatn.f90#L64-L69) are [not allocated](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plant_init.f90#L65-L67) (confirmed by run for scheduled tillage).

</details>

### Changes from SWAT 2009

* Planting checks only the named plant. SWAT 2009 ignored a planting operation while any land cover was growing.
* Heat units to maturity are calculated when the simulation starts instead of being entered with each planting.
* The curve number is changed by a separate operation.
* Biomass and harvest index targets are no longer entered with planting.

The planting inputs of SWAT 2009 (Table 6:1-1) correspond to these SWAT+ inputs:

| SWAT 2009 input | SWAT+ input |
| --- | --- |
| **Planting operation** | |
| MONTH/DAY or HUSC | [mon](../../../introduction-1/landuse-and-management/management.sch/mon.md) and [day](../../../introduction-1/landuse-and-management/management.sch/day.md), or [hu_sch](../../../introduction-1/landuse-and-management/management.sch/hu_sch.md) |
| MGT_OP = 1 | [op_typ](../../../introduction-1/landuse-and-management/management.sch/op_typ.md) `plnt`, or decision-table action `plant` |
| HEAT UNITS | Calculated from [days_mat](../../../introduction-1/databases/plants.plt/untitled-18.md) |
| PLANT_ID | [op_data1](../../../introduction-1/landuse-and-management/management.sch/op_data1.md) |
| HI_TARG, BIO_TARG | None |
| LAI_INIT | [lai](../../../introduction-1/landuse-and-management/transplant.ops/lai.md) (read but not used) |
| BIO_INIT | [bioms](../../../introduction-1/landuse-and-management/transplant.ops/bioms.md) |
| CNOP | Separate operation: [op_typ](../../../introduction-1/landuse-and-management/management.sch/op_typ.md) `cnup`, or action `cn_update` |
| **Plants growing at the start** | |
| IGRO | [lc_status](../../../introduction-1/landuse-and-management/plant.ini/lc_status.md) |
| PLANT_ID | [plnt_name](../../../introduction-1/landuse-and-management/plant.ini/plnt_name.md) |
| LAI_INIT | [lai_init](../../../introduction-1/landuse-and-management/plant.ini/lai_init.md) |
| BIO_MS | [bm_init](../../../introduction-1/landuse-and-management/plant.ini/bm_init.md) |
| PHU | Calculated from [days_mat](../../../introduction-1/databases/plants.plt/untitled-18.md) |

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 6:1.1, Table 6:1-1, pp. 356–357. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=383)
* Arnold, J. G., K. Bieger, M. J. White, R. Srinivasan, J. D. Dunbar, and P. M. Allen. (2018). Use of decision tables to simulate management in SWAT+. *Water*, 10(6), 713. [DOI](https://doi.org/10.3390/w10060713)
