# Pesticide Application

Pesticide can be applied to the plants and soil of a hydrologic response unit (HRU). The user sets when it is applied, the type of pesticide, the amount, and the application method.

Some of the pesticide is lost before it reaches the field, even on days with little or no wind. The fraction that arrives is the application efficiency:

$$
M_{\text{eff}} = e\,M \qquad \text{6:1.10.1}
$$

where:

* $M_{\text{eff}}$ is the effective amount, which reaches the plants or soil (kg pesticide/ha),
* $e$ is the application efficiency (dimensionless), and
* $M$ is the amount applied (kg pesticide/ha).

#### Plants and Soil

Plants catch part of the effective amount. This part equals the fraction of the ground that they cover, which depends on their leaf area:

$$
g = \frac{1.99532 - \operatorname{erfc}(1.333\,L - 2)}{2.1} \qquad \text{6:1.10.2}
$$

where:

* $g$ is the fraction of the ground covered by plants (dimensionless),
* $L$ is the leaf area index of all plants in the HRU ($\text{m}^{2}\text{/m}^{2}$), and
* $\operatorname{erfc}$ is the complementary error function (dimensionless).

The cover is zero without leaves, about 16% at a leaf area index of 1, and 79% at 2. It never exceeds about 95%, so some pesticide always reaches the soil.

The amount on the plants is:

$$
M_{\text{fol}} = g\,M_{\text{eff}} \qquad \text{6:1.10.3}
$$

where:

* $M_{\text{fol}}$ is the amount of pesticide on the plants (kg pesticide/ha),
* $g$ is the fraction of the ground covered by plants (dimensionless), and
* $M_{\text{eff}}$ is the effective amount (kg pesticide/ha).

The rest reaches the soil:

$$
M_{\text{soil}} = (1 - g)\,M_{\text{eff}} \qquad \text{6:1.10.4}
$$

where:

* $M_{\text{soil}}$ is the amount of pesticide added to the soil (kg pesticide/ha),
* $g$ is the fraction of the ground covered by plants (dimensionless), and
* $M_{\text{eff}}$ is the effective amount (kg pesticide/ha).

When several plants grow together, each receives a share of the amount on the plants equal to its share of the leaf area.

#### Soil Layers

The application method sets how much of the soil part stays in the top 10 mm. The rest goes into the second soil layer:

$$
M_{1} = f_{s}\,M_{\text{soil}}
$$

where:

* $M_{1}$ is the amount of pesticide added to the top 10 mm of soil (kg pesticide/ha),
* $f_{s}$ is the fraction placed in the top 10 mm (dimensionless), and
* $M_{\text{soil}}$ is the amount of pesticide added to the soil (kg pesticide/ha).

After the application, rain can wash pesticide off the leaves, and pesticide on plants and in soil breaks down. These processes are described in [Wash-Off](../../section-3-nutrients-pesticides/pesticides/wash-off.md) and [Degradation](../../section-3-nutrients-pesticides/pesticides/degradation.md).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Effective amount | 6:1.10.1 | Direct for [scheduled](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L430) and [decision-table](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L763) applications |
| Ground cover | 6:1.10.2 | [Direct](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_apply.f90#L42-L43), with a lower limit of zero |
| Amount on plants | 6:1.10.3 | [Direct](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_apply.f90#L46-L51), divided among the plants |
| Amount added to the soil | 6:1.10.4 | [Direct](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_apply.f90#L53-L54), divided between two layers |
| Amount in the top 10 mm | Unnumbered | [Direct](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_apply.f90#L53) |

**Starting an application.** In [management.sch](../../../introduction-1/landuse-and-management/management.sch/README.md), `pest` applies a pesticide by date or heat units. In [lum.dtl](../../../introduction-1/decision-tables/lum.dtl/README.md), `pest_apply` applies it when conditions are met, up to the [number of times per year](../../../introduction-1/decision-tables/lum.dtl/const2.md) set in the table. The method comes from [chem_app.ops](../../../introduction-1/management-practices/chem_app.ops/README.md).

**Effective amount.** The amount applied is multiplied by the efficiency before it is divided between plants and soil. The management output file lists the effective amount. [`mgt_sched.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L427-L431):

```fortran
            ipl = 1
            ipest = mgt%op1                                     !sequential pesticide type from pest community
            ipestop = mgt%op4                                   !surface application option from chem app data base
            pest_kg = mgt%op3 * chemapp_db(ipestop)%app_eff    !amount applied in kg/ha
            call pest_apply (j, ipest, pest_kg, ipestop)
```

**Plants and soil.** The leaf area index is added up for all plants on the day of the application. In a flooded paddy, the part that is not on plants goes to the soil, not the water. [`pest_apply.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_apply.f90#L36-L54):

```fortran
      lai_sum_local = 0.
      do ipl = 1, pcom(j)%npl
        lai_sum_local = lai_sum_local + pcom(j)%plg(ipl)%lai
      end do

      !! calculate ground cover using fresh lai_sum
      gc = (1.99532 - erfc(1.333 * lai_sum_local - 2.)) / 2.1
      if (gc < 0.) gc = 0.

      !! update pesticide levels on ground and foliage
      if (lai_sum_local > 1.e-6) then
        do ipl = 1, pcom(j)%npl
          pl_frac = pcom(j)%plg(ipl)%lai / lai_sum_local
          cs_pl(j)%pl_on(ipl)%pest(ipest) = cs_pl(j)%pl_on(ipl)%pest(ipest) + gc * pl_frac * pest_kg
        end do
      end if
      surf_frac = chemapp_db(pestop)%surf_frac
      cs_soil(j)%ly(1)%pest(ipest) = cs_soil(j)%ly(1)%pest(ipest) + (1. - gc) * surf_frac * pest_kg
      cs_soil(j)%ly(2)%pest(ipest) = cs_soil(j)%ly(2)%pest(ipest) + (1. - gc) * (1. - surf_frac) * pest_kg
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $M_{\text{eff}}$ | `pest_kg` | Calculated |
| $e$ | `chemapp_db(ipestop)%app_eff` | [app_eff](../../../introduction-1/management-practices/chem_app.ops/app_eff.md) |
| $M$ | `mgt%op3` or `d_tbl%act(iac)%const` | [op_data3](../../../introduction-1/landuse-and-management/management.sch/op_data3.md) or [const](../../../introduction-1/decision-tables/lum.dtl/const.md) |
| $g$ | `gc` | Calculated |
| $L$ | `lai_sum_local` | Sum of the leaf area index of all plants |
| $M_{\text{fol}}$ | `gc * pest_kg` | Calculated |
| $M_{\text{soil}}$ | `(1. - gc) * pest_kg` | Calculated |
| $M_{1}$ | `(1. - gc) * surf_frac * pest_kg` | Calculated |
| $f_{s}$ | `surf_frac` | [surf_frac](../../../introduction-1/management-practices/chem_app.ops/surf_frac.md) |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (3)</summary>

* **Injected pesticide lands on leaves:** Ground cover is [used for every method](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_apply.f90#L41-L54), including injection into the soil. At a leaf area index of 3, about 95% of an injected pesticide is placed on the plants. The method's foliar efficiency and injection depth are read but not used (from source reading).
* **Unknown application method:** A method name that is not in [chem_app.ops](../../../introduction-1/management-practices/chem_app.ops/README.md) is not reported. Its [efficiency is zero](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_operations_module.f90#L101), so no pesticide is applied (from source reading).
* **Unknown pesticide name:** A pesticide that is not listed in [constituents.cs](../../../introduction-1/constituents/constituents.cs.md) is not reported. A [scheduled application](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L420-L428) can then add to a different pesticide or write outside the list, and a [decision table](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/dtbl_lum_read.f90#L243-L248) uses position zero, which is outside the list (from source reading).

</details>

### Changes from SWAT 2009

* The application efficiency belongs to the application method instead of the pesticide.
* The soil part can be divided between the top 10 mm and the second soil layer.
* Pesticide on leaves is divided among the plants growing together.
* Decision tables can apply pesticide when conditions are met.

The pesticide inputs of SWAT 2009 (Table 6:1-10) correspond to these SWAT+ inputs:

| SWAT 2009 input | SWAT+ input |
| --- | --- |
| MONTH/DAY or HUSC | [mon](../../../introduction-1/landuse-and-management/management.sch/mon.md) and [day](../../../introduction-1/landuse-and-management/management.sch/day.md), or [hu_sch](../../../introduction-1/landuse-and-management/management.sch/hu_sch.md) |
| MGT_OP = 4 | [op_typ](../../../introduction-1/landuse-and-management/management.sch/op_typ.md) `pest` |
| PEST_ID | [op_data1](../../../introduction-1/landuse-and-management/management.sch/op_data1.md) |
| PST_KG | [op_data3](../../../introduction-1/landuse-and-management/management.sch/op_data3.md) |
| AP_EF | [app_eff](../../../introduction-1/management-practices/chem_app.ops/app_eff.md), for the method named in [op_data2](../../../introduction-1/landuse-and-management/management.sch/op_data2.md) |

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 6:1.10, Equations 6:1.10.1–6:1.10.4, Table 6:1-10, pp. 369–370. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=396)
