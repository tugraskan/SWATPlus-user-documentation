# General Management

Management controls the start and end of growth, the removal of biomass, soil disturbance, and additions of water, nutrients, and pesticides. The timing affects the plant's access to water and nutrients, the amount of protective cover on the soil, and the material available for transport in runoff.

A schedule lists operations in order. A calendar operation matches the specified month and day. Thermal scheduling represents the progression of the season through accumulated heat. Before growth starts, the scheduler uses a base-zero heat fraction. For an actively growing plant, it uses the fraction of heat units accumulated toward maturity. A thermal operation becomes eligible when the current fraction strictly exceeds its positive threshold.

$$
0 < F_{\text{threshold}} < F_{\text{current}}
$$

where $F_{\text{threshold}}$ is the specified dimensionless heat-unit fraction and $F_{\text{current}}$ is the dimensionless fraction available to the scheduler on that day. See [heat-unit scheduling](../../section-5-land-cover-plant/growth-cycle/heat-units/heat-unit-scheduling.md).

A decision table tests conditions such as soil water, plant growth status, calendar date, or rotation year. Each alternative specifies a combination of tests. When an alternative matches, it enables the actions assigned to that alternative. This allows, for example, an irrigation rule to depend on soil water and season.

- [Planting](planting-beginning-of-growing-season.md), [harvest](harvest-operation.md), [harvest and kill](harvest-and-kill-operation.md), and [kill](kill-end-of-growing-season.md) govern the crop cycle. An HRU may contain several plant species and track their growth separately.
- [Grazing](grazing-operation.md), [tillage](tillage/README.md), and [burning](burn-operation.md) change biomass, residues, or the soil surface.
- [Fertilizer and manure](fertilizer-application.md), [automatic fertilizer application](auto-application-of-fertilizer.md), and [pesticide application](pesticide-application.md) add materials to the field.
- [Paddy operations](paddy-operations.md) include puddling, weir adjustment, and irrigation. Irrigation can supply a scheduled amount or respond to a ponding-depth threshold.

### Source Code Implementation

The operation and schedule records are defined in [mgt_operations_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_operations_module.f90#L160-L187). [read_mgtops.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/read_mgtops.f90#L27-L39) reads the timing columns and computes a day-of-year value. At runtime [mgt_operatn.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_operatn.f90#L46-L61) compares month and day first and caps calendar dispatch at one pass through the schedule. [mgt_operatn.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_operatn.f90#L64-L79) then evaluates the current entry for thermal scheduling. [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L622-L632) advances and wraps the operation pointer, with special handling for a year-skip entry.

Excerpt from [mgt_operatn.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_operatn.f90#L64-L68).

```fortran
        ipl = Max(mgt%op2, 1)
        if (pcom(j)%plcur(ipl)%gro == "n") then
          aphu = phubase(j)
        else
          aphu = pcom(j)%plcur(ipl)%phuacc
```

[hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L183-L190) runs automatic operations separately from scheduled dispatch. [conditions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/conditions.f90#L283-L325) evaluates tests such as soil water, day of year, and month. [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L99-L109) runs an action if at least one matching alternative enables it.

| Operation | Scheduled dispatch | Examples of decision-table dispatch |
| --- | --- | --- |
| Plant, harvest, kill, and harvest-and-kill | [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L86-L110), [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L154-L169), [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L244-L280) | [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L454-L479), [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L517-L542), [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L602-L658) |
| Tillage, fertilizer, manure, pesticide, and grazing | [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L343-L350), [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L375-L449) | [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L366-L446), [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L754-L782) |
| Burning | [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L466-L468) | [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L1263-L1271) |
| Paddy weir, irrigation, and puddling | [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L508-L515), [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L529-L550), [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L572-L580), [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L589-L616) | [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L263-L286), [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L939-L953), [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L959-L985) |

#### Input mapping

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Scheduled calendar month and day | `mgt%mon`, `mgt%day` | Input ([mon](../../../introduction-1/landuse-and-management/management.sch/mon.md), [day](../../../introduction-1/landuse-and-management/management.sch/day.md)) |
| Heat-unit scheduling threshold | `husc` (positive strict comparison) | Input ([hu_sch](../../../introduction-1/landuse-and-management/management.sch/hu_sch.md)) |
| Scheduled operation selector | `mgt%op_typ` | Input ([op_typ](../../../introduction-1/landuse-and-management/management.sch/op_typ.md)) |
| Decision-table dispatch and rules | `auto_name`, `var`, `act_typ` | Input ([auto_name](../../../introduction-1/landuse-and-management/management.sch/auto_name.md), [var](../../../introduction-1/decision-tables/lum.dtl/var.md), [act_typ](../../../introduction-1/decision-tables/lum.dtl/act_typ.md)) |
| Operation-specific inputs | `amt_mm`, `fr_burn` | Input ([irr_amt](../../../introduction-1/management-practices/irr.ops/irr_amt.md), [frac_burn](../../../introduction-1/management-practices/fire.ops/frac_burn.md)) |

| Equation or structural rule | Status | Implementation |
| --- | --- | --- |
| Calendar month and day match (structural) | Direct | Dispatch when both match the current date. |
| Positive, strict heat-unit threshold (unnumbered) | Direct | Dispatch when the selected accumulated fraction exceeds the threshold. |
| Decision-table alternatives (structural) | Modified | Several conditions can control which actions run, including operations the historical model configured separately. |
| Same-day calendar iteration cap | Code-only safeguard | Stops a wrapped schedule from repeatedly running the same group of entries. |
| SWAT 2009 §6:1.9 continuous fertilizer | Not implemented | There is no `cfert` dispatch in the pinned SWAT+ source. |

### Changes from SWAT 2009

The former continuous fertilizer operation (`cfert`) specified repeat applications at fixed intervals over a defined period. The pinned SWAT+ revision supports individual fertilizer and manure operations and decision-table rules for application timing. Several plant species can grow in one HRU.

### Related literature

- Neitsch et al. (2011), the historical general management operations in Chapter 6:1. [References](../../references.md) / [TR-406, Chapter 6:1](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=382)
- Bieger et al. (2017), the SWAT+ framework. [References](../../references.md) / [Bieger et al. (2017)](https://doi.org/10.1111/1752-1688.12482)
- Arnold et al. (2018), primary SWAT+ research describing condition-based management with irrigation and reservoir-release examples. [Use of decision tables to simulate management in SWAT+](https://doi.org/10.3390/w10060713)
