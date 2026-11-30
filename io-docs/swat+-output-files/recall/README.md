---
description: Overview of SWAT+ Recall and Basin Point-Source output files, print.prt controls, and known layout/unit defects
---

# Recall

Recall outputs report water, sediment, organic/inorganic nutrients, dissolved oxygen, and water temperature introduced or diverted by `recall` point-source/inlet objects. Individual objects write `recall_{day,mon,yr,aa}.{txt,csv}`, and watershed sums write `basin_psc_{day,mon,yr,aa}.{txt,csv}`.

## How to produce these files

In [`print.prt`](../../introduction-1/simulation-settings/print.prt/README.md):

- **Named rows (`use_obj_labels = y`, or any value other than `n`):** Set daily (`d`), monthly (`m`), yearly (`y`), and average-annual (`a`) flags to `y` on the `recall` row (`pco%recall`) and `basin_psc` row (`pco%recall_bsn`) ([`basin_print_codes_read.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_print_codes_read.f90#L239-L246), [`recall` case](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_print_codes_read.f90#L569-L576)).
- **Positional rows (`use_obj_labels = n`):** `basin_psc` is read at object row 9 (`#L66`) and `recall` at object row 29 (`#L128`) ([positional reader](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_print_codes_read.f90#L49-L129)).
- **CSV output (`csvout = y`):** Opens `.csv` companions alongside each enabled `.txt` file.
- **Dormant `region_psc` row:** [`basin_print_codes_read.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_print_codes_read.f90#L303-L310) reads `region_psc` (`pco%recall_reg`) and [`rec_read_elements.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/rec_read_elements.f90#L30-L77) allocates regional recall arrays, but the regional writer call is commented out in [`command.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L648), so `region_psc` produces no output files.

| File family | Units | `print.prt` row | `files_out.out` tag | Schema |
| --- | --- | --- | --- | --- |
| `recall_{day,mon,yr,aa}.{txt,csv}` | `4600–4607` | `recall` (`csvout` for CSV) | `RECALL` (`RECALL_AA` for `recall_aa.txt`) | [Individual recall objects](individual-recall.md) |
| `basin_psc_{day,mon,yr,aa}.{txt,csv}` | `4500–4507` | `basin_psc` (`csvout` for CSV) | `BASIN_RECALL` (`BASIN_RECALL_AA` for `_aa`) | [Basin recall sum](basin-recall.md) |

## Timing, gating, and period aggregation

- **File creation vs. data writes:** [`header_write.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_write.f90#L182-L243) and [the basin opener](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_write.f90#L495-L556) open these files whenever their `print.prt` flags are `"y"`, even if `object.cnt` has zero recall objects (`sp_ob%recall == 0`). Data writers run only when `sp_ob%recall > 0` ([`command.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L622-L642)), so with zero recall objects `basin_psc_*` files remain header-only.
- **Warm-up (`nyskip`) and daily window (`day_print` / `int_day`):** Output accumulation and printing begin only when `time%yrs > pco%nyskip` ([`command.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L441)). Daily rows print only when `pco%day_print == "y"` and `pco%int_day_cur == pco%int_day` (`day_start`–`day_end`, `yrc_start`–`yrc_end`, `int_day`, defaulted in [`basin_print_codes_read.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_print_codes_read.f90#L777-L782) and updated in [`time_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/time_control.f90#L193-L207)); monthly accumulation still runs on unprinted days after `nyskip`.
- **Month-end, year-end, and `_aa` divisor:** Monthly totals transfer into yearly accumulators only when `time%end_mo == 1` ([`time_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/time_control.f90#L180-L182)), so a final partial month is omitted from `_mon`, `_yr`, and `_aa`. At `time%end_sim == 1`, `_aa` divides accumulated volume and mass components by `time%yrs_prt` (`time%days_prt / (365. + float(time%num_leap) / float(time%nbyr - pco%nyskip))` per [`time_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/time_control.f90#L146-L189)); temperature (`null`) is combined by volume weighting and left unchanged by year division.

{% hint style="warning" %}
**Known defects in SWAT+ `dev` (`aa4179fe`):**
1. **Unit-number collision with `hru_soil_snap_*` (confirmed by run):** [`output_landscape_init.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_init.f90#L378-L386) opens `hru_soil_snap_{day,mon,yr,tot}.{txt,csv}` on units `4598–4605` before [`header_write.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_write.f90#L183-L241) opens `recall_{day,mon,yr,aa}.{txt,csv}` on units `4600–4607` ([`proc_open.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/proc_open.f90#L11-L29)). When both `recall` and `hru_cb_snap` are enabled, Fortran rebinds units `4600–4605` to the `recall_*` files, writing 91-column HRU soil snapshot rows (`cb_soil_snap_period` / `cb_soil_snap_emit` in [`soil_nutcarb_write.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/soil_nutcarb_write.f90#L648-L735)) into `recall_day.{txt,csv}`, `recall_mon.{txt,csv}`, `recall_yr.txt`, and `recall_aa.txt` even when `sp_ob%recall == 0`.
2. **Individual CSV shifts:** `recall_{day,mon,yr,aa}.csv` write an 18-entry units row (`hyd_hdr_units3`) without six blank identifier placeholders under a 24-column header, and `recall_aa.csv` omits `time%yrc` from its data write ([`recall_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/recall_output.f90#L60)), leaving 23 values under 24 headings.
3. **Basin header/data mismatch:** `basin_psc_*` headers and units rows contain 24 entries (including an empty sixth entry from `rec_hdr_time`), whereas data rows write 23 values (omitting column 6), shifting CSV data columns 6–23 one column left.
4. **Flow units label:** TXT headers and basin CSV headers print `m^3/s` in the units row (`hyd_hdr_units`), although `hyd_output%flo` stores and prints water volume in `m^3`.
{% endhint %}

The two families share the 18 hydrograph components (`flo` through numeric `null`) but differ in identifier count and CSV alignment. See [Individual Recall Objects](individual-recall.md) and [Basin Recall Sum](basin-recall.md), or return to the [Output Family Index](../output-family-index.md).
