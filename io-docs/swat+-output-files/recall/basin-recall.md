---
description: Schema, TXT vs CSV alignment defect, and aggregation equations for basin_psc_*.{txt,csv} output files
---

# Basin Recall Sum

`basin_psc_day`, `basin_psc_mon`, `basin_psc_yr`, and `basin_psc_aa` each have TXT (`4500–4503`) and optional CSV (`4504–4507`) variants opened unconditionally by [`header_write.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_write.f90#L495-L556) and populated by [`basin_recall_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_recall_output.f90#L12-L63) only when `sp_ob%recall > 0` ([`command.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L642)). When `sp_ob%recall == 0`, these files remain header-only. Every data row writes 23 values: `jday`, `mon`, `day`, `yr`, basin `name`, and the 18 hydrograph components from [flo](flo.md) through numeric [null](null.md). There is no `type` data value.

| Position | Field | Meaning | Unit |
| ---: | --- | --- | --- |
| 1–4 | `jday`, `mon`, `day`, `yr` | Reporting date | n/a |
| 5 | `name` | Basin name (`bsn%name`) | n/a |
| 6–23 | `flo` … `null` | Summed 18-value hydrograph payload | See linked field pages |

## Spatial summation and period equations

The daily basin record sums all recall objects rather than averaging them ([`basin_recall_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_recall_output.f90#L12-L16)):

$$X_{\text{bsn}, d} = \sum_{i=1}^{N_{\text{rec}}} X_{i, d}$$

where $X_{\text{bsn}, d}$ is the basin daily water volume (`m3`) or constituent mass (`tons` or `kg`), $N_{\text{rec}}$ is `sp_ob%recall` (number of recall objects), and $X_{i, d}$ is `rec_d(irec)` for object $i$. Water temperature (`temp`, printed under `null`) is aggregated across objects using water-volume weighting via [`hydout_add`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L1358-L1362).

Because the basin writer sums `rec_d(irec)`, it includes repeated daily copies from monthly and yearly inputs, signed volumes from negative-flow diversions, and unadjusted channel nutrient columns ([input mapping](individual-recall.md#how-recall-inputs-become-daily-output)). After `nyskip` warm-up years, monthly sums transfer into yearly accumulators only at `time%end_mo == 1`, so a final partial month is omitted from `_mon`, `_yr`, and `_aa` ([`basin_recall_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_recall_output.f90#L30-L63)). At `time%end_sim == 1`, average-annual volume and masses divide by `time%yrs_prt` while temperature remains unchanged:

$$X_{\text{bsn, aa}} = \frac{1}{Y_{\text{prt}}} \sum_{y} X_{\text{bsn}, y}$$

where $X_{\text{bsn, aa}}$ is the average-annual basin water volume (`m3/yr`) or constituent mass (`tons/yr` or `kg/yr`), $X_{\text{bsn}, y}$ is each full-month-accumulated yearly basin sum, and $Y_{\text{prt}}$ is `time%yrs_prt` (`yr`; see [Individual Recall equations](individual-recall.md#period-accumulation-and-equations)).

## TXT vs. CSV header and column-shift defect

{% hint style="warning" %}
**24-entry header/units vs. 23-value data rows:** [`header_write.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_write.f90#L499-L552) writes the 6-entry `rec_hdr_time` (whose sixth field is blank `"      "` in [`hydrograph_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L973-L981)) plus the 18-entry `hyd_hdr`, and the 24-entry `hyd_hdr_units` (`m^3/s` for `flo`, `degc` for `null`), in both TXT and CSV. However, [`basin_recall_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_recall_output.f90#L23-L61) omits column 6 and writes only 23 data values. In CSV files, data columns 6–23 therefore shift one column left:
{% endhint %}

| Header column (`basin_psc_*.csv`) | Data position | Value written | Printed unit (`hyd_hdr_units`) | Actual unit |
| --- | ---: | --- | --- | --- |
| `jday`, `mon`, `day`, `yr`, `name` | 1–5 | `time%day`, `time%mo`, `time%day_mo`, `time%yrc`, `bsn%name` | *(blank)* | n/a |
| *(blank 6th heading)* | 6 | `brec_*%flo` | *(blank)* | m3 |
| `flo` | 7 | `brec_*%sed` | `m^3/s` | tons |
| `sed` … `lag` | 8–22 | `orgn` … `sag` | `tons` / `kgN` / `kgP` / `kg` | kg N / kg P / kg / tons |
| `grv` | 23 | `brec_*%temp` | `tons` | deg C |
| `null` | — | *(no 24th value written)* | `degc` | — |

[Back to the Recall index](README.md).
