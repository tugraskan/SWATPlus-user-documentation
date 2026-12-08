# Grazing Operation

Grazing removes live above-ground plant biomass and returns manure to the soil surface. A scheduled grazing period begins on a calendar date or at a heat-unit threshold. Grazing can also occur on days when a management rule is satisfied. The biomass threshold is checked before each event. If the standing above-ground biomass is below the threshold, that event contributes neither intake nor manure. The threshold controls entry into the operation, so intake can leave the pasture below the threshold.

For an eligible event with positive standing biomass, the requested dry-matter intake determines the fraction removed from each plant's above-ground pools.

$$
f_{\text{eat}} = \min\!\left(1,\frac{I}{B}\right)
$$

where $f_{\text{eat}}$ is the dimensionless intake fraction, $I$ is requested dry-matter intake for the event (kg/ha), and $B$ is above-ground biomass of the plant community before the event (kg/ha).

$$
X_{\text{after},i} = (1-f_{\text{eat}}) X_{\text{before},i}
$$

where $X_{\text{before},i}$ and $X_{\text{after},i}$ are the mass per hectare of an above-ground constituent of plant $i$ before and after intake (kg dry matter, C, N or P per hectare), and $f_{\text{eat}}$ is the dimensionless intake fraction.

Manure supplies nutrients independently of the amount of plant material consumed. For each nutrient, the gross amount applied per event is the dry manure rate multiplied by the sum of its mineral and organic nutrient mass fractions.

$$
L_q = M(f_{\text{min},q}+f_{\text{org},q})
$$

where $L_q$ is the gross input of nutrient $q$ (kg N or P per hectare), $M$ is dry manure applied (kg/ha), and $f_{\text{min},q}$ and $f_{\text{org},q}$ are its dimensionless mineral and organic mass fractions for that nutrient.

### Source Code Implementation

#### Inputs used by grazing

| Input | How SWAT+ uses it |
| --- | --- |
| [Operation name](../../../introduction-1/management-practices/graze.ops/name_graze.md) | Selects the grazing record for a scheduled operation or a decision-table action. |
| [eat](../../../introduction-1/management-practices/graze.ops/eat.md), [bio_min](../../../introduction-1/management-practices/graze.ops/bio_min.md) | Requested intake per invocation and minimum standing above-ground biomass, both in kg/ha. |
| [tramp](../../../introduction-1/management-practices/graze.ops/tramp.md) | Parsed as a dry-matter rate. The routine overwrites the calculated trampling fraction with zero. |
| [manure](../../../introduction-1/management-practices/graze.ops/manure.md), [fertnm](../../../introduction-1/management-practices/graze.ops/fertnm.md) | Dry manure rate and manure name. The reader resolves the name against the [manure database](../../../introduction-1/databases/manure_db.frt/name.md). |
| [Manure composition](../../../introduction-1/databases/manure_om.frt/README.md), [carbon](../../../introduction-1/basin-1/codes.bsn/carbon.md) | Composition supplies water, N, P and carbon fractions. The carbon mode selects which organic pools are updated. |
| [Management schedule](../../../introduction-1/landuse-and-management/management.sch/README.md), [duration](../../../introduction-1/landuse-and-management/management.sch/op_data3.md) | A scheduled GRAZ operation uses the start trigger and truncates the duration to an integer number of days. |
| [Decision-table action](../../../introduction-1/decision-tables/lum.dtl/act_typ.md), [option](../../../introduction-1/decision-tables/lum.dtl/option.md), [object number](../../../introduction-1/decision-tables/lum.dtl/obj_num-1.md) | A graze action calls the operation once when it fires. The option is the named grazing record. See the object-number issue below. |

#### Scheduling, intake and manure

[mgt_operatn.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_operatn.f90#L42-L61) and [mgt_operatn.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_operatn.f90#L64-L79) evaluate the scheduled date and heat-unit triggers. [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L439-L444) starts the grazing period using the record selected in [read_mgtops.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/read_mgtops.f90#L159-L165). [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L374-L385) reloads the HRU's grazing record each active day, increments the elapsed-day count before the biomass check and stops at equality with the requested duration. A day skipped because of low biomass still counts. A duration that truncates to zero or a negative integer never satisfies the stop test once the count starts at one. This is a suspected bug in 43ce5456.

[dtbl_lum_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/dtbl_lum_read.f90#L257-L263) looks up the decision-table record by name. Each firing makes one immediate call in [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L776-L782), with no duration or action-count cap in that branch. The branch resolves the requested HRU into its local `j`. [pl_graze.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_graze.f90#L35-L38) takes the current HRU from `ihru`. A decision-table action aimed at a different HRU can therefore update the current HRU instead. This is a suspected bug in 43ce5456.

[pl_graze.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_graze.f90#L47-L48) caps the intake fraction at one. [pl_graze.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_graze.f90#L50-L56) removes the same fraction from seed, leaf and stem pools and subtracts removed above-ground material from the total plant pool.

```fortran
        eat_plant =  graze%eat / pl_mass(j)%ab_gr_com%m
        eat_plant = amin1 (eat_plant, 1.)
```

[pl_graze.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_graze.f90#L40-L43) exits the entire plant loop at the first plant below $10^{-6}$ kg/ha, which can skip plants with biomass later in the community. This is a suspected bug in 43ce5456. [pl_graze.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_graze.f90#L58-L68) forces trampling to zero. For pre-event plant biomass above 1 and below 2,500 kg/ha, [pl_graze.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_graze.f90#L70-L80) subtracts requested intake divided by 1,000 from leaf area index and multiplies the accumulated heat-unit fraction by one minus the same quantity, without a lower bound. These calculations can produce negative values when the requested intake is large. At or below 1 kg/ha it sets leaf area index to 0.05 and the heat-unit fraction to zero for plants reached by the loop. At 2,500 kg/ha or above it leaves both unchanged.

[mgt_read_grazeops.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_read_grazeops.f90#L48-L61) matches the manure name to a row of the manure database. [manure_db_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/manure_db_read.f90#L46-L57) resolves that row's composition pointer, and [manure_orgmin_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/manure_orgmin_read.f90#L46-L52) reads the composition. Grazing passes the **database row** straight to the manure routine, which uses it as a **composition row**. With different row orders or counts, grazing can apply an incorrect composition or index outside the composition array. This is a suspected bug in 43ce5456.

[pl_graze.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_graze.f90#L89-L96) applies positive manure rates with a matched database row using a surface fraction of one. [pl_manure.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_manure.f90#L67-L105) and [pl_manure.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_manure.f90#L109-L171) add water, mineral N and P and mode-dependent organic constituents to the first soil layer. Default soil initialization sets its depth to 10 mm in [soils_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soils_init.f90#L69-L82). The grazing call chain contains no bacteria, pathogen or salt application. The separate manure decision action calls the additional salt and constituent routines in [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L406-L411). The gross loads are reported as grazing N and P, and [pl_manure.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_manure.f90#L175-L182) also adds the same amounts to fertilizer totals. The duplicate reporting is tracked in the model-issues log.

#### Equation-to-code status

| Equation or behavior | Status | Pinned implementation |
| --- | --- | --- |
| Biomass eligibility | Direct | [pl_graze.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_graze.f90#L35-L38) returns below the threshold and allows equality. |
| Intake fraction and remaining above-ground mass | Direct | [pl_graze.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_graze.f90#L40-L56) applies the capped fraction to each plant reached. |
| Trampling transfers biomass to residue | Not implemented | [pl_graze.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_graze.f90#L58-L68) sets the fraction to zero and makes no residue deposit. |
| Leaf area and heat-unit setback | Modified | [pl_graze.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_graze.f90#L70-L80) uses requested intake and biomass-dependent branches. |
| Gross manure N and P | Direct | [pl_graze.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_graze.f90#L89-L96) multiplies the selected composition's fractions by dry mass. |
| Manure placement and composition | Modified | [pl_manure.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_manure.f90#L67-L105) uses the first layer at unit surface fraction. The grazing lookup can bypass the composition crosswalk. |
| Manure bacteria and salt | Not implemented | The grazing call in [pl_graze.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_graze.f90#L89-L96) only invokes the organic/mineral manure routine. |
| Near-zero plant cutoff | Code-only safeguard | [pl_graze.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_graze.f90#L40-L43) exits the plant loop, including later entries. |
| Scheduled duration and single decision-table invocation | Modified | [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L374-L385) advances by active day, while [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L776-L789) runs once per firing. |

### Changes from SWAT 2009

SWAT 2009 described scheduled grazing, conversion of trampled biomass to residue, a proportional setback of leaf area and heat units, and fertilizer-database manure loads of nutrients and bacteria in the top 10 mm. This SWAT+ revision also supports decision-table grazing. It uses the manure database, applies manure through the first modeled soil layer, and uses the biomass-dependent setback above. Trampling and bacterial deposition are inactive in the grazing path.

### Related literature

- **Tier A (Primary checked)** — Neitsch et al. (2011), SWAT 2009 theoretical documentation, §6:1.3, pp. 358–359. The original report describes the grazing rules in prose and gives no numbered grazing equation. It is listed in [References](../../references.md). [TR-406](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=385)
- **Tier E (Code-only safeguard)** — The near-zero plant cutoff, intake cap and values used by the leaf-area setback are documented from the pinned implementation. [pl_graze.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_graze.f90#L40-L48) and [pl_graze.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_graze.f90#L70-L80)
