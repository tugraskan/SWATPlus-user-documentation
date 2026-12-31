# Water Allocation Balance and Conveyance Losses

Water allocation connects points of diversion, places of use, and points of return. A diversion withdraws water from a source such as a channel, reservoir, aquifer, or external supply. A place of use receives water for irrigation, domestic or industrial use, treatment, storage, or transfer, and a point of return routes the remaining water to another object or outside the watershed.

Rate-limited daily demand and source withdrawal shares follow [Water Transfer](water-transfer.md). Actual withdrawals depend on source availability and withdrawal rules. Across a system encompassing conveyance and a place of use, the daily water balance is:

$$
\sum_i W_i = \Delta S + U + L + \sum_j R_j
$$

where:

* $W_i$ is the volume withdrawn from source $i$ entering the system ($\text{m}^3$),
* $\Delta S$ is the end-of-day minus start-of-day storage change within the system ($\text{m}^3$),
* $U$ is water consumed or removed during use or treatment ($\text{m}^3$),
* $L$ is conveyance loss, including evaporation and seepage crossing the system boundary ($\text{m}^3$), and
* $R_j$ is the volume delivered to return point $j$ ($\text{m}^3$).

Seepage can simultaneously leave a canal and recharge an underlying aquifer. A return sent to a modeled channel becomes an inflow there, whereas a return routed outside the basin is an export. After evaporation, seepage, and withdrawals, a simple canal drawdown rule releases a fraction of the remaining volume each day:

$$
V_{\text{out}} = V_{\text{rem}}\,\frac{1\,\text{day}}{T_{\text{draw}}}
$$

where:

* $V_{\text{out}}$ is the daily canal release volume ($\text{m}^3$),
* $V_{\text{rem}}$ is the volume remaining in the canal before release ($\text{m}^3$), and
* $T_{\text{draw}}$ is the canal drawdown time (days).

When use or treatment retains a prescribed fraction of incoming water for return, the receiving points divide that effluent according to their return fractions:

$$
R_j = f_j \alpha V
$$

where:

* $R_j$ is the daily volume routed to return point $j$ ($\text{m}^3$),
* $f_j$ is the return fraction for receiving point $j$ (dimensionless),
* $\alpha$ is the fraction of water remaining after use or treatment (dimensionless), and
* $V$ is the volume entering the use or treatment step ($\text{m}^3$).

Treatment can also modify constituent concentrations, so returned constituent mass depends on both effluent concentration and returned volume.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Daily allocation balance $\sum_i W_i$ | Unnumbered | Modified across [`wallo_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_control.f90#L59-L68), [`wallo_withdraw.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_withdraw.f90#L131-L144), and [`wallo_return.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_return.f90#L23-L48); active branch defects can leave the balance unclosed. |
| Canal drawdown $V_{\text{out}}$ | Unnumbered | Direct when `dtbl == "null"` in [`wallo_canal.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_canal.f90#L54-L60); decision-table branch is empty. |
| Return volume $R_j$ | Unnumbered | Modified in [`wallo_use.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_use.f90#L55-L65) (applies effluent and return fractions) and [`wallo_treatment.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_treatment.f90#L61-L85) (caps per-POR output against allocated storage share). |
| Pipe conveyance loss | Not implemented | Loss scaling exists in [`wallo_transfer.f90#L21-L34`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_transfer.f90#L21-L34), but its call at [`wallo_return.f90#L21`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_return.f90#L21) is commented out. |
| Treatment availability cap | Code-only safeguard | [`hyd_min`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hydrograph_module.f90#L1261-L1282) caps treated volume and organic-mineral masses component-wise against the POR's share of storage. |

#### Withdrawal, delivery, treatment, and conveyance

Daily demand and source targets are initialized in [`wallo_start_day.f90#L150-L185`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_start_day.f90#L150-L185). [`wallo_control.f90#L25-L68`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_control.f90#L25-L68) runs withdrawals via [`wallo_withdraw.f90#L131-L144`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_withdraw.f90#L131-L144), checks compensation, and invokes delivery ([`wallo_pou_deliv.f90#L36-L64`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_pou_deliv.f90#L36-L64), [`#L103-L145`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_pou_deliv.f90#L103-L145)) and return ([`wallo_return.f90#L23-L48`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_return.f90#L23-L48)):

[`wallo_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_control.f90#L59-L68)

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

[`wallo_use.f90#L55-L76`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_use.f90#L55-L76) scales stored volume by the effluent fraction, converts concentrations to masses via [`hyd_convert_conc_to_mass`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hydrograph_module.f90#L1238-L1258) (`mg/L * m3 / 1000` for nutrient kg; `/ 1000000` for sediment tons), splits effluent among receivers, and clears storage. [`wallo_treatment.f90#L61-L88`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_treatment.f90#L61-L88) loops over each receiving point, capping treated outputs with `hyd_min`:

[`wallo_treatment.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_treatment.f90#L63-L79)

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

[`wallo_canal.f90#L23-L73`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_canal.f90#L23-L73) scales canal volume by `evap_co` (retained fraction), computes seepage as `sat_con * d * l` (`mm/d * m * km` = m³/d), distributes seepage across underlying aquifers, and releases `canal_om_stor(ican)%flo / ddown_days` when `dtbl == "null"`.

Several suspected defects in these routines are recorded in [MODEL_ISSUES.md](../../../../MODEL_ISSUES.md): channel withdrawal scales `ht2%flo` without scaling sediment or nutrient masses ([`wallo_withdraw.f90#L73-L84`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_withdraw.f90#L73-L84)); aquifer withdrawal reduces `aqu_d` before computing `outflo_om` ([`wallo_withdraw.f90#L112-L124`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_withdraw.f90#L112-L124)); reservoir `const_min` acts only as an eligibility check ([`wallo_withdraw.f90#L100-L109`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_withdraw.f90#L100-L109)); compensation passes the stale `ipou_seq` index ([`wallo_control.f90#L42-L57`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_control.f90#L42-L57)); `wallo_treatment` overwrites `outflo_om` across multiple POR iterations ([`wallo_treatment.f90#L61-L85`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_treatment.f90#L61-L85)) and both `wallo_use` and `wallo_treatment` leave `j`, `iob`, `iom` unset in `dtbl` branches; and `wallo_canal` adds `m3`/`kg` directly into `mm`/`kg/ha` aquifer pools and assigns returns to uninitialized `ipou` ([`wallo_canal.f90#L15`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_canal.f90#L15), [`#L42-L45`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_canal.f90#L42-L45), [`#L66-L70`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_canal.f90#L66-L70)).

#### Input parameter mapping

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Place-of-use and point-of-diversion links | `pou`, `pod`, source duties, return fractions | Input ([place_of_use.wro](../../../introduction-1/water-allocation/place_of_use.wro/README.md), [point_of_diver.wro](../../../introduction-1/water-allocation/point_of_diver.wro/README.md)) via [`water_allocation_read.f90#L93-L108`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/water_allocation_read.f90#L93-L108), [`#L211-L225`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/water_allocation_read.f90#L211-L225) |
| Canal conveyance and pipe loss fraction | Canal seepage/drawdown parameters; `loss_fr` (pipe routine uncalled) | Input ([water_canal.wal](../../../introduction-1/water-allocation/water_canal.wal/README.md), [water_pipe.wal](../../../introduction-1/water-allocation/water_pipe.wal/README.md)) |
| Treatment and water-use object links | Database links for treatment and water-use entries | Input ([wtps_wuses.wal](../../../introduction-1/water-allocation/wtps_wuses.wal/README.md)) via [`wallo_wtps_wuses.f90#L53-L81`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_wtps_wuses.f90#L53-L81) |
| Water-use effluent fraction and quality | `wuse` selection and constant effluent hydrograph | Input ([water_use.wal](../../../introduction-1/water-allocation/water_use.wal/README.md), [om_use.wal](../../../introduction-1/water-allocation/om_use.wal/README.md)) via [`water_use_read.f90#L48-L66`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/water_use_read.f90#L48-L66), [`om_use_read.f90#L40-L45`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/om_use_read.f90#L40-L45) |
| Water-treatment retained fraction and quality | `wtp` selection and treated effluent profile | Input ([water_treat.wal](../../../introduction-1/water-allocation/water_treat.wal/README.md), [om_treat.wal](../../../introduction-1/water-allocation/om_treat.wal/README.md)) via [`water_treatment_read.f90#L50-L69`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/water_treatment_read.f90#L50-L69), [`om_treat_read.f90#L38-L44`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/om_treat_read.f90#L38-L44) |

### Changes from SWAT 2009

* SWAT 2009 specified monthly average daily consumptive withdrawals from ponds, reaches, and aquifers in subbasin .wus records and from reservoirs in .res records, with an optional fraction returned as reservoir outflow.
* SWAT+ replaces those consumptive-use records with connected water allocation objects covering diversion sources, conveyance canals, uses, treatment plants, and receiving points.

### Related literature

* Neitsch et al. (2011), Section 6:2.5, pp. 378–379, describes historical consumptive-use options in prose (no numbered equations). Included in the [theory references](../../references.md). [SWAT 2009 Theoretical Documentation, pp. 378–379](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=405).
* Sánchez-Gómez et al. (2025), *Water Resour. Manag.* 39:2357–2399, describes an earlier allocation interface applied to irrigation and transfers in the Tagus basin (included in the [theory references](../../references.md)). [Modelling Water Management using SWAT+](https://doi.org/10.1007/s11269-024-04071-9).
