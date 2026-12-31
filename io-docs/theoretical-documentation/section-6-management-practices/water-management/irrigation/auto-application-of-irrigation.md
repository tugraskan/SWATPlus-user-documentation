# Auto-Application of Irrigation

Automatic irrigation starts when conditions in the field call for water. It is useful when the irrigation dates are not known, or when water should be applied only if it is needed.

SWAT+ uses decision tables for this. A table lists conditions and the irrigation to apply when they are met. Conditions can be combined, for example to irrigate only while plants are growing, only in certain months, or only until a yearly total is reached.

Three conditions are common: plant stress, dry soil, and shallow standing water.

#### Plant Stress

The water stress factor is the fraction of potential growth that a plant can reach with the water available: 1 means no stress, and lower values mean stronger stress. See [Water Stress](../../../section-5-land-cover-plant/actual-growth/growth-constraints/water-stress.md) for how it is calculated. When several plants are growing, the average is used:

$$
\overline{S}_{w} = \frac{1}{n}\sum_{i=1}^{n} S_{w,i}
$$

where:

* $\overline{S}_{w}$ is the average water stress factor (dimensionless),
* $S_{w,i}$ is the water stress factor of growing plant $i$ (dimensionless), and
* $n$ is the number of plants growing in the hydrologic response unit (HRU).

The field is irrigated when the average falls below a set value. Without growing plants, there is no stress.

#### Dry Soil

The field is irrigated when the soil water falls too far below field capacity:

$$
SW < FC - D
$$

where:

* $SW$ is the water in the soil profile, not counting the water held at the wilting point (mm),
* $FC$ is the water in the soil profile at field capacity, counted in the same way (mm), and
* $D$ is the deficit allowed before irrigation starts (mm).

The limit can also be set as a fraction of field capacity.

#### Shallow Standing Water

A flooded field is irrigated when the water becomes too shallow. The amount brings the water back to a target depth:

$$
d = h_{\text{target}} - h
$$

where:

* $d$ is the irrigation amount (mm),
* $h_{\text{target}}$ is the target depth of the standing water (mm), and
* $h$ is the depth of the standing water (mm).

In all three cases, part of the water runs off or is lost, as described under [Manual Application of Irrigation](manual-application-of-irrigation.md).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Average water stress factor | Unnumbered | [Direct](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/conditions.f90#L71-L85) |
| Soil water limit | Unnumbered | [Direct](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/conditions.f90#L288-L310) with the operator `-` |
| Amount for standing water | Unnumbered | [Direct](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L272-L278), never below zero |

**Decision tables.** A schedule in [management.sch](../../../../introduction-1/landuse-and-management/management.sch/README.md) lists the tables from [lum.dtl](../../../../introduction-1/decision-tables/lum.dtl/README.md) that apply to an HRU. They are [checked daily](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L183-L190), before the day's plant growth, so the stress factor is that of the day before.

**Plant stress.** The condition is `w_stress`. [`conditions.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/conditions.f90#L71-L85):

```fortran
          pl_sum = 0
          strs_sum = 0.
          do ipl = 1, pcom(ob_num)%npl
            if (pcom(ob_num)%plcur(ipl)%gro == "y") then
              pl_sum = pl_sum + 1
              strs_sum = strs_sum + pcom(ob_num)%plstr(ipl)%strsw
            end if
          end do
          if (pl_sum > 0) then
            strs_sum = strs_sum / pl_sum
          else
            strs_sum = 1.
          end if

          call cond_real (ic, strs_sum, d_tbl%cond(ic)%lim_const, idtbl)
```

**Dry soil.** The condition is `soil_water`. The operator in [lim_op](../../../../introduction-1/decision-tables/lum.dtl/lim_op.md) decides how the limit is calculated. With a value of 0.5, `*` sets the limit to half of field capacity, but `-` sets it only 0.5 mm below field capacity. [`conditions.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/conditions.f90#L298-L310):

```fortran
          !perform operation on target variable to get target
          select case ((d_tbl%cond(ic)%lim_op))
          case ("*")
            targ = targ_val * d_tbl%cond(ic)%lim_const
          case ("+")
            targ = targ_val + d_tbl%cond(ic)%lim_const
          case ("-")
            targ = targ_val - d_tbl%cond(ic)%lim_const
          case ("/")
            targ = targ_val / d_tbl%cond(ic)%lim_const
          end select

          call cond_real (ic, soil(ob_num)%sw, targ, idtbl)
```

**Standing water.** The condition is `wet_depth`, and the irrigation action has the name `ponding`. [`actions.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L272-L278):

```fortran
            if (d_tbl%act(iac)%name=='ponding') then !paddy irrigation
              hru(j)%irr_hmax = d_tbl%act(iac)%const !mm
              hru(j)%irr_hmin = d_tbl%act(iac)%const2 !mm
              irrig(j)%applied = max(0.,d_tbl%act(iac)%const-wet_ob(j)%depth*1000.) * irrop_db(irrop)%eff * &
                        (1. - irrop_db(irrop)%surq) !mm
              irrig(j)%runoff = max(0.,d_tbl%act(iac)%const-wet_ob(j)%depth*1000.) * irrop_db(irrop)%surq   !mm
              irrig(j)%demand = max(0.,d_tbl%act(iac)%const-wet_ob(j)%depth*1000.) * hru(j)%area_ha * 10.       ! m3 = mm * ha * 10.
```

**Irrigation actions.** Three actions in [act_typ](../../../../introduction-1/decision-tables/lum.dtl/act_typ.md) apply water. All take the efficiency and runoff ratio from a record in [irr.ops](../../../../introduction-1/management-practices/irr.ops/README.md):

| Action | Amount | Source of the water |
| --- | --- | --- |
| [`irrigate`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L263-L363) | [const](../../../../introduction-1/decision-tables/lum.dtl/const.md) in the table | The channel, reservoir, or aquifer named in the table; other entries mean an unlimited source |
| [`irr_demand`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L126-L168) with `unlim` in [fp](../../../../introduction-1/decision-tables/lum.dtl/fp.md) | [amt_mm](../../../../introduction-1/management-practices/irr.ops/irr_amt.md) in [irr.ops](../../../../introduction-1/management-practices/irr.ops/README.md) | Unlimited |
| [`irr_wallo`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L243-L260) | [const](../../../../introduction-1/decision-tables/lum.dtl/const.md) in the table | [Water allocation](../water-allocation-balance.md) |

If a channel, reservoir, or aquifer holds no more than the full amount, `irrigate` applies nothing.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $\overline{S}_{w}$ | `strs_sum` | Calculated |
| $S_{w,i}$ | `pcom(ob_num)%plstr(ipl)%strsw` | Stress factor of the day before |
| $n$ | `pl_sum` | Number of plants growing |
| $SW$ | `soil(ob_num)%sw` | Water in the soil profile |
| $FC$ | `soil(ob_num)%sumfc` | Soil profile at field capacity |
| $D$ | `d_tbl%cond(ic)%lim_const` | [lim_const](../../../../introduction-1/decision-tables/lum.dtl/lim_const.md) |
| $d$ | `max(0., d_tbl%act(iac)%const - wet_ob(j)%depth * 1000.)` | Calculated |
| $h_{\text{target}}$ | `d_tbl%act(iac)%const` | [const](../../../../introduction-1/decision-tables/lum.dtl/const.md) |
| $h$ | `wet_ob(j)%depth * 1000.` | Depth of standing water |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (6)</summary>

* **Limits that do not work with `irr_demand`:** The action does not [count its applications](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L143-L167), so the limit per year in the table has no effect. It also does not add to the yearly irrigation total, so a limit on that total has no effect either. In tests with a limit of 2 applications or 50 mm per year, `irr_demand` irrigated on all 31 days of July, and `irrigate` on 2 days (confirmed by run).
* **Runoff with `irr_demand`:** The runoff is [multiplied by the efficiency](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L149-L150), unlike in the other actions. For 50 mm with an efficiency of 0.7 and a runoff ratio of 0.2, it is 7 mm instead of 10 mm (confirmed by run).
* **`irr_demand` in water allocation:** Without `unlim`, the action sets a demand but [no amount to apply](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L143-L152). Water allocation then [counts the water as delivered](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_pou_deliv.f90#L53-L64), but the field receives none. With the name `ponding`, the same happens. The action `irr_wallo` avoids this (from source reading).
* **Daily limit in water allocation:** The irrigation of a field is set before the [daily limit is checked](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_pou_deliv.f90#L45-L51). If the limit is exceeded, the irrigation is not canceled, although no water is counted as delivered (from source reading).
* **Substances in the irrigation water:** Sediment and nutrients are [removed from the channel or reservoir](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L320-L338) with the water, but not added to the field (from source reading).
* **Salts and other constituents from a reservoir:** They [stay in the reservoir](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L337-L340) when water is taken from it (from source reading).

The issues with irrigation runoff listed under [Manual Application of Irrigation](manual-application-of-irrigation.md) also apply here.

</details>

### Changes from SWAT 2009

* Decision tables replace the automatic irrigation operation. Plant stress and soil water remain possible triggers, and many other conditions can be added.
* Flooded fields can be refilled to a target depth.
* The number of applications or the total amount per year can be limited.
* SWAT 2009 applied up to a maximum amount, limited by the water in the source. SWAT+ applies the full amount or nothing.

The automatic irrigation inputs of SWAT 2009 (Table 6:2-1) correspond to these SWAT+ inputs:

| SWAT 2009 input | SWAT+ input |
| --- | --- |
| MONTH/DAY or HUSC, and MGT_OP = 10 | Conditions and actions of the table in [lum.dtl](../../../../introduction-1/decision-tables/lum.dtl/README.md) |
| WSTRS_ID | [var](../../../../introduction-1/decision-tables/lum.dtl/var.md) `w_stress` or `soil_water` |
| AUTO_WSTR | [lim_const](../../../../introduction-1/decision-tables/lum.dtl/lim_const.md) |
| IRR_EFF | [eff_frac](../../../../introduction-1/management-practices/irr.ops/irr_eff.md) |
| IRR_ASQ | [sumq_frac](../../../../introduction-1/management-practices/irr.ops/surq_rto.md) |
| IRRSC and IRRNO | [obj](../../../../introduction-1/decision-tables/lum.dtl/obj-1.md) and [obj_num](../../../../introduction-1/decision-tables/lum.dtl/obj_num-1.md) of the action, or the points of diversion in water allocation |
| FLOWMIN, DIVMAX, FLOWFR | Limits in [place_of_use.wro](../../../../introduction-1/water-allocation/place_of_use.wro/README.md) |

### Related literature

* Arnold, J. G., K. Bieger, M. J. White, R. Srinivasan, J. D. Dunbar, and P. M. Allen. (2018). Use of decision tables to simulate management in SWAT+. *Water*, 10(6), 713. [DOI](https://doi.org/10.3390/w10060713)
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 6:2.1.2, Table 6:2-1, p. 376. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=403)
