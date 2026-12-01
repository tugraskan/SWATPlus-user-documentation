# Alternate Channel Routing Output

The alternate `channel_{day,mon,yr,aa}.{txt,csv}` and `basin_cha_{day,mon,yr,aa}.{txt,csv}` reports have 66 columns (`ch_hdr`) in SWAT+ dev (`aa4179fe`). In [print.prt](../../introduction-1/simulation-settings/print.prt/README.md), their openers read `channel` and `basin_cha`, respectively (`d`, `m`, `y`, `a`), with `csvout = y` adding CSV files ([individual print row](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_print_codes_read.f90#L537-L544); [basin print row](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_print_codes_read.f90#L223-L230)). Individual files open only when `sp_ob%chan > 0` ([individual opener](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_channel.f90#L24-L90)), whereas [`header_write`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_write.f90#L246-L304) opens basin files from `print.prt` alone even when `sp_ob%chan == 0` (leaving them header-only).

{% hint style="warning" %}
At source revision `aa4179fe`, the `chan` routing branch in [`command`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L305-L310) is commented out. The output writers [`channel_output`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/channel_output.f90#L1-L72) and [`basin_channel_output`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_channel_output.f90#L1-L69) remain active after `time%yrs > pco%nyskip` ([writer calls](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L574-L576); [basin call](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L638)), so when `sp_ob%chan > 0` every numeric column prints `0.000`.
{% endhint %}

## `print.prt` timing, operators, and TXT vs CSV parity

Daily rows follow `pco%day_print` and `pco%int_day`; monthly rows print when `time%end_mo == 1`; yearly rows print when `time%end_yr == 1`; and average-annual rows print when `time%end_sim == 1`. Both writers sum daily `ch_d` records across all days in each complete calendar month (without day-count division in `_mon` or `_yr`), omit any final partial month from `_yr` and `_aa`, and divide `_aa` by `time%yrs_prt` ([individual period logic](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/channel_output.f90#L37-L68); [basin period logic](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_channel_output.f90#L33-L64)).

- **Operator omissions (`ch_dep` and `ch_mult`):** [`ch_add`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/channel_module.f90#L356-L418) and [`ch_div`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/channel_module.f90#L420-L482) sum and divide all fields (including concentration fields `sed_conc` and `tot_ssed`) except `ch_dep`, which stays `0.`. [`ch_mult`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/channel_module.f90#L484-L541) omits `volat`, `setlpst`, `resuspst`, `difus`, `reactb`, and `ch_dep`.
- **Basin identifiers and `files_out.out`:** [`basin_channel_output`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_channel_output.f90#L25-L27) writes `1` in `unit` and `gis_id` and `bsn%name` in `name`. When opening `basin_cha_day.csv` and `basin_cha_mon.csv`, [`header_write`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_write.f90#L253-L273) logs `.txt` filenames to `files_out.out` (`unit 9000`) instead of `.csv`.
- **TXT vs CSV units and label mismatches:** Both `.txt` and `.csv` emit 66 header and 66 data columns, but `.txt` list-directed writes collapse the 7 blank identifier strings into **59** whitespace-delimited unit tokens under 66 headers. [`ch_hdr_units`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/channel_module.f90#L272-L339) prints `ha-m` for `evap` and `tloss` while [`ch_output`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/channel_module.f90#L125-L126) comments say `m^3/s`, and prints `----` for columns 45–66 (`bacp` through `tot_ssed`).

## Column schema

| Field | Description | Unit |
| --- | --- | --- |
| [jday](jday-alternate-channel-routing-output.md) | Day of year | n/a |
| [mon](mon-alternate-channel-routing-output.md) | Month | n/a |
| [day](day-alternate-channel-routing-output.md) | Day of month | n/a |
| [yr](yr-alternate-channel-routing-output.md) | Calendar year | n/a |
| [unit](unit-alternate-channel-routing-output.md) | Channel object ID (`jrch`), or `1` in basin files | n/a |
| [gis_id](gis_id-alternate-channel-routing-output.md) | GIS identifier, or `1` in basin files | n/a |
| [name](name-alternate-channel-routing-output.md) | Channel object name, or `bsn%name` in basin files | n/a |
| [flo_in](flo_in-alternate-channel-routing-output.md) | Incoming water volume | ha-m |
| [flo_out](flo_out-alternate-channel-routing-output.md) | Outgoing water volume | ha-m |
| [evap](evap-alternate-channel-routing-output.md) | Evaporation loss (`m^3/s` in struct comment) | ha-m |
| [tloss](tloss.md) | Transmission loss (`m^3/s` in struct comment) | ha-m |
| [sed_in](sed_in-alternate-channel-routing-output.md) | Incoming sediment | tons |
| [sed_out](sed_out-alternate-channel-routing-output.md) | Outgoing sediment | tons |
| [sed_conc](sed_conc.md) | Sediment concentration | mg/L |
| [orgn_in](orgn_in-alternate-channel-routing-output.md) | Incoming organic nitrogen | kg N |
| [orgn_out](orgn_out-alternate-channel-routing-output.md) | Outgoing organic nitrogen | kg N |
| [orgp_in](orgp_in.md) | Incoming organic phosphorus | kg P |
| [orgp_out](orgp_out.md) | Outgoing organic phosphorus | kg P |
| [no3_in](no3_in-alternate-channel-routing-output.md) | Incoming nitrate nitrogen | kg N |
| [no3_out](no3_out-alternate-channel-routing-output.md) | Outgoing nitrate nitrogen | kg N |
| [nh4_in](nh4_in.md) | Incoming ammonium | kg |
| [nh4_out](nh4_out.md) | Outgoing ammonium | kg |
| [no2_in](no2_in-alternate-channel-routing-output.md) | Incoming nitrite | kg |
| [no2_out](no2_out-alternate-channel-routing-output.md) | Outgoing nitrite | kg |
| [solp_in](solp_in-alternate-channel-routing-output.md) | Incoming soluble phosphorus | kg P |
| [solp_out](solp_out-alternate-channel-routing-output.md) | Outgoing soluble phosphorus | kg P |
| [chla_in](chla_in-alternate-channel-routing-output.md) | Incoming chlorophyll a | kg |
| [chla_out](chla_out-alternate-channel-routing-output.md) | Outgoing chlorophyll a | kg |
| [cbod_in](cbod_in-alternate-channel-routing-output.md) | Incoming carbonaceous biochemical oxygen demand | kg |
| [cbod_out](cbod_out-alternate-channel-routing-output.md) | Outgoing carbonaceous biochemical oxygen demand | kg |
| [dis_in](dis_in.md) | Incoming dissolved oxygen | kg |
| [dis_out](dis_out.md) | Outgoing dissolved oxygen | kg |
| [solpst_in](solpst_in.md) | Incoming dissolved pesticide | mg |
| [solpst_out](solpst_out.md) | Outgoing dissolved pesticide | mg |
| [sorbpst_in](sorbpst_in.md) | Incoming sorbed pesticide | mg |
| [sorbpst_out](sorbpst_out.md) | Outgoing sorbed pesticide | mg |
| [react](react.md) | Pesticide reaction loss in water | mg |
| [volat](volat.md) | Pesticide volatilization | mg |
| [setlpst](setlpst.md) | Pesticide settling | mg |
| [resuspst](resuspst.md) | Pesticide resuspension | mg |
| [difus](difus.md) | Pesticide diffusion | mg |
| [reactb](reactb.md) | Pesticide reaction loss in benthic sediment | mg |
| [bury](bury.md) | Pesticide burial | mg |
| [sedpest](sedpest.md) | Pesticide in sediment | mg |
| [bacp](bacp.md) | Persistent bacteria output | # cfu/100mL (`----` printed) |
| [baclp](baclp.md) | Less-persistent bacteria output | # cfu/100mL (`----` printed) |
| [met1](met1.md) | Metal 1 output | kg (`----` printed) |
| [met2](met2.md) | Metal 2 output | kg (`----` printed) |
| [met3](met3.md) | Metal 3 output | kg (`----` printed) |
| [sand_in](sand_in.md) | Incoming sand | tons (`----` printed) |
| [sand_out](sand_out.md) | Outgoing sand | tons (`----` printed) |
| [silt_in](silt_in.md) | Incoming silt | tons (`----` printed) |
| [silt_out](silt_out.md) | Outgoing silt | tons (`----` printed) |
| [clay_in](clay_in.md) | Incoming clay | tons (`----` printed) |
| [clay_out](clay_out.md) | Outgoing clay | tons (`----` printed) |
| [smag_in](smag_in.md) | Incoming small aggregates | tons (`----` printed) |
| [smag_out](smag_out.md) | Outgoing small aggregates | tons (`----` printed) |
| [lag_in](lag_in-alternate-channel-routing-output.md) | Incoming large aggregates | tons (`----` printed) |
| [lag_out](lag_out-alternate-channel-routing-output.md) | Outgoing large aggregates | tons (`----` printed) |
| [grvl_in](grvl_in.md) | Incoming gravel | tons (`----` printed) |
| [grvl_out](grvl_out.md) | Outgoing gravel | tons (`----` printed) |
| [bnk_ero](bnk_ero.md) | Bank erosion | tons (`----` printed) |
| [ch_deg](ch_deg.md) | Channel degradation | tons (`----` printed) |
| [ch_dep](ch_dep.md) | Channel deposition (omitted in `ch_add` / `ch_div`) | tons (`----` printed) |
| [fp_dep](fp_dep.md) | Floodplain deposition | tons (`----` printed) |
| [tot_ssed](tot_ssed.md) | Total suspended sediment concentration | mg/L (`----` printed) |

[Back to the Channel index](README.md).
