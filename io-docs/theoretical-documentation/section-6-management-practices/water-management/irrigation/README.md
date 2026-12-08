# Irrigation

Irrigation supplements rainfall on a hydrologic response unit (HRU). The model can apply a fixed [scheduled event](manual-application-of-irrigation.md) or use a decision table to trigger an application based on conditions such as plant water stress or soil water content. A demand is a request for water. To evaluate requests against an available supply, the model expresses the requested depth as a volume.

$$
V_{\mathrm{req}} = c_{\mathrm{ha}} A d_{\mathrm{req}}
$$

where $V_{\mathrm{req}}$ is requested volume ($\mathrm{m^3}$), $A$ is HRU area ($\mathrm{ha}$), $d_{\mathrm{req}}$ is requested depth ($\mathrm{mm}$), and $c_{\mathrm{ha}}$ is the conversion ($10\,\mathrm{m^3\,ha^{-1}\,mm^{-1}}$).

Supply may come from a channel, reservoir, aquifer, or external source, depending on the irrigation pathway. [Water allocation](../water-allocation-balance.md) tracks diversions and deliveries. A request can go unmet when the remaining supply is insufficient for the whole event. The applied water enters ordinary soil water routing on an unponded HRU. On a wetland or paddy HRU, it first enters aboveground storage, and seepage then supplies the soil.

A continuous paddy schedule starts or adjusts irrigation to replenish surface storage when the ponding depth falls below the trigger depth. The refill request accounts for that day's rainfall.

$$
d_{\mathrm{req}} = \max(0, h_{\mathrm{target}} - h - P)
$$

where $d_{\mathrm{req}}$ is refill request depth ($\mathrm{mm}$), $h_{\mathrm{target}}$ is the target ponding depth ($\mathrm{mm}$), $h$ is current ponding depth ($\mathrm{mm}$), and $P$ is daily precipitation ($\mathrm{mm}$).

### Source Code Implementation

#### Decision rules and supply

[hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L183-L190) evaluates configured automatic operations. [conditions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/conditions.f90#L66-L85) evaluates plant water stress and [conditions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/conditions.f90#L283-L311) handles soil water conditions. [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L126-L151) converts `irr_demand` from depth to volume. In the nonponding branch, the demand depth comes from the action constant. With `unlim`, the applied depth uses the named irrigation operation's depth, efficiency, and runoff fraction, and its runoff is also scaled by efficiency. For the `irrigate` and `irr_wallo` actions, the action depth sets both demand and application calculations, with the ponding variant using the deficit to the target and no rainfall deduction in these branches. Their runoff is computed from the depth before efficiency. [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L242-L260) · [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L263-L283)

Direct `irrigate` withdrawals from aquifers, channels, and reservoirs require source storage strictly greater than demand. Water-allocation irrigation first evaluates the HRU decision table, then tests cumulative demand against the daily place-of-use rate limit and individual demand against the remaining delivered volume. Equality with remaining volume rejects the application. The checks provide no partial application in these branches. [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L285-L338) · [wallo_pou_deliv.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_pou_deliv.f90#L40-L64) · [wallo_pou_deliv.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_pou_deliv.f90#L88-L95)

The delivery routine sets application and runoff through the action before checking the daily limit. A failed outer limit test skips the block that clears irrigation on rejection. A table that already set a positive applied depth can therefore leave it set without recording that HRU's delivery. This is a suspected bug in 43ce5456 from source inspection. [wallo_pou_deliv.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_pou_deliv.f90#L40-L57) · [wallo_pou_deliv.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_pou_deliv.f90#L88-L99)

#### Continuous paddy irrigation

The scheduled `irrp` operation sets the trigger to 90% of the target. The positive schedule override supplies the target in millimetres, a negative override takes it from the named operation's depth, and zero turns the schedule off. The HRU routine checks the trigger before calling the paddy refill routine. [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L529-L559) · [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L326-L338)

The refill demand is converted to cubic metres in [wet_irrp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_irrp.f90#L28-L28).

```fortran
      irrig(j)%demand = max(0., hru(j)%irr_hmax - wet_ob(j)%depth*1000. - w%precip) * wsa1 !m3
```

The refill routine can withdraw from channel or reservoir storage with a 99% cap on the available volume, subject to a small storage cutoff. The aquifer branch compares a cubic-metre request with aquifer storage in millimetres ([aquifer_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/aquifer_module.f90#L40-L40)) and treats the resulting storage depth as a delivery volume. This is a suspected unit bug in 43ce5456. The direct decision-table aquifer withdrawal converts stored depth to volume for the comparison. [wet_irrp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_irrp.f90#L61-L100) · [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L288-L302)

The daily reset clears irrigation efficiency. The schedule sets it on the day the operation runs, and the refill routine's assignments that would reload efficiency and runoff fraction are commented out. On a subsequent refill day with no operation reassigning efficiency, the routine can withdraw water and calculate zero applied depth. This is a suspected bug in 43ce5456. [time_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/time_control.f90#L235-L239) · [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L529-L535) · [wet_irrp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_irrp.f90#L107-L110)

On a wetland or paddy HRU, the land surface runoff branch clears irrigation runoff before the wetland calculation. Irrigation is added to storage and the wetland seepage depth supplies soil routing. [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L312-L321) · [wetland_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L79-L81) · [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L334-L351) · [swr_percmain.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmain.f90#L69-L75)

| Input | How SWAT+ uses it |
| --- | --- |
| [Decision table action](../../../../introduction-1/decision-tables/lum.dtl/act_typ.md), [constant](../../../../introduction-1/decision-tables/lum.dtl/const.md), [second constant](../../../../introduction-1/decision-tables/lum.dtl/const2.md), and [option](../../../../introduction-1/decision-tables/lum.dtl/option.md) | Specify the action, demand or target depth, action-count or ponding threshold where applicable, and named irrigation operation. |
| [Maximum place-of-use rate](../../../../introduction-1/water-allocation/place_of_use.wro/rate_max.md) | Converted from cubic metres per second to a daily volume with 86,400 seconds per day. |
| [Schedule operation data 2](../../../../introduction-1/landuse-and-management/management.sch/op_data2.md) and [operation data 3](../../../../introduction-1/landuse-and-management/management.sch/op_data3.md) | Specify the paddy source and ponding target control for `irrp`. The code also copies operation data 3 to the source index field. |
| [Irrigation depth](../../../../introduction-1/management-practices/irr.ops/irr_amt.md), [efficiency](../../../../introduction-1/management-practices/irr.ops/irr_eff.md), and [runoff fraction](../../../../introduction-1/management-practices/irr.ops/surq_rto.md) | Supply the application parameters for unlimited demand and scheduled paddy irrigation. |
| [Irrigation nitrate concentration](../../../../introduction-1/management-practices/irr.ops/irr_no3n.md) | Loaded by `irrp`. The wetland routine adds nitrate mass proportional to applied volume. See [Manual Application of Irrigation](manual-application-of-irrigation.md) for other constituents. |

| Equation or behavior | Status | SWAT+ implementation |
| --- | --- | --- |
| Requested volume from depth | Direct | [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L143-L145) applies the HRU depth-to-volume conversion. |
| Rain-adjusted paddy refill request | Direct | [wet_irrp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_irrp.f90#L24-L28) subtracts existing ponding and rainfall, floors the deficit at zero, and converts to volume. |
| Scheduled ponding trigger | Code-only safeguard | [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L537-L556) sets the 90% trigger or turns refill off when the target override is zero. |
| Refill storage cutoff and withdrawal cap | Code-only safeguard | [wet_irrp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_irrp.f90#L61-L83) checks the source volume and caps the withdrawal at 99% of storage in the channel and reservoir branches. |
| Decision-table application and source limit | Modified | [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L143-L151) and [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L242-L338) distinguish unlimited delivery, ordinary or ponding demand, and full-event storage tests. |
| Water-allocation delivery | Modified | [wallo_pou_deliv.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_pou_deliv.f90#L40-L64) and [wallo_pou_deliv.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_pou_deliv.f90#L88-L99) apply full-event checks. The daily limit branch can leave the applied depth set after rejection. |
| Continuous refill accounting | Modified | [wet_irrp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_irrp.f90#L88-L110) and [time_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/time_control.f90#L235-L239) expose the aquifer unit mismatch and daily efficiency reset described above. |
| Soil routing and ponded storage | Direct | [swr_percmain.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmain.f90#L69-L75) supplies the top soil layer, and [wetland_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L79-L81) and [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L344-L351) route wetland irrigation through ponding and seepage. |

### Changes from SWAT 2009

SWAT 2009 §6:2.1 described automatic irrigation using a water-stress or soil-storage threshold, with source identifiers and stream diversion controls in the management inputs. SWAT+ uses object references and decision-table conditions, with water allocation available for explicit withdrawals and deliveries. The historical statement that SWAT applies whatever water remains when the full request exceeds available supply does not describe the full-event tests above.

### Related literature

- **Tier A (primary report checked)** · Neitsch et al. (2011), SWAT 2009 theory, §6:2.1, documents the historical triggers and supply rules. Listed in [References](../../../references.md). [Technical Report 406, pp. 375–376](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=402)
- **Tier D (SWAT+ module paper)** · Sánchez-Gómez et al. (2025) documents rule-driven irrigation allocation in the Upper Tagus basin. [Water Resources Management](https://doi.org/10.1007/s11269-024-04071-9)
- **Tier E (code-only safeguards)** · The scheduled 90% trigger and the refill withdrawal cap and cutoff above are implementation constants.
