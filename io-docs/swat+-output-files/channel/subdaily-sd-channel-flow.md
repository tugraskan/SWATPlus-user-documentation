# Subdaily SD Channel Flow

`channel_sd_subday.txt` uses a nine-column data schema (`sdch_hdr_subday`), while its opener and CSV counterpart have active header, unit-collision, and gating defects in SWAT+ dev (`aa4179fe`).

| Field | Description | Unit |
| --- | --- | --- |
| jday | Day of year | n/a |
| mon | Month | n/a |
| day | Day of month | n/a |
| yr | Calendar year | n/a |
| unit | Sequential SWAT-DEG channel index (`ichan`) | n/a |
| gis_id | Object ID in GIS | n/a |
| tstep | Within-day time-step index (`1..time%step`) | n/a |
| name | Channel object name | n/a |
| flo_out | Outflow volume over this subdaily time step (`ob(iob)%hyd_flo(1,ii)`) | m3 per time step (labeled `m^3/s`) |

## `print.prt` gating, units, and CSV defects

- **Opener vs writer gating:** [`header_sd_channel`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_sd_channel.f90#L11-L27) opens `channel_sd_subday.txt` (unit `2508`) and, if `csvout = y`, `channel_sd_subday.csv` (unit `4814`) only when `sp_ob%chandeg > 0`, `pco%sd_chan%d == "y"`, and `time%step > 1`. However, [`sd_channel_output`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_output.f90#L23-L28) runs after `time%yrs > pco%nyskip` whenever `pco%day_print == "y"`, `time%step > 1`, and `pco%int_day_cur == pco%int_day` **without checking `pco%sd_chan%d == "y"`**, so disabling daily `channel_sd` on a subdaily run writes data rows to unopened unit `2508` (`fort.2508`).
- **Volume vs rate unit:** [`sd_channel_output`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_output.f90#L25-L26) prints `ob(iob)%hyd_flo(1,ii)`, which [`ch_rtmusk`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ch_rtmusk.f90#L167) accumulates as subdaily outflow volume `outflo` in **m3 per time step** rather than `m^3/s` as labeled in [`sdch_hdr_subday`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_module.f90#L603-L614) and [`sdch_header_units_sub`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_module.f90#L616-L627).
- **TXT vs CSV mismatch and unit `4814` collision:** [`sdch_hdr_units_sub`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_module.f90#L627) is declared with the 33-field morphology type `sdch_header_units` instead of `sdch_header_units_sub`, so `channel_sd_subday.txt` prints 26 morphology unit tokens under the 9-column header. `channel_sd_subday.csv` writes the 33-column morphology header `sdch_hdr` and `sdch_hdr_units_sub`, has **no data-row write** in `sd_channel_output`, and shares unit `4814` with [`sd_chanbud_yr.csv`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_sd_channel.f90#L254-L260), so enabling both daily and yearly `channel_sd` CSV outputs causes `sd_chanbud_yr.csv` to overwrite unit `4814`.

[Back to the Channel index](README.md).
