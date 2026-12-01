---
description: HRU nutrient balance output files (`hru_nb_day`, `hru_nb_mon`, `hru_nb_yr`, `hru_nb_aa`) and field schema.
---

# HRU nutrient balance

HRU nutrient balance output is written for each HRU at daily, monthly, yearly, and average annual time steps when `sp_ob%hru > 0` and the corresponding `print.prt` flag `pco%nb_hru%d`, `%m`, `%y`, or `%a` is `y`. [HRU opener gate](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_init.f90#L34), [File setup](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_init.f90#L102-L222), [Data writes](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_output.f90#L72-L79)

* `hru_nb_day.txt` / `hru_nb_day.csv`
* `hru_nb_mon.txt` / `hru_nb_mon.csv`
* `hru_nb_yr.txt` / `hru_nb_yr.csv`
* `hru_nb_aa.txt` / `hru_nb_aa.csv`

A `.csv` copy is written only when `pco%csvout == "y"`. All writing begins after `nyskip` skip years (`time%yrs > pco%nyskip`); daily writes also follow the `day_start`/`yrc_start` to `day_end`/`yrc_end` print window (`pco%day_print == "y"`) and `int_day` print interval, while monthly, yearly, and average-annual rows print on `time%end_mo == 1`, `time%end_yr == 1`, and `time%end_sim == 1`, respectively. Enabling `hru_nb` also opens the header-only `hru_ncycle_*` files (which have no data writer at `aa4179fe`). [Skip-year gate](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L441-L471), [Daily print timing](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/time_control.f90#L193-L207), [CSV setup](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_init.f90#L108-L114), [HRU nutrient-cycling openers](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_init.f90#L118-L177)

* Each file starts with the basin name and `prog`, then the 28-column header row `nb_hdr`, then the 26-entry units row `nb_hdr_units`. [Header lines](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_init.f90#L104-L112)
* Unlike `basin_nb_*` and `lsunit_nb_*`, HRU data rows write all 28 columns: the 7 time and object values, the 19 nutrient-balance components of `hnb_d(j)` (or `hnb_m`, `hnb_y`, `hnb_a`) in declaration order, and the trailing `plant_cov` and `mgt_ops` labels. [Data write](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_output.f90#L73-L77), [Record declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L81-L103), [Header record](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L360-L389)
* The units row `nb_hdr_units` declares 7 leading blank strings followed by 19 `kgha` entries, omitting `plant_cov` and `mgt_ops`. In `.csv` files this writes 26 comma-separated fields against 28 header and data columns; in `.txt` files list-directed output collapses the leading blanks so whitespace-delimited parsers see 19 `kgha` tokens. The source declaration comments give the actual units as `kg N/ha` or `kg P/ha`. [Units row](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L392-L420)
* The `.txt` data format is `4i6,2i8,2x,a8,4f12.3,15f17.3,7x,a16,a30`, which truncates `ob(iob)%name` to 8 characters (`a8`), whereas `.csv` writes the full object name using `'(*(G0.6,:","))'`. [Format](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_output.f90#L327)

See [the nutrient balance overview](README.md#where-the-daily-values-come-from) for how daily source processes, carbon-mode differences, and zeroed diagnostics affect each column.

| Field | Description | Type | Unit |
| --- | --- | --- | --- |
| [jday](hru/jday.md) | Julian day | integer | n/a |
| [mon](hru/mon.md) | Month | integer | n/a |
| [day](hru/day.md) | Day of the month | integer | n/a |
| [yr](hru/yr.md) | Calendar year | integer | n/a |
| [unit](hru/unit.md) | HRU number | integer | n/a |
| [gis_id](hru/gis_id.md) | GIS ID of the HRU object | integer | n/a |
| [name](hru/name.md) | Name of the HRU object | string | n/a |
| [grzn](hru/grzn.md) | Total nitrogen added to soil from grazing | real | kg N/ha |
| [grzp](hru/grzp.md) | Total phosphorus added to soil from grazing | real | kg P/ha |
| [lab_min_p](hru/lab_min_p.md) | Phosphorus moving from the labile mineral pool to the active mineral pool | real | kg P/ha |
| [act_sta_p](hru/act_sta_p.md) | Phosphorus moving from the active mineral pool to the stable mineral pool | real | kg P/ha |
| [fertn](hru/fertn.md) | Total nitrogen applied to soil | real | kg N/ha |
| [fertp](hru/fertp.md) | Total phosphorus applied to soil | real | kg P/ha |
| [fixn](hru/fixn.md) | Nitrogen added to plant biomass via fixation | real | kg N/ha |
| [denit](hru/denit.md) | Nitrogen lost from the nitrate pool by denitrification | real | kg N/ha |
| [act_nit_n](hru/act_nit_n.md) | Nitrogen moving from the active organic pool to the nitrate pool (`cswat = 0`) | real | kg N/ha |
| [act_sta_n](hru/act_sta_n.md) | Nitrogen moving from the active organic pool to the stable pool (`cswat = 0`) | real | kg N/ha |
| [org_lab_p](hru/org_lab_p.md) | Phosphorus moving from the organic pool to the labile pool (`cswat = 0`) | real | kg P/ha |
| [rsd_nitorg_n](hru/rsd_nitorg_n.md) | Residue N mineralization diagnostic cleared before output (always `0.000` in `aa4179fe`) | real | kg N/ha |
| [rsd_laborg_p](hru/rsd_laborg_p.md) | Residue P mineralization diagnostic cleared before output (always `0.000` in `aa4179fe`) | real | kg P/ha |
| [no3atmo](hru/no3atmo.md) | Nitrate added to the soil from atmospheric deposition | real | kg N/ha |
| [nh4atmo](hru/nh4atmo.md) | Ammonia added to the soil from atmospheric deposition | real | kg N/ha |
| [nuptake](hru/nuptake.md) | Plant nitrogen uptake | real | kg N/ha |
| [puptake](hru/puptake.md) | Plant phosphorus uptake | real | kg P/ha |
| [gwsoiln](hru/gwsoiln.md) | Nitrate added to the soil from the aquifer (always `0.000` in `aa4179fe`) | real | kg N/ha |
| [gwsoilp](hru/gwsoilp.md) | Phosphorus added to the soil from the aquifer (always `0.000` in `aa4179fe`) | real | kg P/ha |
| [plant_cov](hru/plant_cov.md) | Plant cover label | string | n/a |
| [mgt_ops](hru/mgt_ops.md) | Management operation label | string | n/a |

## Reporting differences

* The monthly record sums each daily record, and the yearly record adds each monthly record only when `time%end_mo == 1` (regardless of whether `hru_nb_mon` is printed). Any trailing partial month at the end of a simulation is therefore omitted from yearly and average-annual totals. [Daily accumulation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_output.f90#L41), [Yearly sum and reset](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_output.f90#L100-L163)
* At year end (`time%end_yr == 1`), `hnb_y(j)` is added to `hnb_a(j)` and printed if `pco%nb_hru%a`/`%y` is enabled (`hnb_y(j)` is cleared at end of year in [`time_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/time_control.f90#L329)). [Yearly print](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_output.f90#L169-L206)
* The average-annual file is written once when `time%end_sim == 1`, after dividing `hnb_a(j)` by `time%yrs_prt` (making the units `kg N/ha/year` or `kg P/ha/year`, though `nb_hdr_units` still prints `kgha`), and then `hnb_a(j)` is reset to `hnbz`. [Average annual write and reset](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_output.f90#L263-L272), [`time%yrs_prt` calculation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/time_control.f90#L146-L189)
