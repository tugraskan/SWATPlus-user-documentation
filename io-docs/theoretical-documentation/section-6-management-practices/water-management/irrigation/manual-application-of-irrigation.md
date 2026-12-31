# Manual Application of Irrigation

A manual irrigation is applied at a set time, either on a calendar date or when the plants or the season have reached a set number of heat units. The user chooses the amount of water, the irrigation efficiency, and the runoff ratio. Together, these describe irrigation methods such as sprinklers, drip lines, and furrows.

The water is divided into three parts. One part runs off the field, one part is lost, for example by evaporation, and the rest is applied to the field. The amount applied is:

$$
d_{\text{app}} = d\,\eta\,(1 - f_{\text{run}})
$$

where:

* $d_{\text{app}}$ is the amount applied to the field (mm),
* $d$ is the irrigation amount (mm),
* $\eta$ is the irrigation efficiency, the fraction of the water that is not lost (dimensionless), and
* $f_{\text{run}}$ is the runoff ratio, the fraction of the water that runs off (dimensionless).

The amount that runs off is:

$$
d_{\text{run}} = d\,f_{\text{run}}
$$

where:

* $d_{\text{run}}$ is the amount that runs off the field (mm),
* $d$ is the irrigation amount (mm), and
* $f_{\text{run}}$ is the runoff ratio (dimensionless).

For example, take an irrigation of 50 mm with an efficiency of 0.7 and a runoff ratio of 0.2. Of this, 28 mm is applied, 10 mm runs off, and 12 mm is lost.

The water applied enters the top soil layer and moves down as described under [Percolation](../../../section-2-hydrology/chapter-2-3-soil-water/2-3.2-percolation.md). The amount is not limited by how dry the soil is, so extra water can be applied to wash salts out of the soil. On a flooded field, the water is added to the standing water instead.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Amount applied | Unnumbered | [Direct](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L361) |
| Amount that runs off | Unnumbered | [Direct](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L362); see known implementation issues below |

**Starting an irrigation.** In [management.sch](../../../../introduction-1/landuse-and-management/management.sch/README.md), `irrm` starts an irrigation by date or heat units and names a record in [irr.ops](../../../../introduction-1/management-practices/irr.ops/README.md). The water is not taken from a channel, reservoir, or aquifer. [`mgt_sched.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L358-L363):

```fortran
          case ("irrm")  !! date scheduled irrigation operation
            ipl = 1
            irrop = mgt%op1                        !irrigation amount (mm) from irr.ops data base
            irrig(j)%applied = irrop_db(irrop)%amt_mm * irrop_db(irrop)%eff * (1. - irrop_db(irrop)%surq)
            irrig(j)%runoff = irrop_db(irrop)%amt_mm * irrop_db(irrop)%surq
            pcom(j)%days_irr = 1            ! reset days since last irrigation
```

**Adding the water.** The amount applied is [added to the soil](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmain.f90#L71-L75) with the rain that infiltrates, or to the [standing water](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L80) of a flooded field. The runoff is [added to the surface runoff](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/surface.f90#L57) of the day.

**Inputs without effect.** For this operation, the depth of subsurface irrigation and the concentrations of salt, nitrate, and phosphate in [irr.ops](../../../../introduction-1/management-practices/irr.ops/README.md) are read but not used.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $d_{\text{app}}$ | `irrig(j)%applied` | Calculated |
| $d_{\text{run}}$ | `irrig(j)%runoff` | Calculated |
| $d$ | `irrop_db(irrop)%amt_mm` | [amt_mm](../../../../introduction-1/management-practices/irr.ops/irr_amt.md) |
| $\eta$ | `irrop_db(irrop)%eff` | [eff_frac](../../../../introduction-1/management-practices/irr.ops/irr_eff.md) |
| $f_{\text{run}}$ | `irrop_db(irrop)%surq` | [sumq_frac](../../../../introduction-1/management-practices/irr.ops/surq_rto.md) |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (4)</summary>

* **Irrigation on a rainy day:** The irrigation runoff is subtracted from the [rain that infiltrates](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L350), although it is not rain. In a test, 10 mm of irrigation runoff on a day with 47 mm of rain reduced the infiltration of rain from 34 to 24 mm (confirmed by run).
* **Flooded fields:** The irrigation runoff is [set to zero](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L316-L320) and not added to the standing water, so this water is lost (confirmed by run).
* **Several irrigations on one day:** Only the last one is applied, because each one [replaces the one before](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L361-L362). All of them are still listed in the management output file and counted in the total for the year (confirmed by run).
* **Scheduled rice irrigation:** The `irpm` operation applies no water, because the name of its irrigation record is [not looked up](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/read_mgtops.f90#L94-L105) (confirmed by run).

</details>

### Changes from SWAT 2009

* The water is not taken from a source in the watershed. In SWAT 2009, the user had to name a source, and irrigation was limited to the water available there.
* The amount, efficiency, and runoff ratio are stored in named records that several schedules can share.

The manual irrigation inputs of SWAT 2009 (Table 6:2-1) correspond to these SWAT+ inputs:

| SWAT 2009 input | SWAT+ input |
| --- | --- |
| MONTH/DAY or HUSC | [mon](../../../../introduction-1/landuse-and-management/management.sch/mon.md) and [day](../../../../introduction-1/landuse-and-management/management.sch/day.md), or [hu_sch](../../../../introduction-1/landuse-and-management/management.sch/hu_sch.md) |
| MGT_OP = 2 | [op_typ](../../../../introduction-1/landuse-and-management/management.sch/op_typ.md) `irrm` |
| IRR_AMT | [amt_mm](../../../../introduction-1/management-practices/irr.ops/irr_amt.md), in the record named in [op_data1](../../../../introduction-1/landuse-and-management/management.sch/op_data1.md) |
| IRR_EFM | [eff_frac](../../../../introduction-1/management-practices/irr.ops/irr_eff.md) |
| IRR_SQ | [sumq_frac](../../../../introduction-1/management-practices/irr.ops/surq_rto.md) |
| IRRSC, IRRNO, FLOWMIN, DIVMAX, FLOWFR | None for this operation |

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 6:2.1.1, Table 6:2-1, pp. 375–376. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=402)
