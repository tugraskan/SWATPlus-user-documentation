# Pesticide Application

A pesticide operation applies a specified mass per unit area to a hydrologic response unit (HRU). Application efficiency is the fraction of that mass that reaches the vegetation and soil.

$$M_{\text{eff}} = e M \qquad \text{6:1.10.1}$$

where $M_{\text{eff}}$ is the effective deposited mass and $M$ is the nominal application (both kg pesticide/ha), and $e$ is application efficiency (dimensionless).

The canopy intercepts a share of the effective application. Ground cover increases with the total leaf area of the plant community.

$$g = \frac{1.99532-\operatorname{erfc}(1.333L-2)}{2.1} \qquad \text{6:1.10.2}$$

where $g$ is the calculated ground cover fraction (dimensionless), $L$ is the sum of current plant leaf area indices (m² leaf area per m² ground area), and $\operatorname{erfc}$ is the complementary error function with dimensionless input and output.

$$M_{\text{fol}} = g M_{\text{eff}} \qquad \text{6:1.10.3}$$

where $M_{\text{fol}}$ is the total foliage deposit (kg pesticide/ha), $g$ is the cover fraction bounded below by zero (dimensionless), and $M_{\text{eff}}$ is the effective application (kg pesticide/ha). Each plant receives a share proportional to its contribution to total leaf area.

$$M_{\text{soil}} = (1-g) M_{\text{eff}} \qquad \text{6:1.10.4}$$

where $M_{\text{soil}}$ is the total deposit to the receiving soil layers (kg pesticide/ha), $g$ is the cover fraction bounded below by zero (dimensionless), and $M_{\text{eff}}$ is the effective application (kg pesticide/ha). The placement fraction assigns the soil deposit to the surface and the next layer.

Rain can subsequently move residue from foliage to surface soil. Residue on foliage and in soil degrades according to the respective half-lives.

### Source Code Implementation

[mgt_operatn.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_operatn.f90#L46-L72) dispatches management operations by calendar date or heat units. The scheduled pesticide operation and the decision-table action multiply the entered rate by the chemical application method's `app_eff` before calling the application routine. The decision-table reader resolves the selected pesticide against the configured pesticide list. [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L417-L431), [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L754-L764), [dtbl_lum_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/dtbl_lum_read.f90#L241-L255), [mgt_read_chemapp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_read_chemapp.f90#L44-L46).

[pest_apply.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_apply.f90#L36-L54)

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

Foliage receives pesticide in proportion to each plant's current leaf area index when the sum exceeds `1.e-6`. The soil-reaching fraction is divided between layers 1 and 2 using `surf_frac`. Daily application summaries add contributions from successive events. [pest_apply.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_apply.f90#L45-L60).

On days with at least 2.54 mm of precipitation, wash-off moves a fraction of each plant's residue to layer 1, capped at the mass on that plant. The reported daily wash amount is overwritten for each processed plant, a suspected reporting bug when several plants contribute. The pesticide database reader computes daily foliage and soil survival factors as the exponential of −0.693 divided by the respective positive half-life and sets the factor to zero for nonpositive half-lives. During degradation the model multiplies the existing mass by the survival factor, using the temperature-adjusted branch when enabled. [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L511-L518), [pest_washp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_washp.f90#L26-L36), [pest_parm_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_parm_read.f90#L48-L67), [pest_decay.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_decay.f90#L47-L57), [pest_decay.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_decay.f90#L73-L86).

#### Inputs used in pesticide application and fate

| Input | How SWAT+ uses it |
| --- | --- |
| [Scheduled product](../../../introduction-1/landuse-and-management/management.sch/op_data1.md), [method](../../../introduction-1/landuse-and-management/management.sch/op_data2.md), [rate](../../../introduction-1/landuse-and-management/management.sch/op_data3.md) | Identify the pesticide and application method and supply the nominal rate in kg/ha. |
| [Decision-table product](../../../introduction-1/decision-tables/lum.dtl/option.md), [method](../../../introduction-1/decision-tables/lum.dtl/fp.md), [rate](../../../introduction-1/decision-tables/lum.dtl/const.md) | Provide the corresponding decision-table inputs. |
| [Configured pesticides](../../../introduction-1/constituents/constituents.cs/pests.md), [pesticide database](../../../introduction-1/databases/pesticide.pes/README.md) | Identify simulated pesticides and their fate parameters. |
| [Application efficiency](../../../introduction-1/management-practices/chem_app.ops/app_eff.md), [surface placement fraction](../../../introduction-1/management-practices/chem_app.ops/surf_frac.md) | Scale the applied rate and divide the soil deposit between the first two layers. |
| [Foliar wash-off fraction](../../../introduction-1/databases/pesticide.pes/frac_wash.md), [foliage half-life](../../../introduction-1/databases/pesticide.pes/hl_foliage.md), [soil half-life](../../../introduction-1/databases/pesticide.pes/hl_soil.md) | Control subsequent residue transfer and degradation. |

#### Equation-to-code status

| Equation or behavior | Status | Implementation at 43ce5456 |
| --- | --- | --- |
| 6:1.10.1 | Direct | [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L428-L431) and [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L761-L764) scale the nominal dose by application efficiency. |
| 6:1.10.2 | Direct | [pest_apply.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_apply.f90#L36-L42) uses the original report's canopy equation with the sum of current plant leaf area indices. |
| Cover floor and leaf area guard | Code-only safeguard | [pest_apply.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_apply.f90#L43-L49) floors cover at zero and avoids allocation by a near-zero leaf area sum. |
| 6:1.10.3 | Modified | [pest_apply.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_apply.f90#L46-L51) subdivides interception among plants by leaf area. |
| 6:1.10.4 | Modified | [pest_apply.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_apply.f90#L52-L54) partitions the soil-reaching mass between the first two layers. |
| Same-day applications | Direct | [pest_apply.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_apply.f90#L59-L60) accumulates foliage and soil application totals. |
| Wash-off and decay | Direct | [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L511-L518) calls subsequent fate processes. The wash-off transfer and the decay-factor initialization are in [pest_washp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_washp.f90#L26-L36) and [pest_parm_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_parm_read.f90#L51-L67). |
| Wash-off cap and nonpositive half-life handling | Code-only safeguard | [pest_washp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_washp.f90#L32-L35) caps transfer at available residue. [pest_parm_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_parm_read.f90#L58-L67) sets default survival to zero for nonpositive half-lives. |

### Changes from SWAT 2009

The application method now supplies efficiency and soil placement. Foliage interception is distributed across plants, and the part reaching soil can be incorporated into the second layer. The original report uses an offset of 2 in 6:1.10.2, matching the pinned implementation.

### Related literature

- **Tier A (primary checked).** Neitsch et al. (2011), *SWAT Theoretical Documentation, Version 2009*, section 6:1.10, p. 370, gives the numbered application and cover equations. This report is listed in [References](../../references.md). [TR-406](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=397)
- **Tier C (inherited).** Leonard, Knisel and Still (1987), *GLEAMS: Groundwater Loading Effects of Agricultural Management Systems*, is cited by SWAT 2009 for land-phase pesticide transport. It is listed in [References](../../references.md).
- **Tier E (code-only safeguard).** The cover floor, leaf area guard and nonpositive half-life handling follow the cited source.
