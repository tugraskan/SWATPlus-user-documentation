# Basin SD Channel General Output

Use the `basin_sd_cha` row in [print.prt](../../introduction-1/simulation-settings/print.prt/README.md) to select daily, monthly, yearly, or average-annual output (`d`, `m`, `y`, `a`), and set `csvout = y` for CSV copies. The files are `basin_sd_cha_day.{txt,csv}`, `basin_sd_cha_mon.{txt,csv}`, `basin_sd_cha_yr.{txt,csv}`, and `basin_sd_cha_aa.{txt,csv}`. [`header_write`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_write.f90#L308-L366) opens headers unconditionally from `print.prt` flags even when `sp_ob%chandeg == 0`, while [`command`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L641) calls [`basin_sdchannel_output`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_sdchannel_output.f90#L1-L103) only when `sp_ob%chandeg > 0` and `time%yrs > pco%nyskip` ([skipped-year gate](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L441)). Daily rows follow `pco%day_print` and `pco%int_day`; monthly rows print at `time%end_mo == 1`; yearly rows print at `time%end_yr == 1`; and average-annual rows print at `time%end_sim == 1`.

All eight variants have 65 columns and end at the outflow block's numeric `null` temperature field (`bch_out_*%temp`); the [individual report](sd-channel-general.md) adds a 66th column `water_temp`. In `.csv`, the units row contains 65 comma-separated entries (9 empty slots for the 7 leading identifiers and 3 `null` temperature slots). In `.txt`, list-directed `write (unit,*)` collapses those 10 blank unit strings into **55** whitespace-delimited unit tokens under 65 headers ([headers and units](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_write.f90#L311-L318)).

[`basin_sdchannel_output`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_sdchannel_output.f90#L14-L25) sums the daily records across all SWAT-DEG channels (`1..sp_ob%chandeg`), so water routed through successive reaches contributes multiple times. Storage (`bch_stor_d`) is the combined instantaneous state on the reporting date across all four intervals (`_day`, `_mon`, `_yr`, `_aa`). The three `null` fields carry numeric flow-weighted temperatures via [`hydout_add`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L1337-L1363) and preserve temperature on [`hydout_div_const`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L1478-L1500).

Because monthly accumulators transfer to yearly accumulators only when `time%end_mo == 1`, a final partial month is omitted from `_mon`, `_yr`, and `_aa` area and flux totals, while `bch_stor_d` still reflects the final simulation day ([month transfer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_sdchannel_output.f90#L44-L62); [yearly and average-annual writes](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_sdchannel_output.f90#L65-L97)). The basin totals inherit all [daily channel reporting limits](sd-channel-general.md#where-the-daily-water-values-come-from), including the `chl <= 1.e-3` bypass and zeroed `seep` under GWFlow.

| Fields | Monthly and yearly | Average annual |
| --- | --- | --- |
| `flo_in`, `flo_out` | Sums of daily `m^3/s` rates across days and channels (no day-count division; printed label remains `m^3/s`) | Sum of yearly sums divided by `time%yrs_prt` |
| `area` | Sum of daily channel areas divided by calendar month length or `time%day_end_yr` | Sum of un-divided yearly daily-area sums divided once by `time%yrs_prt` (`ha*days/yr`, no second `//` division) |
| `precip`, `evap`, `seep`, incoming and outgoing masses | Period totals across complete months | Sum of yearly totals divided by `time%yrs_prt` |
| `flo_stor`..`grv_stor`, `null` (storage) | Instantaneous summed `bch_stor_d` on the reporting date | Instantaneous summed `bch_stor_d` on the final simulation day |

Unlike the [individual report](sd-channel-general.md), monthly and yearly basin `flo_in` and `flo_out` are **not** divided by day count, and `basin_sd_cha_aa` divides `bch_wat_a` only once by `time%yrs_prt` rather than twice ([monthly block](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_sdchannel_output.f90#L44-L62); [yearly and `_aa` blocks](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_sdchannel_output.f90#L65-L97)).

| Field | Description | Unit |
| --- | --- | --- |
| [jday](jday-general.md) | Julian day | n/a |
| [mon](mon-general.md) | Month | n/a |
| [day](day-general.md) | Day of the month | n/a |
| [yr](yr-general.md) | Year | n/a |
| [unit](unit-general.md) | Basin placeholder `1` | n/a |
| [gis_id](gis_id-general.md) | Basin placeholder `1` | n/a |
| [name](name-general.md) | Basin name (`bsn%name`) | n/a |
| [area](area.md) | Combined channel area (`ha*days/yr` in `_aa`) | ha |
| [precip](precip.md) | Precipitation on the channel surface | m3 |
| [evap](evap-general.md) | Evaporation from the channel surface | m3 |
| [seep](seep.md) | Seepage out of the channel bottom | m3 |
| [flo_stor](flo_stor.md) | Combined water storage on the reporting date | m3 |
| [sed_stor](sed_stor-general.md) | Sediment storage in the channel | tons |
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
| [null](null.md) | Numeric storage hydrograph temperature slot (`bch_stor_d%temp`) | not printed |
| [flo_in](flo_in-general.md) | Sum of channel inflow rates (see period rules above) | m3/s |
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
| [null](null.md) | Numeric incoming hydrograph temperature slot (`bch_in_*%temp`) | not printed |
| [flo_out](flo_out-general.md) | Sum of channel outflow rates (see period rules above) | m3/s |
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
| [null](null.md) | Numeric outgoing hydrograph temperature slot (`bch_out_*%temp`) | not printed |

[Back to the Channel index](README.md).
