# Channel Nutrient and Sediment Budget

The `sd_chanbud_*` and `basin_sd_chanbud_*` files share the 37-column table below. Individual rows carry the channel index, GIS ID, and object name. The basin writer sums every SWAT-DEG channel record (including transfers that can be counted at successive channels), zeroes `ch_sed_bud(ich)` after summing, and writes `1` for both identifier columns and the basin name. Monthly and yearly records are totals; however, `ch_sed_bud_y` and `bch_sed_bud_y` accumulate only at month end (`time%end_mo == 1`), so a final partial month is omitted from yearly and average-annual totals even though `time%yrs_prt` includes those days. Average annual divides the accumulated yearly record by `time%yrs_prt`. [Individual writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_chanbud_output.f90#L14-L71), [Basin writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_chanbud_output.f90#L10-L69), [Simulation calendar and divisor](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/time_control.f90#L145-L189).

| Field | Description | Unit |
| --- | --- | --- |
| [jday](jday.md) | Day of year | n/a |
| [mon](mon.md) | Month | n/a |
| [day](day.md) | Day of month | n/a |
| [yr](yr.md) | Calendar year | n/a |
| [unit](unit.md) | Object identifier | n/a |
| [gis_id](gis_id.md) | GIS identifier | n/a |
| [name](name.md) | Object name | n/a |
| [in_sed](in_sed.md) | Incoming sediment | tons |
| [out_sed](out_sed.md) | Outgoing sediment | tons |
| [fp_dep](fp_dep.md) | Floodplain sediment deposition | tons |
| [ch_dep](ch_dep.md) | Channel sediment deposition | tons |
| [bank_ero](bank_ero.md) | Bank erosion | tons |
| [bed_ero](bed_ero.md) | Bed erosion | tons |
| [in_no3](in_no3.md) | Incoming nitrate nitrogen | kg |
| [in_orgn](in_orgn.md) | Incoming organic nitrogen | kg |
| [out_no3](out_no3.md) | Outgoing nitrate nitrogen | kg |
| [out_orgn](out_orgn.md) | Outgoing organic nitrogen | kg |
| [fp_no3](fp_no3.md) | Floodplain deposition of nitrate nitrogen | kg |
| [bank_no3](bank_no3.md) | Bank erosion of nitrate nitrogen | kg |
| [bed_no3](bed_no3.md) | Bed erosion of nitrate nitrogen | kg |
| [fp_orgn](fp_orgn.md) | Floodplain deposition of organic nitrogen | kg |
| [ch_orgn](ch_orgn.md) | Channel deposition of organic nitrogen | kg |
| [bank_orgn](bank_orgn.md) | Bank erosion of organic nitrogen | kg |
| [bed_orgn](bed_orgn.md) | Calculated bed organic nitrogen before unit conversion | t × mg/kg |
| [in_solp](in_solp.md) | Incoming soluble phosphorus | kg |
| [in_orgp](in_orgp.md) | Incoming organic phosphorus | kg |
| [out_solp](out_solp.md) | Outgoing soluble phosphorus | kg |
| [out_orgp](out_orgp.md) | Outgoing organic phosphorus | kg |
| [fp_solp](fp_solp.md) | Floodplain deposition of soluble phosphorus | kg |
| [bank_solp](bank_solp.md) | Bank erosion of soluble phosphorus | kg |
| [bed_solp](bed_solp.md) | Calculated bed soluble phosphorus before unit conversion | t × mg/kg |
| [fp_orgp](fp_orgp.md) | Floodplain deposition of organic phosphorus | kg |
| [ch_orgp](ch_orgp.md) | Channel deposition of organic phosphorus | kg |
| [bank_orgp](bank_orgp.md) | Bank erosion of organic phosphorus | kg |
| [bed_orgp](bed_orgp.md) | Calculated bed sediment-associated phosphorus before unit conversion | t × mg/kg |
| [no3_orgn](no3_orgn.md) | Nitrogen transferred from nitrate to organic nitrogen | kg |
| [solp_orgp](solp_orgp.md) | Phosphorus transferred from soluble to organic phosphorus | kg |

{% hint style="warning" %}
At source revisions `6f515368` and `aa4179fe`, the printed units row (`sdch_bud_hdr_units`) labels all 24 nutrient budget columns as `tons`. Most nutrient values follow the kg convention, while the three bed nutrient fields shown in t × mg/kg are written without dividing by 1,000 (numerically 1,000 times kg). In `.txt` files, the list-directed units write collapses the seven leading blank identifier entries to 30 `tons` tokens under 37 columns; `.csv` files preserve all 37 comma-separated unit columns. Both individual and basin writers preserve those values when aggregating periods. [Header units](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_module.f90#L414-L453), [TXT and CSV openers](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_sd_channel.f90#L218-L276), [Budget assignments](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_control3.f90#L375-L417), [period operators](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_module.f90#L746-L816).
{% endhint %}

## How the nutrient values are formed

- **Inflow and outflow.** The controller takes the inflow snapshot after applicable water-allocation returns, aquifer-link inflows, and `gwflow` exchanges, and before its sediment and nutrient calculations (including channel precipitation). It takes the outflow values from the release hydrograph after point-of-diversion processing. The near-zero-length channel bypass (`chl <= 1.e-3` km) routes its incoming hydrograph downstream without running the budget producer, leaving that channel's daily budget at zero. [Inflow snapshot](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_control3.f90#L78-L157), [outflow snapshot](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_control3.f90#L332-L417), [bypass](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L377-L408).
- **Deposition.** Floodplain organic N and sediment-associated P deposition use the trapping efficiency, the overbank fraction and the corresponding enrichment factor. The dissolved floodplain fields `fp_no3` and `fp_solp` are set to zero. In-channel `ch_orgn` and `ch_orgp` use `wash_bed_fr` times the eroded bank load multiplied by the enrichment factor. [Floodplain assignments](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_sediment3.f90#L137-L162), [channel deposition](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_sediment3.f90#L267-L271).
- **Bank and bed erosion.** The bank routine divides sediment tons times nutrient concentration in mg/kg by 1,000 to obtain kg. It divides phosphorus into soluble and sediment-associated fractions using `p_bio`. The bed routine uses the same concentrations and split without the `/ 1000.` divisor, so its three nutrient values are numerically 1,000 times the kg equivalents. The budget records the calculated bed sediment (`wash_bed_fr * ebtm_t`) and nutrient values, while the line that would add `bed_ero` to routed flow is commented out. `bank_no3` and `bed_no3` stay at zero. [Concentration declarations](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_module.f90#L39-L41), [bank calculation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_sediment3.f90#L237-L248), [bed calculation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_sediment3.f90#L289-L298).
- **Transformations.** `no3_orgn` and `solp_orgp` record the separate transfer calculation that runs when `ht1%flo > 1.e-6` and `bsn_cc%qual2e == 1`. It computes `1 - exp(-rate * ttime)` times `ht1%orgn` or `ht1%sedp`, caps the transfer at `ht1%no3` or `ht1%solp`, and overwrites `ht2%orgn`, `ht2%no3`, `ht2%sedp`, and `ht2%solp` directly from `ht1` plus/minus `ch_trans` (replacing `ch_rtmusk` and `ch_watqual4` outputs for those four pools). Otherwise the transfer fields remain zero. [Transfer reset](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_sediment3.f90#L68-L72), [quality and transfer calculation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_control3.f90#L193-L220).

## Reporting timing and file formatting

Daily rows (`_day`) write after `nyskip` only when `pco%day_print == "y"` and `pco%int_day_cur == pco%int_day`. Both `.txt` (fixed-width `format 100`) and `.csv` (`(*(G0.6,:","))`) emit 37 data values per row ([`sd_chanbud_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_chanbud_output.f90#L17-L75), [`basin_chanbud_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_chanbud_output.f90#L21-L71)).

The opener assigns unit `4814` to both `channel_sd_subday.csv` (when `sp_ob%chandeg > 0`, `time%step > 1`, `channel_sd` daily = `y`, and `csvout = y`) and `sd_chanbud_yr.csv` (when `channel_sd` yearly = `y` and `csvout = y`). Check the [subdaily SD channel flow page](../channel/subdaily-sd-channel-flow.md) for the source limitation. [Subdaily opener](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_sd_channel.f90#L11-L26), [Yearly budget opener](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_sd_channel.f90#L248-L261).

[Back to the Channel Sediment Budgets index](README.md).
