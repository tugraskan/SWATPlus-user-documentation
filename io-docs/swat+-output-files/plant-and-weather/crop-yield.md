---
description: Basin and HRU crop-yield summary reports (`basin_crop_yld_yr.txt`, `basin_crop_yld_aa.txt`, `crop_yld_yr.*`, `crop_yld_aa.*`).
---

# Crop Yield Reports

Crop-yield output is yearly or average annual rather than daily or monthly. The `crop_yld` control in [print.prt](../../introduction-1/simulation-settings/print.prt/README.md) uses `y` for yearly, `a` for average annual, `b` for both, and `n` for neither in the source declaration ([`basin_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_module.f90#L174)). Set `csvout = y` for the HRU CSV files. Both report types skip the initial `nyskip` warm-up years. This page describes SWAT+ dev `aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715`.

## Basin crop yield

`basin_crop_yld_yr.txt` and `basin_crop_yld_aa.txt` use the same six-column TXT layout with list-directed spacing and no separate units row (units are included in the header names):

| Field | Description | Unit |
| --- | --- | --- |
| `year` | Calendar year at the write | n/a |
| `plant_no` | Basin plant index | n/a |
| `plant_name` | Basin plant name | n/a |
| `harv_area(ha)` | Harvested area | ha |
| `yld(t)` | Harvested yield mass | t |
| `yld(t/ha)` | Yield divided by harvested area plus `1.e-6` | t/ha |

The yearly values accumulate harvest area and yield across HRUs for each basin plant after skipped years (`time%yrs > pco%nyskip`), including scheduled `harv`/`hvkl` operations and decision-table `harvest`/`harvest_kill` actions. Average annual accumulates those yearly values, divides area and yield by `time%yrs_prt`, and retains the total-yield/total-area ratio.

{% hint style="warning" %}
At this revision, [`header_yield.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_yield.f90#L21-L30) opens both `basin_crop_yld_yr.txt` and `basin_crop_yld_aa.txt` only when `sp_ob%hru > 0` and `crop_yld` is `y` or `b`, and [`time_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/time_control.f90#L296) uses the same `y`/`b` condition for the average-annual write. Setting `crop_yld = a` therefore does not create or write `basin_crop_yld_aa.txt`, and no basin crop-yield CSV opener exists. In addition, the decision-table `harvest` action in [`actions.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/actions.f90#L570-L572) adds an unpopulated local `yield` (`0.`) instead of `pl_yield%m` to `bsn_crop_yld%yield` while still adding `area_ha`, and `harvest_kill` `case ("tree")` is empty ([`actions.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/actions.f90#L666), [`mgt_sched.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/mgt_sched.f90#L286)).
{% endhint %}

[Basin header declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_module.f90#L426-L434), [Basin file creation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_yield.f90#L20-L30), [yearly and average-annual writes](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/time_control.f90#L279-L303)

## HRU crop yield

`crop_yld_yr.txt` and `crop_yld_aa.txt` write a title line followed by a two-line header (`--YIELD (kg/ha)--` group banner and column names) with no separate units row; the TXT layout describes ten scalar positions:

| Field | Description | Unit |
| --- | --- | --- |
| `jday` | Day of year at the write | n/a |
| `mon` | Month at the write | n/a |
| `day` | Day of month at the write | n/a |
| `yr` | Calendar year at the write (`year` in CSV header) | n/a |
| `unit` | HRU index | n/a |
| `PLANTNM` | Plant name (`plantnm` in CSV header) | n/a |
| `MASS` | Average harvested total mass per harvest event | kg/ha |
| `C` | Average harvested carbon mass per harvest event (omitted in CSV header) | kg C/ha |
| `N` | Average harvested organic nitrogen mass per harvest event (omitted in CSV header) | kg N/ha |
| `P` | Average harvested organic phosphorus mass per harvest event (omitted in CSV header) | kg P/ha |

At `time%end_sim == 1` (after skipped years, gated in [`command.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L441-L471)), the average-annual writer loops over every plant `1..pcom(j)%npl` in each full HRU, divides `pl_mass(j)%yield_tot(ipl)` by `harv_num` when positive (giving the mean per harvest event rather than per year, or `0.000` if unharvested), and writes its four `organic_mass` components (`m`, `c`, `n`, `p`) with the final simulation date.

{% hint style="warning" %}
`output_landscape_init` opens and prints the yearly HRU TXT/CSV headers (`crop_yld_yr.txt` / `.csv`) for `crop_yld = y` or `b` (even when `sp_ob%hru == 0`), but no data-row write to units `4010` or `4011` is present in the inspected source, leaving `crop_yld_yr` header-only. The average-annual files (`crop_yld_aa.txt` / `.csv`) open for `a` or `b` and write rows at simulation end; however, the CSV header has only 7 columns (`jday,mon,day,year,unit,plantnm,yield`) for 10 comma-separated data values (`m`, `c`, `n`, `p`). In addition, decision-table `harvest` actions in [`actions.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/actions.f90#L564-L567) increment `harv_num_yr` twice instead of `harv_num`, so yields from those actions remain unaveraged sums in `crop_yld_aa`.
{% endhint %}

For HRU-LTE yield diagnostics (`yield.out` and `yield.csv`, gated by `mgtout = y` rather than `crop_yld`), see [Debugging Outputs](../debugging-outputs.md).

[HRU file creation and headings](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_init.f90#L1252-L1282), [average-annual write](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_output.f90#L306-L320), [yield record fields](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/organic_mineral_mass_module.f90#L7-L12)

[Back to the Plant and Weather index](README.md).
