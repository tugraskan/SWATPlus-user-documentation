# Water Allocation Balance and Conveyance Losses

Water allocation connects points of diversion, places of use, and points of return. A diversion supplies water from a source such as a channel, reservoir, aquifer, or external supply. A place of use receives the water for irrigation, domestic or industrial use, treatment, storage, or transfer. A point of return routes the remaining water to another object or out of the basin.

For a daily diversion request, the maximum delivery rate limits the demand that can be assigned to sources. Each source is assigned a share of that demand.

$$
D_i = f_i \min(D_{\text{req}}, q_{\max}\Delta t)
$$

where:

- $D_i$ is the requested withdrawal from source $i$ (m³ for the day).
- $f_i$ is the dimensionless demand fraction assigned to source $i$.
- $D_{\text{req}}$ is the requested demand (m³ for the day).
- $q_{\max}$ is the maximum delivery rate (m³/s).
- $\Delta t$ is the daily time step (86,400 s).

Actual withdrawals depend on the source's availability and withdrawal rules. The daily water balance for a system containing the conveyance and place of use is:

$$
\sum_i W_i = \Delta S + U + L + \sum_j R_j
$$

where:

- $W_i$ is the volume withdrawn from source $i$ and entering the system (m³).
- $\Delta S$ is the end-of-day minus start-of-day storage in the system (m³).
- $U$ is water consumed or removed from the system during use or treatment (m³).
- $L$ is conveyance loss, including evaporation and seepage crossing the system boundary (m³).
- $R_j$ is the volume sent to return point $j$ (m³). A delivery that leaves the system is counted at its receiving point.

Seepage can be a loss from a canal and a gain to an aquifer. A return entering a modeled channel is an inflow there, and a return sent outside the basin is an export. After evaporation, seepage, and withdrawals, a simple canal drawdown rule releases a share of the remaining volume each day.

$$
V_{\text{out}} = V_{\text{rem}}\frac{1\,\mathrm{day}}{T_{\text{draw}}}
$$

where $V_{\text{out}}$ is the day's canal release (m³), $V_{\text{rem}}$ is the volume remaining before release (m³), and $T_{\text{draw}}$ is the drawdown time (days).

When use or treatment retains a prescribed fraction of the incoming water for return, the receiving points divide that effluent among them.

$$
R_j = f_j \alpha V
$$

where $R_j$ is the daily volume routed to return point $j$ (m³), $f_j$ is its dimensionless return fraction, $\alpha$ is the dimensionless fraction of water remaining after use or treatment, and $V$ is the volume entering the use or treatment step (m³). Treatment can also change the concentrations of individual constituents. The returned mass depends on both the effluent concentration and the returned volume.

### Source Code Implementation

#### Inputs used in allocation and return flow

| Input | How SWAT+ uses it |
| --- | --- |
| [Place of use](../../../introduction-1/water-allocation/place_of_use.wro/README.md) and [point of diversion](../../../introduction-1/water-allocation/point_of_diver.wro/README.md) | Define the demand, source fractions and limits, conveyance, and return fractions, and identify the places each diversion serves. [water_allocation_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/water_allocation_read.f90#L69-L107), [water_allocation_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/water_allocation_read.f90#L212-L225) |
| [Canal](../../../introduction-1/water-allocation/water_canal.wal/README.md) and [pipe](../../../introduction-1/water-allocation/water_pipe.wal/README.md) | Supply canal retention, seepage, and drawdown parameters, and a pipe loss fraction for the currently uncalled transfer routine. [wallo_canal.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_canal.f90#L30-L60), [wallo_transfer.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_transfer.f90#L21-L31), [wallo_return.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_return.f90#L20-L21) |
| [Treatment and water-use objects](../../../introduction-1/water-allocation/wtps_wuses.wal/README.md) | Provide names that the reader matches to treatment and water-use database entries. [wallo_wtps_wuses.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_wtps_wuses.f90#L53-L79) |
| [Water use](../../../introduction-1/water-allocation/water_use.wal/README.md) and [water-use effluent](../../../introduction-1/water-allocation/om_use.wal/README.md) | The use definition selects the effluent record. The constant record supplies the returned fraction and concentrations; the active use step reads this fraction from the effluent record and clears storage after use. [water_use_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/water_use_read.f90#L48-L66), [om_use_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/om_use_read.f90#L42-L45), [wallo_use.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_use.f90#L24-L27), [wallo_use.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_use.f90#L55-L71) |
| [Water treatment](../../../introduction-1/water-allocation/water_treat.wal/README.md) and [treated effluent](../../../introduction-1/water-allocation/om_treat.wal/README.md) | Define how treatment profiles are selected and supply the constant retained fraction and target concentrations. [water_treatment_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/water_treatment_read.f90#L50-L67), [om_treat_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/om_treat_read.f90#L40-L44), [wallo_treatment.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_treatment.f90#L26-L31) |

#### Withdrawal, delivery, and return

[wallo_start_day.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_start_day.f90#L150-L185) converts the maximum rate to a daily volume, limits demand, and assigns source duties from configured or decision-table fractions. [wallo_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_control.f90#L19-L39) visits the places served by a diversion and calls withdrawal while the cumulative counter is below its threshold. [wallo_withdraw.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_withdraw.f90#L131-L144) accumulates the diverted hydrograph in the delivery and return totals. Finished places of use are passed to delivery and then return, as shown in [wallo_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_control.f90#L59-L68).

```fortran
      !! deliver to POUs and PORs
      do ipou = 1, db_mx%wallo_pou
        if (pou(ipou)%fin == "y") then
          !! deliver water to POU
          call wallo_pou_deliv (ipou)
            
          !! return to receiving objects and update water and constituent mass
          call wallo_return (ipou)
        end if
      end do
```

Minimum flow or storage usually acts as an eligibility check. For example, the reservoir branch begins drawing when storage exceeds the threshold, but caps the draw by total storage, which can take storage below the threshold. The channel branch computes the withdrawn hydrograph proportionally but debits only water volume from the channel outflow. The aquifer branch calculates its delivered volume and masses from storage already reduced by withdrawal. That can deliver zero even when the source is fully debited. The compensation call can reuse the earlier loop's place-of-use position while traversing other finished places of use. These are suspected bugs in 43ce5456. [wallo_withdraw.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_withdraw.f90#L73-L84), [sd_channel_control3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L332-L338), [wallo_withdraw.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_withdraw.f90#L99-L124), [wallo_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_control.f90#L42-L57), [wallo_withdraw.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_withdraw.f90#L26-L37)

[wallo_pou_deliv.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_pou_deliv.f90#L103-L145) delivers to channels, reservoirs, aquifers, treatment plants, water-use objects, towers, canals, or external receivers. Irrigation instead tests each HRU's decision-table demand against the remaining volume and daily limit. [wallo_pou_deliv.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_pou_deliv.f90#L36-L64) [wallo_return.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_return.f90#L23-L66) multiplies the return pool by each return fraction for ordinary uses and routes the result to the specified receiver. For treatment plants it uses the hydrograph already calculated for that return point.

#### Treatment and conveyance losses

[wallo_use.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_use.f90#L55-L71) multiplies stored volume by the effluent fraction, converts concentrations to masses, splits the return among receivers, and clears storage. [wallo_treatment.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_treatment.f90#L60-L85) computes effluent for each return point. It caps each returned component at the allocated share of incoming water or mass, and records the difference as removal. For example, the concentration conversion for nutrients multiplies mg/L by m³ and divides by 1,000 to give kg. [hydrograph_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hydrograph_module.f90#L1240-L1251), [hydrograph_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hydrograph_module.f90#L1260-L1268)

[wallo_treatment.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_treatment.f90#L63-L79) shows the return calculation. The loop overwrites the hydrograph used as its treatment profile. With multiple return points, later iterations therefore reuse the previous return's volume and converted masses as a fraction and concentrations. This is a suspected bug in 43ce5456. [wallo_treatment.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_treatment.f90#L26-L61), [wallo_treatment.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_treatment.f90#L63-L85)

```fortran
        !! water in storage that will be treated - later check that treated mass less than stored mass
        wtp_om_out(iwtp) = pou(ipou)%por(ipor)%frac * wtp_om_stor(iwtp)
      
        !! treated outflow is currently set to storage - no lagging
        !! treated outflow = storage * treatment concentration (frac loss) * fraction to POR
        outflo_om%flo = wtp_om_stor(iwtp)%flo * outflo_om%flo * pou(ipou)%por(ipor)%frac
      
        !! convert concentration to mass
        call hyd_convert_conc_to_mass (outflo_om)
      
        !! treated mass can't be higher than stored mass
        call hyd_min (outflo_om, wtp_om_out(iwtp))
        
        poud_om(ipou)%por(ipor) = outflo_om
      
        !! amount that is removed
        wal_tr_omd(iwtp) = wal_tr_omd(iwtp) + wtp_om_out(iwtp) - poud_om(ipou)%por(ipor)
```

[wallo_canal.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_canal.f90#L22-L52) applies the evaporation coefficient as the fraction of volume remaining and calculates seepage from conductivity, depth, and length. The canal routine distributes seepage by the configured aquifer fractions, but adds volumes and masses directly to aquifer depth and areal nutrient stores. Its return assignment also uses a local place-of-use index that is never set. These are suspected bugs in 43ce5456. [wallo_canal.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_canal.f90#L14-L17), [wallo_canal.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_canal.f90#L35-L52), [wallo_canal.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_canal.f90#L62-L73), [wallo_pou_deliv.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_pou_deliv.f90#L137-L141)

#### Equation-to-code status

| Equation or behavior | Status | Implementation at 43ce5456 |
| --- | --- | --- |
| Source duty, $D_i$ | Direct | Caps daily demand and multiplies by a configured or decision-table source fraction. [wallo_start_day.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_start_day.f90#L150-L185) |
| Daily water balance | Modified | The controller posts withdrawals, deliveries, and returns in separate steps. Some active branches can leave the ledger unbalanced, including aquifer withdrawals and multi-return treatment. [wallo_withdraw.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_withdraw.f90#L112-L124), [wallo_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_control.f90#L59-L68), [wallo_treatment.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_treatment.f90#L60-L88) |
| Canal drawdown, $V_{\text{out}}$ | Direct | Divides remaining storage by drawdown days if no decision table is named. The decision-table branch is empty, and the downstream return index is unset. [wallo_canal.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_canal.f90#L54-L73) |
| Return volume, $R_j$ | Modified | The use path applies the effluent and return fractions. Treatment caps each return against its share of storage and can reuse the prior result in a multi-return loop. [wallo_use.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_use.f90#L55-L71), [wallo_return.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_return.f90#L23-L28), [wallo_treatment.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_treatment.f90#L60-L85) |
| Withdrawal and compensation | SWAT+ addition | The controller attempts to cover unmet duty with eligible sources. The compensation index and source debit issues described above affect the pinned implementation. [wallo_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_control.f90#L19-L57), [wallo_withdraw.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_withdraw.f90#L73-L124) |
| Pipe conveyance loss | Not implemented | A loss calculation exists in the transfer routine, but the call in the return path is commented out. [wallo_transfer.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_transfer.f90#L21-L31), [wallo_return.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_return.f90#L20-L21) |
| Treatment availability cap | Code-only safeguard | Caps treated volume and organic-mineral masses component by component against the allocated share. [wallo_treatment.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_treatment.f90#L63-L79), [hydrograph_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hydrograph_module.f90#L1260-L1278) |

### Changes from SWAT 2009

SWAT 2009 specified monthly average daily consumptive withdrawals for pond, reach, and aquifer sources in subbasin .wus records, and for reservoirs in .res records. A reservoir could return a specified fraction as outflow. SWAT+ retired those consumptive-use controls and represents demand, source, treatment, and return through connected [water allocation objects](../../../introduction-1/water-allocation/README.md).

### Related literature

- **Tier A (Primary checked).** Neitsch et al. (2011), §6:2.5, describes the historical consumptive-use options in prose. [SWAT 2009 Theoretical Documentation, pp. 378–379](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=405), [theory references](../../references.md).
- **Tier D (SWAT+ module paper).** Sánchez-Gómez et al. (2025), Appendix B, describes an earlier allocation interface and its application to irrigation and transfers in the Tagus basin. The paper describes wastewater treatment as future development for that version. [Modelling Water Management using SWAT+](https://doi.org/10.1007/s11269-024-04071-9).
- **Tier E (Code-only safeguard).** The component-wise treatment cap follows the pinned code. [hydrograph_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hydrograph_module.f90#L1260-L1278)
