# Manual Application of Irrigation

A manual irrigation event can be scheduled by calendar date or by reaching a heat-unit threshold. The specified irrigation depth serves as the starting depth for the event. The surface runoff ratio assigns part of that depth to immediate surface runoff, while the in-field efficiency scales the remaining fraction that enters the soil or ponded surface storage:

$$
d_{\text{app}} = d_{\text{event}}\,\eta\,(1 - f_{\text{run}})
$$

where:

* $d_{\text{app}}$ is the irrigation depth supplied to soil routing or ponded storage (mm),
* $d_{\text{event}}$ is the specified event irrigation depth (mm),
* $\eta$ is the in-field irrigation efficiency (dimensionless), and
* $f_{\text{run}}$ is the irrigation surface runoff ratio (dimensionless).

$$
d_{\text{run}} = d_{\text{event}}\,f_{\text{run}}
$$

where:

* $d_{\text{run}}$ is the depth assigned to irrigation surface runoff (mm),
* $d_{\text{event}}$ is the specified event irrigation depth (mm), and
* $f_{\text{run}}$ is the irrigation surface runoff ratio (dimensionless).

On an unponded field, the applied water enters the top soil layer and moves downward through [soil water routing](../../../section-2-hydrology/chapter-2-3-soil-water/2-3.2-percolation.md); field capacity sets the threshold for gravity drainage, and a prescribed event depth can exceed the soil water deficit. On a wetland or paddy hydrologic response unit (HRU), applied water enters aboveground ponded storage before seeping into the soil. Drip, sprinkler, flood, and furrow practices are represented through the event depth, efficiency, and runoff ratio.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Applied irrigation depth $d_{\text{app}}$ | Unnumbered | Direct in [`mgt_sched.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L358-L363) (and `irpm` at `#L572-L576`, missing reader crosswalk). |
| Irrigation runoff depth $d_{\text{run}}$ | Unnumbered | Direct in [`mgt_sched.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L362); applied before efficiency loss (unlike `irr_demand` / `wet_irrp`). |

#### Schedule execution and routing

[`mgt_operatn.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_operatn.f90#L46-L85) triggers scheduled operations by date or heat units (capping same-date dispatch at one pass through the schedule). [`mgt_read_irrops.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_read_irrops.f90#L39-L52) reads `irr.ops` into `irrop_db` (defined in [`mgt_operations_module.f90#L5-L15`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_operations_module.f90#L5-L15)), and [`read_mgtops.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/read_mgtops.f90#L94-L105) resolves names for `irrm` and `irrp` only.

[`mgt_sched.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L358-L363)

```fortran
          case ("irrm")  !! date scheduled irrigation operation
            ipl = 1
            irrop = mgt%op1                        !irrigation amount (mm) from irr.ops data base
            irrig(j)%applied = irrop_db(irrop)%amt_mm * irrop_db(irrop)%eff * (1. - irrop_db(irrop)%surq)
            irrig(j)%runoff = irrop_db(irrop)%amt_mm * irrop_db(irrop)%surq
            pcom(j)%days_irr = 1            ! reset days since last irrigation
```

Scheduled `irrm` performs no withdrawal from a source object and ignores `dep_mm`, `no3`, `po4`, and `salt` in `irrop_db` (only continuous paddy scheduling copies `no3` and `salt`, and only `no3` is added to ponded storage in [`wetland_control.f90#L80-L81`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L80-L81)). On unponded HRUs, [`surface.f90#L56-L57`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/surface.f90#L56-L57) adds `irrig(j)%runoff` into `surfq(j)` before [`hru_control.f90#L345-L352`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L345-L352) computes `inflpcp = max(0., precip_eff - surfq(j))`, while [`swr_percmain.f90#L71-L75`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmain.f90#L71-L75) adds `irrig(j)%applied` separately into `sepday`.

[`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L80-L81)

```fortran
      wet(j)%flo =  wet(j)%flo + irrig(j)%applied * wsa1 !m3
      wet(j)%no3 = wet(j)%no3 + irrig(j)%no3 * irrig(j)%applied * wsa1 * 0.001 !kg
```

Suspected defects tracked in [Model issues](../../../../../MODEL_ISSUES.md): repeated same-day `irrm` events overwrite `irrig(j)%applied` and `%runoff` while adding both to `hru(j)%irr_yr` ([`mgt_sched.f90#L366`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L366)); `read_mgtops` omits `"irpm"`, leaving `mgt%op1 == 0` ([`mgt_sched.f90#L572-L580`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L572-L580)); and adding `irrig%runoff` to `surfq` before subtracting `surfq` from `precip_eff` reduces rainfall infiltration on irrigated wet days.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $d_{\text{app}}$ | `irrig(j)%applied` | Computed in [`mgt_sched.f90#L361`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L361) |
| $d_{\text{run}}$ | `irrig(j)%runoff` | Computed in [`mgt_sched.f90#L362`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L362) |
| $d_{\text{event}}$ | `irrop_db(irrop)%amt_mm` | [amt_mm](../../../../introduction-1/management-practices/irr.ops/irr_amt.md) in `irr.ops` |
| $\eta$ | `irrop_db(irrop)%eff` | [eff_frac](../../../../introduction-1/management-practices/irr.ops/irr_eff.md) in `irr.ops` |
| $f_{\text{run}}$ | `irrop_db(irrop)%surq` | [sumq_frac](../../../../introduction-1/management-practices/irr.ops/surq_rto.md) in `irr.ops` |

### Changes from SWAT 2009

* Retains date and heat-unit scheduling, irrigation efficiency, and surface runoff ratio while moving irrigation parameters into named irrigation operation records.
* Applies the scheduled depth without debiting a source object (source-constrained withdrawals use decision tables, continuous paddy refills, or water allocation).
* Leaves declared subsurface application depth, phosphate, and bulk salt fields unused on the manual scheduled pathway.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §6:2.1.1 and Table 6:2-1, pp. 375–376. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=402)
