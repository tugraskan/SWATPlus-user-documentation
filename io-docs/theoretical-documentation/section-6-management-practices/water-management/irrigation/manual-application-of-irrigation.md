# Manual Application of Irrigation

A manual irrigation event can be scheduled by calendar date or by reaching a heat-unit threshold. The specified irrigation depth is the starting depth for the event. The runoff fraction partitions it, and the in-field efficiency reduces the portion entering the soil or ponded storage.

$$
d_{\mathrm{app}} = d_{\mathrm{event}}\,\eta (1-f_{\mathrm{run}}) \qquad \text{6:2.1.2}
$$

where:

- $d_{\mathrm{app}}$ is irrigation depth supplied to soil routing or ponded storage ($\mathrm{mm}$).
- $d_{\mathrm{event}}$ is the specified event depth ($\mathrm{mm}$).
- $\eta$ is in-field irrigation efficiency (dimensionless).
- $f_{\mathrm{run}}$ is the irrigation runoff fraction (dimensionless).

The runoff share is:

$$
d_{\mathrm{run}} = d_{\mathrm{event}} f_{\mathrm{run}} \qquad \text{6:2.1.3}
$$

where:

- $d_{\mathrm{run}}$ is depth assigned to irrigation runoff ($\mathrm{mm}$).
- $d_{\mathrm{event}}$ is the specified event depth ($\mathrm{mm}$).
- $f_{\mathrm{run}}$ is the irrigation runoff fraction (dimensionless).

The scheduled event applies the runoff fraction to the original depth before efficiency losses.

On a field without surface storage, the applied water enters the top soil layer. [Soil water routing](../../../section-2-hydrology/chapter-2-3-soil-water/2-3.2-percolation.md) adds water layer by layer. Field capacity sets the threshold for gravity drainage, and water can remain above it while drainage proceeds. The prescribed event depth can exceed the soil water deficit. On a wetland or paddy HRU, the applied water enters surface storage before seeping into the soil. Drip, sprinkler, flood, and furrow practices can be represented through the event depth, efficiency, and runoff fraction. Paddy surface storage is a separate hydrologic configuration.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 6:2.1.2 Applied irrigation depth | $d_{\mathrm{app}} = d_{\mathrm{event}}\,\eta (1-f_{\mathrm{run}})$ | **Direct**. [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L360-L361) applies efficiency to the fraction remaining after runoff. |
| 6:2.1.3 Irrigation runoff depth | $d_{\mathrm{run}} = d_{\mathrm{event}} f_{\mathrm{run}}$ | **Direct**. [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L360-L362) applies the runoff fraction to the nominal depth. |
| Calendar or heat-unit trigger | Not an equation | **Direct**. [mgt_operatn.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_operatn.f90#L46-L78) checks the date and accumulated heat-unit fraction. |
| Same-date loop limit | Not an equation | **Code-only safeguard**. [mgt_operatn.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_operatn.f90#L48-L62) limits the calendar loop to one pass through the schedule. Individual depth assignments can still overwrite an earlier event. |
| Direct supply withdrawal on scheduled field irrigation | Not an equation | **Not implemented**. [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L358-L366) assigns depth without debiting a source. |
| Runoff and soil or ponded routing | Not an equation | **Modified**. [surface.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/surface.f90#L48-L57) and [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L344-L352) expose the ordinary HRU rainfall-infiltration issue. [swr_percmain.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmain.f90#L69-L75) and [wetland_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L79-L81) supply soil or storage according to HRU configuration. |
| Equipment-specific hydraulics and subsurface layer placement | Not an equation | **Not implemented**. [mgt_operations_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_operations_module.f90#L5-L14) declares the placement depth. [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L358-L363) uses the common calculation and [swr_percmain.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmain.f90#L69-L75) takes the result as top-layer input. |
| Nitrate, phosphate, and salt delivery | Not an equation | **Modified**. [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L529-L535) and [wetland_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L79-L81) connect the scheduled paddy nitrate input to a storage load. See the constituent limits above. |

#### Schedule and application

[mgt_operatn.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_operatn.f90#L46-L62) runs operations matching the calendar date. [mgt_operatn.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_operatn.f90#L64-L78) compares the scheduled heat-unit fraction with the base or growing-plant heat-unit fraction and runs the operation when the current fraction exceeds the positive threshold. [mgt_read_irrops.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_read_irrops.f90#L41-L50) reads operation records in the field order in [mgt_operations_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_operations_module.f90#L5-L15). [read_mgtops.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/read_mgtops.f90#L94-L105) resolves the operation name for `irrm` and `irrp`.

The `irrm` branch assigns both scheduled depths directly from the named record. It performs no source withdrawal. It also adds applied depth to the yearly irrigation counter ([mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L365-L366)). The scheduled depth assignments are shown below. [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L358-L363)

```fortran
          case ("irrm")  !! date scheduled irrigation operation
            ipl = 1
            irrop = mgt%op1                        !irrigation amount (mm) from irr.ops data base
            irrig(j)%applied = irrop_db(irrop)%amt_mm * irrop_db(irrop)%eff * (1. - irrop_db(irrop)%surq)
            irrig(j)%runoff = irrop_db(irrop)%amt_mm * irrop_db(irrop)%surq
            pcom(j)%days_irr = 1            ! reset days since last irrigation
```

When two scheduled `irrm` events run for the same HRU on the same day, these assignments replace the first event's depths before routing, although the annual counter adds both. The `irpm` paddy event handler uses the same equations, but the schedule reader does not crosswalk `irpm` to a named record, leaving the operation index at its default of zero. These are suspected bugs in the current SWAT+ source. [mgt_operatn.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_operatn.f90#L48-L62) · [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L358-L366) · [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L572-L580) · [read_mgtops.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/read_mgtops.f90#L94-L105) · [mgt_operations_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_operations_module.f90#L164-L168)

#### Runoff, infiltration, and constituents

The ordinary HRU sequence calls daily evapotranspiration before scheduled management. Surface runoff from irrigation is added after rainfall runoff is calculated, then the combined runoff is subtracted from effective precipitation before flooring that term at zero. As a result, on days with both rainfall infiltration and prescribed irrigation runoff, the irrigation runoff subtracts from rainfall infiltration as well as being routed out. This is a suspected water balance bug in the current SWAT+ source. The soil routing routine separately adds applied irrigation to the water entering the top layer, and routes drainable water downward. [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L305-L314) · [surface.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/surface.f90#L48-L57) · [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L344-L352) · [swr_percmain.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmain.f90#L69-L75) · [swr_percmain.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmain.f90#L86-L114)

[mgt_operations_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_operations_module.f90#L5-L14) declares a subsurface application depth, but there is no active use of that record field to choose a soil layer. The scheduled application uses the same depth, efficiency, and runoff calculation for different equipment types. On an HRU configured for surface storage, irrigation enters the ponded store and the soil receives seepage. [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L358-L363) · [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L334-L351) · [wetland_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L79-L81)

Scheduled `irrm` does not load nitrate, phosphate, or salt from the operation into the HRU. Continuous paddy scheduling copies the nitrate and bulk salt concentrations. The wetland routine uses the nitrate concentration to add mass in proportion to applied water volume. Both additions are made in [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L80-L81):

```fortran
      wet(j)%flo =  wet(j)%flo + irrig(j)%applied * wsa1 !m3
      wet(j)%no3 = wet(j)%no3 + irrig(j)%no3 * irrig(j)%applied * wsa1 * 0.001 !kg
```

The bulk salt field copied by the schedule has no active consumer on this path, and the irrigation operation's phosphate field is read into the database without being used by these application routines. Water-allocation delivery reduces its available-water mixture proportionally, but the HRU nutrient additions and calls for salt and other constituent delivery are absent or commented out in this branch. [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L358-L366) · [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L529-L535) · [wetland_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L79-L81) · [wallo_pou_deliv.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_pou_deliv.f90#L62-L78)

Inputs and state used on this page:

- Calendar and heat-unit triggers: `mgt%mon`, `mgt%day`, `mgt%hu_sch`. Input: [mon](../../../../introduction-1/landuse-and-management/management.sch/mon.md), [day](../../../../introduction-1/landuse-and-management/management.sch/day.md), [hu_sch](../../../../introduction-1/landuse-and-management/management.sch/hu_sch.md)
- Operation type and named irrigation record: `mgt%op_typ`, `mgt%op_char` (`mgt%op1`). Input: [op_typ](../../../../introduction-1/landuse-and-management/management.sch/op_typ.md), [op_data1](../../../../introduction-1/landuse-and-management/management.sch/op_data1.md)
- Event depth, efficiency, and runoff ratio: `irrop_db(irrop)%amt_mm`, `eff`, `surq`. Input: [irr_amt](../../../../introduction-1/management-practices/irr.ops/irr_amt.md), [irr_eff](../../../../introduction-1/management-practices/irr.ops/irr_eff.md), [surq_rto](../../../../introduction-1/management-practices/irr.ops/surq_rto.md)
- Subsurface application depth: `irrop_db%dep_mm` (unused in layer placement). Input: [irr_dep](../../../../introduction-1/management-practices/irr.ops/irr_dep.md)
- Irrigation nitrate, phosphate, and bulk salt: `irrop_db%no3n`, `po4`, `salt` (`irrp` uses `no3n` only). Input: [irr_no3n](../../../../introduction-1/management-practices/irr.ops/irr_no3n.md), [irr_po4](../../../../introduction-1/management-practices/irr.ops/irr_po4.md), [irr_salt](../../../../introduction-1/management-practices/irr.ops/irr_salt.md)

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $d_{\mathrm{event}}$ (mm) | `irrop_db(irrop)%amt_mm` | [irr\_amt](../../../../introduction-1/management-practices/irr.ops/irr_amt.md) in `irr.ops` |
| $d_{\mathrm{app}}$ (mm) | `irrig(j)%applied` | Assigned in `mgt_sched` |
| $d_{\mathrm{run}}$ (mm) | `irrig(j)%runoff` | Assigned in `mgt_sched` |
| $\eta$ | `irrop_db(irrop)%eff` | [irr\_eff](../../../../introduction-1/management-practices/irr.ops/irr_eff.md) in `irr.ops` |
| $f_{\mathrm{run}}$ | `irrop_db(irrop)%surq` | [surq\_rto](../../../../introduction-1/management-practices/irr.ops/surq_rto.md) in `irr.ops` |

### Changes from SWAT 2009

The SWAT 2009 theory manual §6:2.1.1 describes scheduling by date or heat units and explains the purpose of irrigation efficiency and the runoff ratio. SWAT+ keeps those concepts. The equations above describe the pinned scheduled calculation and carry no inherited equation numbers. Specifying irrigation for salt leaching changes the water available for drainage, but the manual event does not itself add salt from the irrigation operation record.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §6:2.1.1. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
