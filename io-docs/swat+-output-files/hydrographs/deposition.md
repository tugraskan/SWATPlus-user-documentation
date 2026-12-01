# Hydrograph Deposition

`deposition_day`, `deposition_mon`, `deposition_yr`, and `deposition_aa` each have TXT and optional CSV variants. The files use the same daily, monthly, yearly, and average-annual switches as `hyd` in [print.prt](../../introduction-1/simulation-settings/print.prt/README.md); `csvout = y` opens the CSV companions. All eight variants have the same 24 headings and 24 data values. [Openers and headers](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_hyd.f90#L143-L204) · [Writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hyddep_output.f90#L19-L69)

| Position | Heading | Value | Printed unit |
| ---: | --- | --- | --- |
| 1 | `jday` | Julian day | blank |
| 2 | `mon` | Month | blank |
| 3 | `day` | Day of month | blank |
| 4 | `yr` | Year | blank |
| 5 | `name` | Current object name | blank |
| 6 | `type` | Current object type (`hru` or `ru` at the active call sites) | blank |
| 7 | `flo` | `ht1%flo` | `m^3/s` (actual volume in m3) |
| 8 | `sed` | `ht1%sed` | tons |
| 9 | `orgn` | `ht1%orgn` | kg N |
| 10 | `sedp` | `ht1%sedp` | kg P |
| 11 | `no3` | `ht1%no3` | kg N |
| 12 | `solp` | `ht1%solp` | kg P |
| 13 | `chla` | `ht1%chla` | kg |
| 14 | `nh3` | `ht1%nh3` | kg N |
| 15 | `no2` | `ht1%no2` | kg N |
| 16 | `cbod` | `ht1%cbod` | kg |
| 17 | `dox` | `ht1%dox` | kg |
| 18 | `san` | `ht1%san` | tons |
| 19 | `sil` | `ht1%sil` | tons |
| 20 | `cla` | `ht1%cla` | tons |
| 21 | `sag` | `ht1%sag` | tons |
| 22 | `lag` | `ht1%lag` | tons |
| 23 | `grv` | `ht1%grv` | tons |
| 24 | `null` | Numeric `ht1%temp` water-temperature component | deg C |

In the CSV files, `header_hyd` formats `hyd_hdr_units` with `'(*(G0.6,:","))'` ([`header_hyd.f90#L153`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_hyd.f90#L153)), preserving six empty comma-delimited fields before `m^3/s` (24 fields matching the 24 headings). In the TXT files, however, list-directed `write (unit,*) hyd_hdr_units` ([`header_hyd.f90#L147`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_hyd.f90#L147)) collapses the six leading blank identifier fields ([`hydrograph_module.f90#L903-L908`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L903-L908)) and emits only **18** whitespace-delimited unit tokens (`m^3/s` through `degc`), misaligning the TXT units row against the 24-column header and data rows. As elsewhere in this hydrograph family, `hyd_output%flo` is declared as water volume in `m^3` ([`hydrograph_module.f90#L32`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L32)) and the deposition writer performs no division by 86,400; the printed `m^3/s` label is therefore a mislabeled unit header.

## Which objects write rows

There are two active call sites. `command` calls `hyddep_output` after `hru_control` for full HRUs and after `ru_control` for routing units, and only when the current object has `rcv_tot > 0`. The analogous HRU-LTE call is commented out. One daily row is written for each qualifying processed HRU or routing unit, not one row for each incoming or outgoing connection. [Call sites](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L278-L292)

Unlike `hydin_output` and `hydout_output`, `hyddep_output` is called inside `command`'s object loop **outside** the `if (time%yrs > pco%nyskip)` gate ([`command.f90#L441`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L441)). Daily writing obeys the shared day-print window (`day_start`/`yrc_start`–`day_end`/`yrc_end`) and `int_day` interval ([`time_control.f90#L193-L207`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/time_control.f90#L193-L207)), and both printing and `hdep_m`/`hdep_y`/`hdep_a` accumulation run during `nyskip` warm-up years. Monthly values feed `hdep_y` only when `time%end_mo == 1`, yearly values feed `hdep_a` when `time%end_yr == 1`, and the average-annual record divides `hdep_a` by `time%yrs_prt` (which sums days only for `time%yrs > pco%nyskip`, [`time_control.f90#L146-L149`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/time_control.f90#L146-L149)); if `nyskip > 0`, `deposition_aa` therefore divides all-year totals by post-warmup years. The `hyd_output` operators preserve their flow-weighted temperature averaging and division behavior ([`hydrograph_module.f90#L1337-L1500`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L1337-L1500)).

A final partial month stays in `hdep_m` and is excluded from the yearly and average-annual values. [Period accumulation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hyddep_output.f90#L28-L69).

{% hint style="warning" %}
The source filename says “deposition,” but the written `ht1` is a shared work variable left by the object controller; the writer does not independently calculate or validate deposition. For a full HRU, `hru_control` first zeros `ht1` ([`hru_control.f90#L175`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_control.f90#L175)). Its surface-runon path ([`hru_control.f90#L273-L282`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_control.f90#L273-L282)) either lets `rls_routesurf` set only the deposited sediment component (`ht1%sed`, while the flow assignment `ht1%flo = inflrout` is commented out; [`rls_routesurf.f90#L52-L67`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/rls_routesurf.f90#L52-L67)) or, for the wetland path (`ires > 0`), replaces `ht1` with the incoming surface-plus-tile hydrograph. For a routing unit, `ru_control` repeatedly overwrites `ht1` while looping over elements and hydrograph types, accumulates the routing-unit total separately in `ru_d`, and leaves `ht1` as the final scaled loop payload ([`ru_control.f90#L84-L149`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_control.f90#L84-L149)). `hyddep_output` writes that residual `ht1`, not `ru_d`. Interpret these files as the source's controller-residual diagnostic, not as a guaranteed complete deposition budget.
{% endhint %}

The separate [Hydrographs overview](README.md) documents the per-connection `hydin_*` and `hydout_*` schemas and retains the `hydin_yr.csv` extra-value warning.

[Back to the Hydrographs index](README.md).
