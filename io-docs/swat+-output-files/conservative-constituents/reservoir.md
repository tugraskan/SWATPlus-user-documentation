# Reservoir constituent fluxes and state variables

Reservoir constituent output is written for each reservoir at daily, monthly, yearly, and average annual time steps. A period is active when the model has reservoirs (`sp_ob%res > 0`), `cs_db%num_cs > 0`, and the `print.prt` flag `pco%cs_res%d`, `%m`, `%y`, or `%a` is `y`. After skipped warm-up years (`time%yrs > pco%nyskip`), daily rows are written on every simulation day whenever `pco%cs_res%d == "y"`, without checking `pco%day_print` or `pco%int_day`. [Daily file setup](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_const.f90#L597-L627), [monthly](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_const.f90#L630-L660), [yearly](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_const.f90#L663-L693), [average annual](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_const.f90#L696-L726), [reporting gate](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L598-L610), [data writes](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_cs_output.f90#L43-L259)

* reservoir\_cs\_day.txt
* reservoir\_cs\_day.csv
* reservoir\_cs\_mon.txt
* reservoir\_cs\_mon.csv
* reservoir\_cs\_yr.txt
* reservoir\_cs\_yr.csv
* reservoir\_cs\_aa.txt
* reservoir\_cs\_aa.csv

A `.csv` copy is written only when `pco%csvout == "y"`, using `(*(G0.6,:","))` formatting (whereas `.txt` files use `4i6,2i8,500e15.4`). Unlike `hru_cs_*`, `aquifer_cs_*`, and `rout_unit_cs_*`, `reservoir_cs_*.csv` omits any units note row and prints `rescs_hdr` directly on line 2 after `bsn%name, prog`. [CSV condition](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_const.f90#L621-L625), [TXT format](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_cs_output.f90#L264)

* Each `.txt` file starts with the basin name and `prog`, a title line, a definitions list, and one column-name row. [Header lines](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_const.f90#L599-L620)
* Every data row begins with six values: `jday`, `mon`, `day`, `yr`, `unit`, and `gis_id`. Then it holds eleven groups of values in the table order below, each with one value per constituent (`cs_db%num_cs` values), and ends with one `vol_m3` value (`6 + 11 × cs_db%num_cs + 1`, or 40 values when `cs_db%num_cs = 3`). [Data row](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_cs_output.f90#L44-L56)
* The column-name row is the fixed header record `rescs_hdr`. It names three constituent columns for each group: `seo4`, `seo3`, and `born`. The `irr` group appears in the header as `seo4_irrg`, `seo3_irrg`, and `born_irrg`. [Header record](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_cs_module.f90#L57-L99)

| Field | Description | Type | Unit |
| --- | --- | --- | --- |
| [jday](reservoir/jday.md) | Julian day | integer | n/a |
| [mon](reservoir/mon.md) | Month | integer | n/a |
| [day](reservoir/day.md) | Day of the month | integer | n/a |
| [yr](reservoir/yr.md) | Calendar year | integer | n/a |
| [unit](reservoir/unit.md) | Reservoir number | integer | n/a |
| [gis\_id](reservoir/gis_id.md) | GIS ID of the reservoir | integer | n/a |
| [seo4\_in, seo3\_in, born\_in](reservoir/in.md) | Mass entering reservoir with inflow | real | kg |
| [seo4\_out, seo3\_out, born\_out](reservoir/out.md) | Mass leaving reservoir with outflow | real | kg |
| [seo4\_seep, seo3\_seep, born\_seep](reservoir/seep.md) | Mass leaving reservoir via seepage | real | kg |
| [seo4\_setl, seo3\_setl, born\_setl](reservoir/setl.md) | Mass settling to bottom of reservoir | real | kg |
| [seo4\_rctn, seo3\_rctn, born\_rctn](reservoir/rctn.md) | Mass consumed due to chemical reaction | real | kg |
| [seo4\_prod, seo3\_prod, born\_prod](reservoir/prod.md) | Mass produced due to chemical reaction | real | kg |
| [seo4\_fert, seo3\_fert, born\_fert](reservoir/fert.md) | Mass added to reservoir via fertilizer (always `0.` in this revision) | real | kg |
| [seo4\_irrg, seo3\_irrg, born\_irrg](reservoir/irr.md) | Mass removed from reservoir for irrigation (always `0.` in this revision) | real | kg |
| [seo4\_div, seo3\_div, born\_div](reservoir/div.md) | Mass removed (-) or added (+) via diversion (always `0.` in this revision) | real | kg |
| [seo4\_mass, seo3\_mass, born\_mass](reservoir/mass.md) | Mass stored in reservoir | real | kg |
| [seo4\_conc, seo3\_conc, born\_conc](reservoir/conc.md) | Concentration in reservoir water | real | g/m3 |
| [vol\_m3](reservoir/vol_m3.md) | Volume of water stored in reservoir | real | m3 |

## Where the daily values come from

`res_control` runs `res_cs` after the water budget when the reservoir is active; before construction, inflows pass through and `res_cs` is skipped. [Bypass and call](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_control.f90#L229-L263)

| Group | Calculation and limits |
| --- | --- |
| `in`, `out`, `seep`, `setl` | When end-of-water-budget volume `res(jres)%flo > 1.` m³, `res_cs` uses the previous day's stored concentration `res_water(jres)%csc(ics)` (g/m³) to compute outflow (`ht2%flo`), seepage (`res_wat_d(jres)%seep`), and settling (`v_settle * area`), adding `obcs(icmd)%hin(1)%cs(ics)` to `mass_avail` and sequentially capping each loss at remaining `mass_avail`. [Sequential budget](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_cs.f90#L56-L97) |
| `rctn`, `prod` | `rctn` applies first-order temperature-adjusted decay (`theta(k, theta_c, tave) * res(jres)%flo * cs_conc_beg / 1000`, capped at `mass_avail`) for all three constituents (`seo4`, `seo3`, `born`). Selenate consumed (`cs_rctn` for `ics = 1`) becomes selenite production (`prod` for `ics = 2`); `prod` is `0.` for `seo4` and `born`. [Reaction and production](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_cs.f90#L100-L123) |
| `mass`, `conc`, `vol_m3` | Records end-of-day `cs_mass_end`, `(cs_mass_end * 1000) / res(jres)%flo`, and `res(jres)%flo` in `volm`. On entry, `res_cs` clears `inflow`, `outflow`, `seep`, `settle`, `rctn`, `irrig`, `mass`, and `conc`, but does **not** clear `prod` or `volm`; `cs_balance` also skips clearing `prod` and `volm`, so when `res(jres)%flo <= 1.` m³, `prod` and `vol_m3` retain their previous day's values. [End-of-day state](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_cs.f90#L126-L143) · [entry reset](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_cs.f90#L44-L56) · [Basin reset list](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cs_balance.f90#L645-L654) |
| `fert`, `irr`, `div` | No active routine populates `fert` or `div` on `rescs_d`, and `res_cs` resets `irrig` to `0.` on entry (the `cs_irrig` call in `wallo_pou_deliv` is commented out). These three groups remain `0.` in this source revision. [Entry reset](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_cs.f90#L50) · [Disabled irrigation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/wallo_pou_deliv.f90#L75-L78) |

## Reporting differences

* The file title ends in `daily`, `monthly`, `yearly`, or `average annual`. [Titles](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_const.f90#L602)
* In the monthly and yearly legends, the `mass`, `conc`, and `vol_m3` lines end with `(averaged over month)` or `(averaged over year)`. In the average annual legend they end with `(averaged over years)`. [Monthly](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_const.f90#L649-L651), [yearly](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_const.f90#L682-L684), [average annual](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_const.f90#L715-L717)
* In the average annual legend, the nine flux lines `in` to `div` give the unit `kg/yr`. [Average annual legend](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_const.f90#L706-L714)
* Monthly rows divide `mass`, `conc`, and `vol_m3` by the days in the month; yearly rows divide the same values by `time%day_end_yr`. Monthly totals are added into the yearly accumulator only at calendar month end (`time%end_mo == 1`), so a simulation ending mid-month omits that final partial month from `_mon`, `_yr`, and `_aa` sums while still dividing yearly states by `time%day_end_yr`. Average annual rows divide every group and `vol_m3` by `time%nbyr` rather than `time%yrs_prt`, understating averages when `pco%nyskip > 0` or a partial year is run and leaving `_aa` states as sums of daily values per configured year. [Monthly](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_cs_output.f90#L75-L96), [yearly](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_cs_output.f90#L144-L166), [average annual](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_cs_output.f90#L215-L230)
