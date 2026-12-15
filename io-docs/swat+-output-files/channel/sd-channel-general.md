# SD Channel General Output

The individual `channel_sd_{day,mon,yr,aa}.{txt,csv}` files use this 66-column schema. In [print.prt](../../introduction-1/simulation-settings/print.prt/README.md), select daily, monthly, yearly, or average-annual periods (`d`, `m`, `y`, `a`) on `channel_sd` and set `csvout = y` for CSV copies. Files open only when `sp_ob%chandeg > 0` ([opener](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/header_sd_channel.f90#L29-L145)). For the 65-column basin reports, see [Basin SD Channel General Output](basin-sd-channel-general.md).

## `print.prt` timing, TXT vs CSV layout, and period aggregation

The writer [`sd_channel_output`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/sd_channel_output.f90#L1-L124) runs inside `if (time%yrs > pco%nyskip)` ([gate](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/command.f90#L443), [loop](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/command.f90#L581-L584)). Daily rows print when `pco%day_print == "y"` and `pco%int_day_cur == pco%int_day`; monthly rows print when `time%end_mo == 1`; yearly rows print when `time%end_yr == 1`; and average-annual rows print when `time%end_sim == 1`. Because monthly accumulators transfer to yearly accumulators only when `time%end_mo == 1`, a final partial month is omitted from `_mon`, `_yr`, and `_aa` fluxes and `area`, while `_yr` still divides by `time%day_end_yr` (the final day of the year) and `_aa` divides by `time%yrs_prt` ([month transfer and year division](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/sd_channel_output.f90#L45-L97); [average-annual writes](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/sd_channel_output.f90#L100-L117); [yearly reset](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/time_control.f90#L313-L320)).

Both `.txt` and `.csv` write 66 header columns and 66 data columns. In `.csv`, the units row preserves all 66 comma-separated slots (with 10 empty entries for the 7 leading identifiers and 3 temperature slots). In `.txt`, list-directed `write (unit,*)` collapses those 10 blank unit strings into **56** whitespace-delimited unit tokens under 66 headers ([header/units write](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/header_sd_channel.f90#L31-L32); [empty `temp` units](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L841); [empty `temp` units3](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L866)).

- **Discharge (`flo_in`, `flo_out`):** Daily values are mean discharge rates in `m^3/s` (`m^3 / 86400`). Monthly and yearly values divide the sum of daily rates by the calendar month length or `time%day_end_yr`. Average annual divides the sum of yearly mean rates by `time%yrs_prt` ([division lines](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/sd_channel_output.f90#L51-L52), [year lines](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/sd_channel_output.f90#L78-L79), [`_aa` division](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/sd_channel_output.f90#L102-L103)).
- **Channel area (`area`):** Monthly and yearly values divide the sum of daily areas by the same day counts (`watbod_ave`, `//`). Because `sd_channel_output` calls both `/` (`watbod_div`) and `//` (`watbod_ave`) with `time%yrs_prt` at simulation end, `channel_sd_aa` divides `area` by `time%yrs_prt` squared ([`_aa` water balance](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/sd_channel_output.f90#L104-L105); [`watbod_div`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/water_body_module.f90#L73-L86); [`watbod_ave`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/water_body_module.f90#L88-L101)).
- **Water-budget volumes (`precip`, `evap`, `seep`) and sediment/nutrient masses:** Volumes in `m^3`, bulk/size-class sediment in `tons`, and nutrients/water quality in `kg` are summed in `_mon` and `_yr` and divided once by `time%yrs_prt` in `_aa`.
- **Storage block (`flo_stor`..`grv_stor` and `temp_stor`):** Accumulation into `ch_stor_m`, `ch_stor_y`, and `ch_stor_a` is commented out, so **all four intervals (`_day`, `_mon`, `_yr`, `_aa`) print the instantaneous `ch_stor(ichan)` state on the reporting date** ([commented accumulators](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/sd_channel_output.f90#L18); [`ch_stor` writes](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/sd_channel_output.f90#L35-L114)).
- **Temperature (`temp_stor`, `temp_in`, `temp_out` and `water_temp`):** The three temperature columns emit numeric `ch_stor%temp`, `ch_in%temp`, and `ch_out%temp` (`hydout_add` flow-weights temperature; `hydout_div_const` preserves it). Column 66 (`water_temp`) prints the shared module scalar `wtemp`, which is overwritten by `5.0 + 0.75 * tave` for each non-bypassed channel, so all rows on a reporting date show the last channel's value ([`hydout_add`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L1360-L1364); [`hydout_div_const`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L1490); [`wtemp` assignment](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/ch_temp.f90#L467)).

## Where the daily water values come from

- **Inflow:** [`sd_channel_control3`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/sd_channel_control3.f90#L62-L166) records `ch_in_d(ich)` from routed inflows (`ob(icmd)%hin`), qualifying water transfers (`ob(icmd)%trans`), and linked 1-D aquifer inflow (`aq_ch`) before adding channel precipitation or handling overbank flow. When GWFlow is active (`bsn_cc%gwflow == 1`), channel exchange, canal seepage, tile drainage, and saturation excess change the inflow hydrograph `ht1` before `flo_in` and `ch_in_d` are recorded, so in SWAT+ dev (`5d5a7a53`) those GWFlow fluxes are part of `flo_in`. Floodplain exchange runs later, inside the sediment routine, so it is not ([GWFlow calls and inflow record](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/sd_channel_control3.f90#L154-L165); [channel exchange](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_channel_exch.f90#L96-L109); [canal seepage](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_canal.f90#L139-L146); [tile drainage](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_tile.f90#L58-L64); [saturation excess](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_satexcess.f90#L52-L57)). Before dev commit 14bb35b (including `aa4179fe`), these routines changed `ch_stor` instead and did not enter `flo_in`.
- **Area and precipitation:** [`sd_channel_sediment3`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/sd_channel_sediment3.f90#L73-L106) zeroes daily `precip` first; when inlet volume exceeds `1.e-6` m3, it updates `area` and adds direct rainfall to `ht1%flo` (otherwise `precip = 0` and `area` retains its prior value):

$$A = \frac{L_{\text{ch}} \times W_{\text{ch}}}{10}, \qquad V_{\text{precip}} = 10 \times P \times A$$

where $A$ is channel surface area (`area`, ha), $L_{\text{ch}}$ is channel length (`sd_ch%chl`, km), $W_{\text{ch}}$ is channel width (`sd_ch%chw`, m), $V_{\text{precip}}$ is precipitation volume (`precip`, m3), and $P$ is daily station precipitation (`wst(iwst)%weat%precip`, mm).

- **Evaporation and seepage:** [`ch_rtmusk`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/ch_rtmusk.f90#L194-L225) computes transmission loss from `chk * chl * chw * 24` (capped at `ch_stor%flo` and subtracted from `ch_stor`) and evaporation from `evrch * pet * (1000 * chl * chw) / 1000` (capped at `ch_stor%flo` and subtracted from `ch_stor%flo` only). When `bsn_cc%gwflow /= 0`, `seep` is forced to `0.` after that subtraction.
- **Storage and outflow:** `flo_stor` is the in-channel portion of `tot_stor` after [`ch_rtmusk`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/ch_rtmusk.f90#L176-L186) separates overbank floodplain storage (`fp_stor`) and applies seepage and evaporation. Note that `ch_rtmusk` routes from `tot_stor`, so partitioning can overwrite pre-routing GWFlow updates to `ch_stor`. `flo_out` records `ob(icmd)%hd(1)%flo / 86400` after `wallo_control` withdrawals ([outflow assignment](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/sd_channel_control3.f90#L341-L381)).
- **Near-zero-length bypass:** When `sd_ch(isdch)%chl <= 1.e-3` km, [`command`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/command.f90#L379-L391) bypasses `sd_channel_control3`, routes the full `ob(icmd)%hin` downstream (`ob(icmd)%hd(1)`), leaves `ch_wat_d` and `wtemp` untouched, and copies loop temporary `ht1` (only the last incoming object's scaled hydrograph from [inlet summation](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/command.f90#L189-L190)) into `ch_in_d` and `ch_out_d`.

## Where the sediment and nutrient values come from

- **Inlet and storage:** Incoming masses come from the pre-routing `ht1` snapshot ([inlet snapshot](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/sd_channel_control3.f90#L62-L166); [concentration-to-mass conversion](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L1238-L1260)). Storage masses reflect the in-channel portion partitioned from `tot_stor` by [`ch_rtmusk`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/ch_rtmusk.f90#L176-L202).
- **GWFlow nutrients:** With solute transport active (`gw_solute_flag == 1`), channel exchange, tile drainage, and canal seepage add or remove `no3` and `solp` in the inflow hydrograph `ht1`, before routing ([channel exchange](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_channel_exch.f90#L155-L215); [tile drainage](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_tile.f90#L95-L98); [canal withdrawals](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_canal.f90#L202-L210)). Salt and constituent masses are still added to or removed from the channel's stored water (`ch_water`).
- **Bulk sediment and size classes:** [`sd_channel_sediment3`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/sd_channel_sediment3.f90#L153-L298) adjusts bulk `sed` for floodplain deposition, bank erosion, and in-channel deposition (the bed-erosion addition `!ht1 = ht1 + bed_ero` is commented out) without distributing changes into `san`, `sil`, `cla`, `sag`, `lag`, or `grv`, so particle-class totals can differ from `sed`.
- **Outlet quality and `qual2e` override:** When `ht1%flo > 1.e-6` m3, [`ch_watqual4`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/ch_watqual4.f90#L139-L355) recalculates outlet `orgn`–`dox` using `ht1%flo` to convert concentration back to mass, or clears `ht2` and `ch_stor` to zero if `rchdep <= 0.`. If `bsn_cc%qual2e == 1`, [`sd_channel_control3`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/sd_channel_control3.f90#L214-L229) overwrites `ht2%orgn`, `ht2%no3`, `ht2%sedp`, and `ht2%solp` from `ht1` plus/minus `ch_trans`.
- **Allocation withdrawals:** In [`wallo_withdraw`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/wallo_withdraw.f90#L73-L85), `case ("cha")` reduces `ht2%flo` by `(1 - rto)` without scaling downstream sediment or nutrient masses.

## Column schema

| Field | Description | Unit |
| --- | --- | --- |
| [jday](jday-general.md) | Julian day | n/a |
| [mon](mon-general.md) | Month | n/a |
| [day](day-general.md) | Day of the month | n/a |
| [yr](yr-general.md) | Year | n/a |
| [unit](unit-general.md) | Channel object ID (`ichan`) | n/a |
| [gis_id](gis_id-general.md) | Object ID in GIS | n/a |
| [name](name-general.md) | Channel object name | n/a |
| [area](area.md) | Area of the channel surface | ha |
| [precip](precip.md) | Precipitation on the channel surface | m3 |
| [evap](evap-general.md) | Evaporation from the channel surface | m3 |
| [seep](seep.md) | Seepage out of the channel bottom | m3 |
| [flo_stor](flo_stor.md) | Flow storage in the channel (instantaneous end-of-period) | m3 |
| [sed_stor](sed_stor-general.md) | Sediment storage in the channel (instantaneous end-of-period) | tons |
| [orgn_stor](orgn_stor.md) | Organic nitrogen storage in the channel | kg |
| [sedp_stor](sedp_stor.md) | Sediment phosphorus storage in the channel | kg |
| [no3_stor](no3_stor.md) | Nitrate nitrogen storage in the channel | kg |
| [solp_stor](solp_stor.md) | Soluble phosphorus storage in the channel | kg |
| [chla_stor](chla_stor.md) | Chlorophyll-a storage in the channel | kg |
| [nh3_stor](nh3_stor.md) | Ammonia nitrogen storage in the channel | kg |
| [no2_stor](no2_stor.md) | Nitrite nitrogen storage in the channel | kg |
| [cbod_stor](cbod_stor.md) | Carbonaceous biochemical oxygen demand storage in the channel | kg |
| [dox_stor](dox_stor.md) | Dissolved oxygen storage in the channel | kg |
| [san_stor](san_stor.md) | Sand storage in the channel | tons |
| [sil_stor](sil_stor.md) | Silt storage in the channel | tons |
| [cla_stor](cla_stor.md) | Clay storage in the channel | tons |
| [sag_stor](sag_stor.md) | Small aggregate storage in the channel | tons |
| [lag_stor](lag_stor.md) | Large aggregate storage in the channel | tons |
| [grv_stor](grv_stor.md) | Gravel storage in the channel | tons |
| [temp_stor](temp.md) | Storage hydrograph temperature slot (`ch_stor%temp`) | not printed |
| [flo_in](flo_in-general.md) | Flow into the channel | m3/s |
| [sed_in](sed_in-general.md) | Sediment entering the channel | tons |
| [orgn_in](orgn_in-general.md) | Organic nitrogen entering the channel | kg |
| [sedp_in](sedp_in.md) | Sediment phosphorus entering the channel | kg |
| [no3_in](no3_in-general.md) | Nitrate nitrogen entering the channel | kg |
| [solp_in](solp_in-general.md) | Soluble phosphorus entering the channel | kg |
| [chla_in](chla_in-general.md) | Chlorophyll-a entering the channel | kg |
| [nh3_in](nh3_in.md) | Ammonia nitrogen entering the channel | kg |
| [no2_in](no2_in-general.md) | Nitrite nitrogen entering the channel | kg |
| [cbod_in](cbod_in-general.md) | Carbonaceous biochemical oxygen demand entering the channel | kg |
| [dox_in](dox_in.md) | Dissolved oxygen entering the channel | kg |
| [san_in](san_in.md) | Sand entering the channel | tons |
| [sil_in](sil_in.md) | Silt entering the channel | tons |
| [cla_in](cla_in.md) | Clay entering the channel | tons |
| [sag_in](sag_in.md) | Small aggregates entering the channel | tons |
| [lag_in](lag_in-general.md) | Large aggregates entering the channel | tons |
| [grv_in](grv_in.md) | Gravel entering the channel | tons |
| [temp_in](temp.md) | Incoming hydrograph temperature slot (`ch_in%temp`) | not printed |
| [flo_out](flo_out-general.md) | Flow out of the channel | m3/s |
| [sed_out](sed_out-general.md) | Sediment leaving the channel | tons |
| [orgn_out](orgn_out-general.md) | Organic nitrogen leaving the channel | kg |
| [sedp_out](sedp_out.md) | Sediment phosphorus leaving the channel | kg |
| [no3_out](no3_out-general.md) | Nitrate nitrogen leaving the channel | kg |
| [solp_out](solp_out-general.md) | Soluble phosphorus leaving the channel | kg |
| [chla_out](chla_out-general.md) | Chlorophyll-a leaving the channel | kg |
| [nh3_out](nh3_out.md) | Ammonia nitrogen leaving the channel | kg |
| [no2_out](no2_out-general.md) | Nitrite nitrogen leaving the channel | kg |
| [cbod_out](cbod_out-general.md) | Carbonaceous biochemical oxygen demand leaving the channel | kg |
| [dox_out](dox_out.md) | Dissolved oxygen leaving the channel | kg |
| [san_out](san_out.md) | Sand leaving the channel | tons |
| [sil_out](sil_out.md) | Silt leaving the channel | tons |
| [cla_out](cla_out.md) | Clay leaving the channel | tons |
| [sag_out](sag_out.md) | Small aggregates leaving the channel | tons |
| [lag_out](lag_out-general.md) | Large aggregates leaving the channel | tons |
| [grv_out](grv_out.md) | Gravel leaving the channel | tons |
| [temp_out](temp.md) | Outgoing hydrograph temperature slot (`ch_out%temp`) | not printed |
| [water_temp](water_temp.md) | Shared air-temperature-based estimate at write time (`wtemp`, col 66) | deg C |

[Back to the Channel index](README.md).
