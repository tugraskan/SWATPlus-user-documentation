---
description: "End-of-simulation flow duration curve and flashiness summary (`flow_duration_curve.out`)"
---

# Flow Duration Curve

`flow_duration_curve.out` summarizes daily outflow statistics, exceedance quantiles, and a flashiness metric for each SWAT-DEG channel (`chandeg`) at the end of a simulation. At source revision `aa4179fe`, each reported exceedance value (`p.1`–`p99`) is the median of the corresponding annual ranked values, whereas `mean` is an equal-weight average across simulated years and `max`/`min` are simulation-wide extremes.

## Output File and `print.prt` Gating

Set `fdcout` to `y` (default `"n"`) as the fourth value on the `crop_yld mgtout hydcon fdcout` line in [`print.prt`](../../introduction-1/simulation-settings/print.prt/README.md) ([`basin_print_codes_read.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_print_codes_read.f90#L40-L43), [`basin_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_module.f90#L177)):

- **Fixed-line parsing (`use_obj_labels` independent):** Because `fdcout` is read in the fixed header block of `print.prt` before object rows, `use_obj_labels` does not affect it. Although [`basin_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_module.f90#L177) carries a stale `NOT ACTIVE` comment, `fdcout == "y"` is active in both initialization and daily command execution.
- **File creation and `files_out.out`:** During initialization, [`proc_open.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/proc_open.f90#L29) calls [`header_write.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_write.f90#L15-L20), which opens `flow_duration_curve.out` on unit `6000` (`recl = 800`, via [`open_output_file`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_path_module.f90#L146-L166)), writes the title line (`bsn%name, prog`) and the 34-column heading line `fdc_hdr` ([`hydrograph_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L991-L1027)), and logs `FDC flow_duration_curve.out` to `files_out.out` (unit `9000`). Opening occurs whenever `pco%fdcout == "y"`, even if `sp_ob%chandeg == 0` (yielding a header-only file).
- **TXT-only output (`csvout` ignored):** Neither [`header_write.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_write.f90#L15-L20) nor [`flow_dur_curve.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/flow_dur_curve.f90#L145-L146) checks `pco%csvout`. Enabling `csvout = y` does **not** create a `.csv` counterpart. The file contains a simulation identification line, 34 space-separated headings (including `p.1` and `p.5`), no units row, and 34 list-directed data values per `chandeg` object written once at simulation end (`time%end_sim == 1`).
- **Warm-up (`nyskip`) and daily window independence:** Inside the command loop ([`command.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L413-L419)), `flow_dur_curve` and the `flash_idx` accumulator run for every `chandeg` object (`ob(icmd)%typ == "chandeg"`) **before** the `time%yrs > pco%nyskip` output guard ([`command.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L441)). Collection therefore starts on day 1 of year 1, includes all `nyskip` warm-up years, and ignores `pco%day_print`, `pco%int_day`, and `print.prt` daily date bounds. Standard `chan` objects (`channel.con`) are not included.

## Output Fields

| Field | Description | Unit |
| --- | --- | --- |
| [ob_typ](ob_typ.md) | Object type (`chandeg`) | n/a |
| [props](props.md) | Channel property index from `chandeg.con` | n/a |
| [area_ha](area_ha.md) | Object area from `chandeg.con` | ha |
| [flash_idx](flash_idx.md) | Ratio of summed signed daily flow differences to summed daily flow before the final day | n/a |
| [mean](mean.md) | Equal-weight mean of annual means computed with an `N + 1` divisor | m3/s |
| [max](max.md) | Simulation-wide maximum daily outflow | m3/s |
| [p.1](p-dot-1.md) | Flow at nominal .1% exceedance, median of annual curves | m3/s |
| [p.5](p-dot-5.md) | Flow at nominal .5% exceedance, median of annual curves | m3/s |
| [p1](p1.md) | Flow at nominal 1% exceedance, median of annual curves | m3/s |
| [p2](p2.md) | Flow at nominal 2% exceedance, median of annual curves | m3/s |
| [p3](p3.md) | Flow at nominal 3% exceedance, median of annual curves | m3/s |
| [p5](p5.md) | Flow at nominal 5% exceedance, median of annual curves | m3/s |
| [p10](p10.md) | Flow at nominal 10% exceedance, median of annual curves | m3/s |
| [p15](p15.md) | Flow at nominal 15% exceedance, median of annual curves | m3/s |
| [p20](p20.md) | Flow at nominal 20% exceedance, median of annual curves | m3/s |
| [p25](p25.md) | Flow at nominal 25% exceedance, median of annual curves | m3/s |
| [p30](p30.md) | Flow at nominal 30% exceedance, median of annual curves | m3/s |
| [p35](p35.md) | Flow at nominal 35% exceedance, median of annual curves | m3/s |
| [p40](p40.md) | Flow at nominal 40% exceedance, median of annual curves | m3/s |
| [p45](p45.md) | Flow at nominal 45% exceedance, median of annual curves | m3/s |
| [p50](p50.md) | Flow at nominal 50% exceedance, median of annual curves | m3/s |
| [p55](p55.md) | Flow at nominal 55% exceedance, median of annual curves | m3/s |
| [p60](p60.md) | Flow at nominal 60% exceedance, median of annual curves | m3/s |
| [p65](p65.md) | Flow at nominal 65% exceedance, median of annual curves | m3/s |
| [p70](p70.md) | Flow at nominal 70% exceedance, median of annual curves | m3/s |
| [p75](p75.md) | Flow at nominal 75% exceedance, median of annual curves | m3/s |
| [p80](p80.md) | Flow at nominal 80% exceedance, median of annual curves | m3/s |
| [p85](p85.md) | Flow at nominal 85% exceedance, median of annual curves | m3/s |
| [p90](p90.md) | Flow at nominal 90% exceedance, median of annual curves | m3/s |
| [p95](p95.md) | Flow at nominal 95% exceedance, median of annual curves | m3/s |
| [p97](p97.md) | Flow at nominal 97% exceedance, median of annual curves | m3/s |
| [p98](p98.md) | Flow at nominal 98% exceedance, median of annual curves | m3/s |
| [p99](p99.md) | Flow at nominal 99% exceedance, median of annual curves | m3/s |
| [min](min.md) | Simulation-wide minimum daily outflow | m3/s |

## How Values Are Computed and Aggregated

For each `chandeg` object, `flow_dur_curve` takes the daily total outflow volume `ob(icmd)%hd(1)%flo` ($\text{m}^3/\text{d}$) after channel routing in [`sd_channel_control3.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_control3.f90#L338) or the near-zero-length pass-through path (`chl <= 1.e-3`, [`command.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L377-L408)). At simulation end (`time%end_sim == 1`), flow statistics are divided by `86400.` to convert from $\text{m}^3/\text{d}$ to $\text{m}^3/\text{s}$ ([`flow_dur_curve.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/flow_dur_curve.f90#L134-L138)):

$$
Q_{\text{mean}} = \frac{1}{86400 \, N_{\text{byr}}} \sum_{y=1}^{N_{\text{byr}}} \left( \frac{1}{D_{y} + 1} \sum_{d=1}^{D_{y}} V_{y,d} \right)
$$

where $Q_{\text{mean}}$ is the printed `mean` ($\text{m}^3/\text{s}$), $N_{\text{byr}}$ is `time%nbyr` (total simulated years), $D_{y}$ is the ending Julian day `time%day` of year $y$ (the post-loop Fortran counter `iday` equals `time%day + 1`, producing an `N + 1` divisor), and $V_{y,d}$ is daily outflow volume `ob(icmd)%hd(1)%flo` ($\text{m}^3/\text{d}$). Across all simulated years, `max` is $\max_{y} Q_{\text{max},y} / 86400$ and `min` is $\min(10^{10}, \min_{y} Q_{\text{min},y}) / 86400$ ([`flow_dur_curve.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/flow_dur_curve.f90#L62-L65), [#L108-L109](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/flow_dur_curve.f90#L108-L109)).

For `flash_idx`, [`command.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L413-L419) updates the accumulators after calling `flow_dur_curve`, and [`flow_dur_curve.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/flow_dur_curve.f90#L140-L143) computes:

$$
I_{\text{flash}} = \frac{\sum_{i=1}^{N-1} (V_{i} - V_{i-1})}{\sum_{i=1}^{N-1} V_{i}} = \frac{V_{N-1}}{\sum_{i=1}^{N-1} V_{i}} \quad \text{when } \sum_{i=1}^{N-1} V_{i} > 10^{-6}\text{ m}^3
$$

where $I_{\text{flash}}$ is `ob(icmd)%flash_idx%index` (dimensionless), $N$ is the total number of simulated days, $V_{i}$ is daily outflow volume on day $i$ ($\text{m}^3/\text{d}$), and $V_{0} = 0$. When the denominator does not exceed $10^{-6}\text{ m}^3$, `flash_idx` remains `0.`.

## Partial years and fixed ranks

The final simulated day enters the annual ranking before the end-of-run summary is written, even when that day falls midmonth or midyear (`time%end_yr == 1` and `time%end_sim == 1` on `time%day == time%day_end_yr` in `time%yrs == time%nbyr`). In each year, flows are ranked from highest to lowest and sampled at the same 27 fixed day positions (`fdc_days`, `1..361`). At simulation end, the writer takes the median across all `time%nbyr` years for each position (averaging the two middle values when `time%nbyr` is even) and divides by `86400.`. [Calendar bounds](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/time_control.f90#L133-L143) · [Year and simulation end](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/time_control.f90#L177-L190) · [Daily insertion and annual ranking](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/flow_dur_curve.f90#L20-L69) · [Across-year median](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/flow_dur_curve.f90#L74-L132)

For a 100-day final year starting January 1, `p25` still takes the 91st-highest daily flow and `p50` still requests rank 182. Any rank beyond `time%day` keeps its initial `0.` and enters the across-year median (for example, in a two-year run with a first-year `p50` of 20 m³/s and a 100-day final year, the reported `p50` is 10 m³/s). If year 1 starts after January 1 (`time%day_start > 1`), `npts = time%day - 1` exceeds the populated list length while `fdc%mfe` and `fdc%mle` start at unpopulated slot `1`, so list insertion and the `do iday = 1, time%day` rank loop can traverse past the tail into out-of-bounds index `0` (`fdc_ll(0)`) and sum unpopulated `fdc_ll(1:day_start-1)` zeros into `mean`. [Rank constants and zero default](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L298-L309) · [Annual ranking and list traversal](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/flow_dur_curve.f90#L20-L69)

{% hint style="warning" %}
**Known defects in SWAT+ `dev` (`aa4179fe`, `source reading`):**
1. **`mean` `N + 1` divisor and equal partial-year weight:** [`flow_dur_curve.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/flow_dur_curve.f90#L58-L61) divides the annual sum of `time%day` days by the post-loop counter `iday = time%day + 1`, and [`flow_dur_curve.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/flow_dur_curve.f90#L105-L111) weights every year (including a partial final year) equally by `1 / time%nbyr`.
2. **`flash_idx` signed telescoping sum and omitted final day:** [`command.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L413-L419) sums signed `flo - q_prev` without `abs(...)`, so rises and falls cancel back to the last included day's outflow (apart from floating-point rounding), and calls `flow_dur_curve` before updating the accumulator, excluding day $N$ from both sums.
3. **Partial-year zero quantiles and `day_start > 1` indexing:** Unreached `fdc_days` ranks remain `0.` in partial years (< 361 days), and starting year 1 after January 1 traverses past the populated linked list into `fdc_ll(0)`.
{% endhint %}
