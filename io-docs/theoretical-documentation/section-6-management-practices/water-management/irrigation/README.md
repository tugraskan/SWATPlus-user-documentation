# Irrigation

Irrigation supplements rainfall on a hydrologic response unit (HRU). The model can apply a fixed [scheduled event](manual-application-of-irrigation.md) or use a decision table to trigger an application based on conditions such as plant water stress or soil water content. A demand is a request for water. To evaluate requests against an available supply, the model expresses the requested depth as a volume.

$$
V_{\mathrm{req}} = 10\,A\,d_{\mathrm{req}} \qquad \text{6:2.1.1}
$$

where:

- $V_{\mathrm{req}}$ is the requested volume ($\text{m}^3$).
- $A$ is the HRU area (ha).
- $d_{\mathrm{req}}$ is the requested depth (mm).

Supply may come from a channel, reservoir, aquifer, or external source, depending on the irrigation pathway. [Water allocation](../water-allocation-balance.md) tracks diversions and deliveries. A request can go unmet when the remaining supply is insufficient for the whole event. The applied water enters ordinary soil water routing on an unponded HRU. On a wetland or paddy HRU, it first enters aboveground storage, and seepage then supplies the soil.

A continuous paddy schedule starts or adjusts irrigation to replenish surface storage when the ponding depth falls below the trigger depth. The refill request accounts for that day's rainfall; see [Inflow to Wetlands and Paddies](../../../section-8-water-bodies/impoundment-water-routing/ponds-wetlands/inflow.md).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 6:2.1.1 Requested irrigation volume | $V_{\mathrm{req}} = 10\,A\,d_{\mathrm{req}}$ | **Direct**. [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L143-L145) applies the HRU depth-to-volume conversion. |
| Rain-adjusted paddy refill request | Not an equation | **Direct**. [wet_irrp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_irrp.f90#L24-L28) subtracts existing ponding and rainfall, floors the deficit at zero, and converts to volume. |
| Scheduled ponding trigger | Not an equation | **Code-only safeguard**. [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L537-L556) sets the 90% trigger or turns refill off when the target override is zero. |
| Refill storage cutoff and withdrawal cap | Not an equation | **Code-only safeguard**. [wet_irrp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_irrp.f90#L61-L83) checks the source volume and caps the withdrawal at 99% of storage in the channel and reservoir branches. |
| Decision-table application and source limit | Not an equation | **Modified**. [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L143-L151) and [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L242-L338) distinguish unlimited delivery, ordinary or ponding demand, and full-event storage tests. |
| Water-allocation delivery | Not an equation | **Modified**. [wallo_pou_deliv.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_pou_deliv.f90#L40-L64) and [wallo_pou_deliv.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_pou_deliv.f90#L88-L99) apply full-event checks. The daily limit branch can leave the applied depth set after rejection. |
| Continuous refill accounting | Not an equation | **Modified**. [wet_irrp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_irrp.f90#L88-L110) and [time_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/time_control.f90#L235-L239) expose the aquifer unit mismatch and daily efficiency reset described below. |
| Soil routing and ponded storage | Not an equation | **Direct**. [swr_percmain.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmain.f90#L69-L75) supplies the top soil layer, and [wetland_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L79-L81) and [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L344-L351) route wetland irrigation through ponding and seepage. |

#### Decision rules and supply

[hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L183-L190) evaluates configured automatic operations. [conditions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/conditions.f90#L66-L85) evaluates plant water stress and [conditions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/conditions.f90#L283-L311) handles soil water conditions. [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L126-L151) converts `irr_demand` from depth to volume. In the nonponding branch, the demand depth comes from the action constant. With `unlim`, the applied depth uses the named irrigation operation's depth, efficiency, and runoff fraction, and its runoff is also scaled by efficiency. For the `irrigate` and `irr_wallo` actions, the action depth sets both demand and application calculations, with the ponding variant using the deficit to the target and no rainfall deduction in these branches. Their runoff is computed from the depth before efficiency. [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L242-L260) · [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L263-L283)

The conversion is shown in [`actions.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L143-L145):

```fortran
              if (pcom(j)%dtbl(idtbl)%num_actions(iac) <= Int(d_tbl%act(iac)%const2)) then
                irrop = d_tbl%act_typ(iac)      ! irrigation application type in irr.ops
                irrig(j)%demand = d_tbl%act(iac)%const * hru(j)%area_ha * 10.       ! m3 = mm * ha * 10.
```

Direct `irrigate` withdrawals from aquifers, channels, and reservoirs require source storage strictly greater than demand. Water-allocation irrigation first evaluates the HRU decision table, then tests cumulative demand against the daily place-of-use rate limit and individual demand against the remaining delivered volume. Equality with remaining volume rejects the application. The checks provide no partial application in these branches. [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L285-L338) · [wallo_pou_deliv.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_pou_deliv.f90#L40-L64) · [wallo_pou_deliv.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_pou_deliv.f90#L88-L95)

The delivery routine sets application and runoff through the action before checking the daily limit. A failed outer limit test skips the block that clears irrigation on rejection. A table that already set a positive applied depth can therefore leave it set without recording that HRU's delivery. This is a suspected bug in the current SWAT+ source from source inspection. [wallo_pou_deliv.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_pou_deliv.f90#L40-L57) · [wallo_pou_deliv.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_pou_deliv.f90#L88-L99)

#### Continuous paddy irrigation

The scheduled `irrp` operation sets the trigger to 90% of the target. The positive schedule override supplies the target in millimeters, a negative override takes it from the named operation's depth, and zero turns the schedule off. The HRU routine checks the trigger before calling the paddy refill routine. [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L529-L559) · [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L326-L338)

The refill demand is calculated in `wet_irrp`; the excerpt is on the [Paddy Operations](../../general-management/paddy-operations.md) page.

The refill routine can withdraw from channel or reservoir storage with a 99% cap on the available volume, subject to a small storage cutoff. The aquifer branch compares a cubic-meter request with aquifer storage in millimeters ([aquifer_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/aquifer_module.f90#L40-L40)) and treats the resulting storage depth as a delivery volume. This is a suspected unit bug in the current SWAT+ source. The direct decision-table aquifer withdrawal converts stored depth to volume for the comparison. [wet_irrp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_irrp.f90#L61-L100) · [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L288-L302)

The daily reset clears irrigation efficiency. The schedule sets it on the day the operation runs, and the refill routine's assignments that would reload efficiency and runoff fraction are commented out. On a subsequent refill day with no operation reassigning efficiency, the routine can withdraw water and calculate zero applied depth. This is a suspected bug in the current SWAT+ source. [time_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/time_control.f90#L235-L239) · [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L529-L535) · [wet_irrp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_irrp.f90#L107-L110)

On a wetland or paddy HRU, the land surface runoff branch clears irrigation runoff before the wetland calculation. Irrigation is added to storage and the wetland seepage depth supplies soil routing. [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L312-L321) · [wetland_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L79-L81) · [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L334-L351) · [swr_percmain.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmain.f90#L69-L75)

Inputs and state used on this page:

- Decision-table action, constants, and option: `d_tbl%act(iac)%typ`, `const`, `const2`, `option`. Input: [act_typ](../../../../introduction-1/decision-tables/lum.dtl/act_typ.md), [const](../../../../introduction-1/decision-tables/lum.dtl/const.md), [const2](../../../../introduction-1/decision-tables/lum.dtl/const2.md), [option](../../../../introduction-1/decision-tables/lum.dtl/option.md)
- Daily place-of-use rate limit: `rate_max * 86400.` (m³/day). Input: [rate_max](../../../../introduction-1/water-allocation/place_of_use.wro/rate_max.md)
- Continuous paddy source and target control: `mgt%op2`, `mgt%op3`, `hru(j)%irr_hmax` (also copied to source index). Input: [op_data2](../../../../introduction-1/landuse-and-management/management.sch/op_data2.md), [op_data3](../../../../introduction-1/landuse-and-management/management.sch/op_data3.md)
- Irrigation depth, efficiency, and runoff fraction: `irrop_db%amt_mm`, `irrop_db%eff`, `irrop_db%surq`. Input: [irr_amt](../../../../introduction-1/management-practices/irr.ops/irr_amt.md), [irr_eff](../../../../introduction-1/management-practices/irr.ops/irr_eff.md), [surq_rto](../../../../introduction-1/management-practices/irr.ops/surq_rto.md)
- Paddy irrigation nitrate load: `irrig(j)%no3` (mg/L) -> `wet(j)%no3` (kg). Input: [irr_no3n](../../../../introduction-1/management-practices/irr.ops/irr_no3n.md); see [Manual Application of Irrigation](manual-application-of-irrigation.md)

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $V_{\mathrm{req}}$ ($\text{m}^3$) | `irrig(j)%demand` | Compared with the available supply |
| $A$ (ha) | `hru(j)%area_ha` | HRU area |
| $d_{\mathrm{req}}$ (mm) | `d_tbl%act(iac)%const` | [const](../../../../introduction-1/decision-tables/lum.dtl/const.md) in `lum.dtl` |

### Changes from SWAT 2009

SWAT 2009 §6:2.1 described automatic irrigation using a water-stress or soil-storage threshold, with source identifiers and stream diversion controls in the management inputs. SWAT+ uses object references and decision-table conditions, with water allocation available for explicit withdrawals and deliveries. The historical statement that SWAT applies whatever water remains when the full request exceeds available supply does not describe the full-event tests above.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §6:2.1. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Sánchez-Gómez, A., J.G. Arnold, K. Bieger, N. Čerkasova, N.B. Sammons, S. Martínez-Pérez, and E. Molina-Navarro. 2025. Modelling water management using SWAT+: Application of reservoirs release tables and the new water allocation module in a highly managed river basin. _Water Resources Management_ 39:2357–2399. [doi:10.1007/s11269-024-04071-9](https://doi.org/10.1007/s11269-024-04071-9).
