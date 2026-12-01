# Routing unit constituent fluxes

Routing unit constituent output is written for each routing unit at daily, monthly, yearly, and average annual time steps. Every period is gated on `sp_ob%ru > 0`, `cs_db%num_cs > 0`, and the `print.prt` flag `pco%cs_ru%d`, `%m`, `%y`, or `%a == "y"`. After skipped warm-up years (`time%yrs > pco%nyskip`), daily rows are written on every simulation day whenever `pco%cs_ru%d == "y"`, without checking `pco%day_print` or `pco%int_day`. [Daily file setup](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_const.f90#L729-L764), [monthly](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_const.f90#L767-L802), [yearly](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_const.f90#L805-L840), [average annual](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_const.f90#L843-L878), [reporting gate](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L617-L619), [data writes](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_cs_output.f90#L47-L315)

* rout\_unit\_cs\_day.txt
* rout\_unit\_cs\_day.csv
* rout\_unit\_cs\_mon.txt
* rout\_unit\_cs\_mon.csv
* rout\_unit\_cs\_yr.txt
* rout\_unit\_cs\_yr.csv
* rout\_unit\_cs\_aa.txt
* rout\_unit\_cs\_aa.csv

A `.csv` copy is written only when `pco%csvout == "y"`, using `(*(G0.6,:","))` formatting (whereas `.txt` files use `4i6,2i8,500e15.4`). [CSV condition](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_const.f90#L757-L762), [TXT format](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_cs_output.f90#L315)

* Each `.txt` file starts with the basin name and `prog`, a title line, a definitions list, and one column-name row. [Header lines](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_const.f90#L732-L756)
* Every data row begins with six values: `jday`, `mon`, `day`, `yr`, `unit`, and `gis_id`. Then it holds sixteen groups of values in the table order below, each with `cs_db%num_cs` values (`6 + 16 × cs_db%num_cs`, or 54 values when `cs_db%num_cs = 3`). [Data row](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_cs_output.f90#L48-L64)
* The column-name row is the fixed header record `rucsb_hdr`. It names three constituent columns for each group: `seo4`, `seo3`, and `born`. [Header record](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/constituent_mass_module.f90#L504-L576)
* The source comment on the `total` header names says `total` is `surq + latq + tile` (matching the HRU `hd(1)` hydrograph), while the `.txt` legend line says `total` is `perc + surq + latq + tile`. [Header comment](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/constituent_mass_module.f90#L512), [legend](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_const.f90#L739)

| Field | Description | Type | Unit |
| --- | --- | --- | --- |
| [jday](routing-unit/jday.md) | Julian day | integer | n/a |
| [mon](routing-unit/mon.md) | Month | integer | n/a |
| [day](routing-unit/day.md) | Day of the month | integer | n/a |
| [yr](routing-unit/yr.md) | Calendar year | integer | n/a |
| [unit](routing-unit/unit.md) | Routing unit number | integer | n/a |
| [gis\_id](routing-unit/gis_id.md) | GIS ID of the routing unit | integer | n/a |
| [total\_seo4, total\_seo3, total\_born](routing-unit/total.md) | Total constituent mass out (`surq + latq + tile`) | real | kg |
| [perc\_seo4, perc\_seo3, perc\_born](routing-unit/perc.md) | Mass in deep percolation (soil --> aquifer) | real | kg |
| [surq\_seo4, surq\_seo3, surq\_born](routing-unit/surq.md) | Mass in surface runoff (soil --> stream) | real | kg |
| [latq\_seo4, latq\_seo3, latq\_born](routing-unit/latq.md) | Mass in soil lateral flow (soil --> stream) | real | kg |
| [tile\_seo4, tile\_seo3, tile\_born](routing-unit/tile.md) | Mass in tile drainage (soil --> stream) | real | kg |
| [sedm\_seo4, sedm\_seo3, sedm\_born](routing-unit/sedm.md) | Mass in sediment runoff (always `0.` in this revision) | real | kg |
| [wtsp\_seo4, wtsp\_seo3, wtsp\_born](routing-unit/wtsp.md) | Mass in wetland seepage (wetland --> soil) | real | kg |
| [irsw\_seo4, irsw\_seo3, irsw\_born](routing-unit/irsw.md) | Mass in surface water irrigation (always `0.` in this revision) | real | kg |
| [irgw\_seo4, irgw\_seo3, irgw\_born](routing-unit/irgw.md) | Mass in groundwater irrigation (always `0.` in this revision) | real | kg |
| [irwo\_seo4, irwo\_seo3, irwo\_born](routing-unit/irwo.md) | Mass in outside source irrigation (always `0.` in this revision) | real | kg |
| [rain\_seo4, rain\_seo3, rain\_born](routing-unit/rain.md) | Mass in rainfall (outside --> soil) | real | kg |
| [dryd\_seo4, dryd\_seo3, dryd\_born](routing-unit/dryd.md) | Mass in dry deposition (outside --> soil) | real | kg |
| [fert\_seo4, fert\_seo3, fert\_born](routing-unit/fert.md) | Mass in applied manure fertilizer (outside --> soil) | real | kg |
| [uptk\_seo4, uptk\_seo3, uptk\_born](routing-unit/uptk.md) | Mass in plant uptake (always `0.` in this revision) | real | kg |
| [rctn\_seo4, rctn\_seo3, rctn\_born](routing-unit/rctn.md) | Mass transferred via reaction (soil --> outside) | real | kg |
| [sorb\_seo4, sorb\_seo3, sorb\_born](routing-unit/sorb.md) | Mass transferred via sorption (soil --> sorbed mass) | real | kg |

## Where the daily values come from

`ru_control` accumulates routing-unit constituent diagnostics across elements belonging to routing unit `iru`, and `ru_cs_output` zeroes the daily arrays immediately after each day's output step. [Element accumulation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_control.f90#L110-L224) · [Daily reset](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_cs_output.f90#L86-L102)

| Group | Calculation and limits |
| --- | --- |
| `total`, `perc`, `surq`, `latq`, `tile` | For each HRU element (`ob(iob)%typ == "hru"`), `ru_control` copies `hcs1%cs(ics) = ef * obcs(iob)%hd(ihtypno)%cs(ics)` (where `ef` is `ru_elem%frac`, or expanded by `ru_da / hru_area` when `frac < 0.99999`) into `rucsb_d(iru)%hd(1..5)`. Note that: (1) `hd(1)` (`total`) is `surq + latq + tile` (including `sedm`, `urbq`, and `wetq`) from `hru_hyds`, **excluding** `perc` (`hd(2)`), contrary to the `.txt` legend; and (2) incoming constituent loads routed from upstream objects (`hin_sur`, `hin_lat`, `hin_til`) are added to `obcs(icmd)%hd` for downstream routing but are **not** added to `rucsb_d`. [Expansion](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_control.f90#L110-L147) · [hydrograph copy](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_control.f90#L191-L196) · [HRU total](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_hyds.f90#L183-L186) · [HRU surface](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_hyds.f90#L101) · [Upstream exclusion](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_control.f90#L299-L305) |
| `sedm`, `wtsp`, `irsw`, `irgw`, `irwo`, `rain`, `dryd`, `fert`, `uptk`, `rctn`, `sorb` | Sum `hcsb_d(hru_num)%cs(ics) * hru(hru_num)%area_ha` into `ru_hru_csb_d(iru)` only when an HRU element routes hydrograph `ihtypno == 1` (`tot`), and without applying `ru_elem%frac`. Inherited inactive HRU terms (`sedm`, `irsw`, `irgw`, `irwo`, `uptk`) stay `0.`, and `fert` reflects only `manu` (and any unprinted warm-up carryover). [HRU landscape sum](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_control.f90#L197-L223) · [HRU diagnostic sources](hru.md#where-the-daily-values-come-from) |

## Reporting differences

* The file title ends in `daily`, `monthly`, `yearly`, or `average annaul`; the average annual title is spelled `annaul` in the source. [Daily title](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_const.f90#L734), [average annual title](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_const.f90#L848)
* In the average annual `.txt` legend, the unit is `kg/yr` instead of `kg`. However, all four `.csv` files—including `rout_unit_cs_aa.csv`—print `all values in kg` on line 2. [Daily CSV](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_const.f90#L760), [monthly CSV](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_const.f90#L798), [yearly CSV](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_const.f90#L836), [average annual legend and CSV](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_const.f90#L853-L874)
* Monthly and yearly rows write accumulated daily totals. Monthly totals are added into the yearly accumulator only at calendar month end (`time%end_mo == 1`), so a simulation ending mid-month omits that final partial month from `_mon`, `_yr`, and `_aa` sums. Average annual rows divide every group by `time%nbyr` rather than `time%yrs_prt`, understating averages when `pco%nyskip > 0` or a partial year is run. [Monthly write and transfer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_cs_output.f90#L105-L162), [average annual division](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_cs_output.f90#L257-L274)
