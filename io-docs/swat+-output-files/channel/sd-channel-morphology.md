# SD Channel Morphology Output

The `channel_sdmorph_{day,mon,yr,aa}.{txt,csv}` and `basin_sd_chamorph_{day,mon,yr,aa}.{txt,csv}` files share this 33-column schema (`sdch_hdr`). In [print.prt](../../introduction-1/simulation-settings/print.prt/README.md), select `d`, `m`, `y`, and `a` periods on `channel_sd` (per-channel) or `basin_sd_cha` (basin), and set `csvout = y` for CSV files. Individual files open only when `sp_ob%chandeg > 0`, whereas [`header_write`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_write.f90#L371-L429) opens basin morphology headers from `print.prt` alone; both writers run only when `sp_ob%chandeg > 0` and `time%yrs > pco%nyskip` ([individual opener](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_sd_channel.f90#L148-L214); [command callers](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L441), [loops](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L579), [basin caller](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L639)).

Both `.txt` and `.csv` emit 33 header and 33 data columns. In `.csv`, the units row has 33 comma-separated fields (7 leading empty identifier slots); in `.txt`, list-directed `write (unit,*)` collapses those 7 blank strings into **26** whitespace-delimited unit tokens under 33 headers ([`sdch_hdr_units`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_module.f90#L334-L369)).

## Source assignment nuances and always-zero columns

Several morphology columns differ from their heading or remain zero in SWAT+ dev (`aa4179fe`):

- **`washld` and `bedld`:** [`sd_channel_control3`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_control3.f90#L418-L420) assigns `chsd_d%washld = ob(icmd)%hd(1)%sed` (total outgoing sediment, duplicating `sed_out`), `chsd_d%bedld = ch_dep%sed` (in-channel deposition), and `chsd_d%dep = fp_dep%sed` (floodplain deposition only). `deg_btm` (tons) writes `bed_ero%sed = wash_bed_fr * ebtm_t`, which is excluded from routed `sed_out` because `!ht1 = ht1 + bed_ero` is commented out ([bed erosion](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_sediment3.f90#L289-L298)).
- **Five always-zero columns:** Local `ebtm_m`, `ebank_m`, and `hc_sed` in [`sd_channel_control3`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_control3.f90#L33-L35) stay `0.` (while `sd_channel_sediment3` writes its own local `ebtm_m`/`ebank_m` only to `ch_morph`, not `chsd_d`), and neither `chsd_d%hc_m` nor `sd_ch_vel%vel_bf` is ever assigned. Consequently, `hc_sed`, `deg_btm` (`m`), `deg_bank` (`m`), `hc_len`, and `velav_bf` always print `0.000` ([assignments](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_control3.f90#L423-L432)).
- **`dep_bf` unit label:** The units row prints `m/s` for `dep_bf`, whereas [`sd_hydsed_init`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_hydsed_init.f90#L142) initializes `sd_ch_vel%dep_bf = sd_ch%chd` in metres (`m`) ([units declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_module.f90#L366); [assignment](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_control3.f90#L431)).
- **Near-zero-length bypass:** When `sd_ch(isdch)%chl <= 1.e-3` km, [`command`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L379-L404) sets `flo_in`, `flo_out`, `sed_in`, `sed_out`, `width`, `depth`, and `slope` from loop temporary `ht1` / `sd_ch` and leaves `geo_bf`, `flo_in_mm`, `aqu_in_mm`, `flo_out_mm`, `sed_stor`, `n_tot`, `p_tot`, `dep_bf`, and `velav_bf` at `0.`.

## How to read the reporting periods

Daily rows follow `pco%day_print` and `pco%int_day`; monthly rows print at `time%end_mo == 1`; yearly rows print at `time%end_yr == 1`; and average-annual rows print at `time%end_sim == 1`. Because monthly accumulators transfer to yearly accumulators only when `time%end_mo == 1`, any final partial month is omitted from `_mon`, `_yr`, and `_aa`. [`time_control`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/time_control.f90#L313-L319) clears `chsd_y` at year-end, so if the final simulation year contains no complete calendar month (`width`/`depth`/`slope` remain `0.` in `chsd_y`), `chsd_add` carries `0.` into `chsd_a` ([per-channel accumulation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_chanmorph_output.f90#L29-L71); [basin accumulation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_chanmorph_output.f90#L33-L72); [addition operator](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_module.f90#L818-L848)).

In every basin row, `unit` and `gis_id` are `1`, and `name` is `bsn%name`. [`basin_chanmorph_output`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_chanmorph_output.f90#L12-L18) sums most fields across all SWAT-DEG channels (`1..sp_ob%chandeg`), except `width`, `depth`, and `slope` which overwrite with the last channel in the loop (`chsd_add`).

| Fields | Per-channel `_mon` / `_yr` | Per-channel `_aa` | Basin `_mon` / `_yr` | Basin `_aa` |
| --- | --- | --- | --- | --- |
| `flo_in`, `geo_bf`, `flo_out`, `peakr`, `sed_stor`, `n_tot`, `p_tot`, `dep_bf`, `velav_bf` | Divided by month length or `time%day_end_yr` | Sum divided by `time%days_prt` (`/`) | Daily sums across days and channels (no day-count division) | Yearly sums divided by `time%yrs_prt` (`/`, not `days_prt`) |
| `sed_in`..`hc_sed`, `deg_btm` (m)..`flo_out_mm` | Sums over complete months | Yearly sums divided by `time%yrs_prt` (`//`) | Monthly sum divided by month length (`//`); yearly sum undivided | Running `bchsd_a` divided by `time%day_end_yr` at each year-end (`//`), then by `time%days_prt` at `end_sim` |
| `width`, `depth`, `slope` | Last complete-month value (`0` if final year has `<1` complete month) | Final complete-month value (`0` if final year has `<1` complete month) | Last channel's latest value | Last channel's final complete-month value |

Notice that `basin_sd_chamorph_aa` divides Group 1 fields by `time%yrs_prt` instead of `time%days_prt` and applies `// time%day_end_yr` cumulatively to Group 2 fields at every year-end before `// time%days_prt` ([division operators](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_module.f90#L850-L912); [basin year-end and `_aa`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_chanmorph_output.f90#L48-L72)).

## Column schema

| Field | Description | Unit |
| --- | --- | --- |
| [jday](jday-morphology.md) | Julian day | n/a |
| [mon](mon-morphology.md) | Month | n/a |
| [day](day-morphology.md) | Day of the month | n/a |
| [yr](yr-morphology.md) | Year | n/a |
| [unit](unit-morphology.md) | Channel object ID (`ichan`), or `1` in basin files | n/a |
| [gis_id](gis_id-morphology.md) | Object ID in GIS, or `1` in basin files | n/a |
| [name](name-morphology.md) | Channel object name, or `bsn%name` in basin files | n/a |
| [flo_in](flo_in-morphology.md) | Channel inflow rate | m3/s |
| [geo_bf](geo_bf.md) | Linked 1-D aquifer geomorphic baseflow entering the channel | m3/s |
| [flo_out](flo_out-morphology.md) | Channel outflow rate | m3/s |
| [peakr](peakr.md) | Daily peak inflow rate | m3/s |
| [sed_in](sed_in-morphology.md) | Sediment inflow (`ob%hin%sed`) | tons |
| [sed_out](sed_out-morphology.md) | Sediment outflow | tons |
| [washld](washld.md) | Washload (reports total outgoing sediment `sed_out`) | tons |
| [bedld](bedld.md) | Bedload (reports in-channel sediment deposition `ch_dep%sed`) | tons |
| [dep](dep.md) | Floodplain sediment deposition (`fp_dep%sed`) | tons |
| [deg_btm](deg_btm-morphology.md) | Bottom erosion washload fraction (`bed_ero%sed`; not routed into `sed_out`) | tons |
| [deg_bank](deg_bank-morphology.md) | Channel bank erosion sediment (`bank_ero%sed`) | tons |
| [hc_sed](hc_sed.md) | Headcut sediment (always `0.000` in `aa4179fe`) | tons |
| [width](width.md) | Channel bankfull width | m |
| [depth](depth.md) | Channel bankfull depth | m |
| [slope](slope.md) | Channel slope | m/m |
| [deg_btm](deg_btm-morphology-2.md) | Bottom degradation depth (always `0.000` in `aa4179fe`) | m |
| [deg_bank](deg_bank-morphology-2.md) | Bank degradation depth (always `0.000` in `aa4179fe`) | m |
| [hc_len](hc_len.md) | Headcut length (always `0.000` in `aa4179fe`) | m |
| [flo_in_mm](flo_in_mm.md) | Channel inflow depth over channel drainage area | mm |
| [aqu_in_mm](aqu_in_mm.md) | Linked 1-D aquifer inflow depth over channel drainage area | mm |
| [flo_out_mm](flo_out_mm.md) | Channel outflow depth over channel drainage area | mm |
| [sed_stor](sed_stor-morphology.md) | Sediment stored in the channel | tons |
| [n_tot](n_tot.md) | Total outgoing nitrogen (`orgn + no3 + nh3 + no2`) | kg N |
| [p_tot](p_tot.md) | Total outgoing phosphorus (`sedp + solp`) | kg P |
| [dep_bf](dep_bf.md) | Bankfull channel depth (units row prints `m/s`) | m |
| [velav_bf](velav_bf.md) | Average bankfull velocity (always `0.000` in `aa4179fe`) | m/s |

[Back to the Channel index](README.md).
