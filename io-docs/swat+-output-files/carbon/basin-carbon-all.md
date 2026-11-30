# Legacy Basin Carbon Summary (`basin_carbon_all.txt`)

`basin_carbon_all.txt` is opened on unit `8366` whenever any daily, monthly, yearly, or average-annual column of the legacy `hru_cb` row in [print.prt](../../introduction-1/simulation-settings/print.prt/README.md) is not `n` (regardless of `carbon` in [codes.bsn](../../introduction-1/basin-1/codes.bsn/README.md) or `cbn_diag_int` in `carbon.bsn`). It runs only in TXT format (no CSV variant), and rows are written on daily, monthly, and yearly `hru_cb` reporting events (`y` or `l`); there is no average-annual call. [File opener](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/carbon_legacy_module.f90#L636-L646), [Reporting calls](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L543-L548)

{% hint style="warning" %}
`carbon_legacy_open` writes the title, header, and units lines to `basin_carbon_all.txt` **only** when `hru_nb` average-annual (`pco%nb_hru%a`) is set to `y` in `print.prt`; otherwise the file contains only data rows. In addition, the data line writes 6 space-separated fields (inserting `' basin '`) under 5 header columns, and basin aggregation weights HRUs using `lsu_elem(iihru)%bsn_frac` (indexed by `obtypno`) instead of `lsu_elem(j)%bsn_frac`, which mis-weights HRUs unless `lsu_elem` rows map 1:1 to HRU numbers. [Header definition](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/carbon_legacy_module.f90#L435-L453), [Header gate](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/carbon_legacy_module.f90#L640-L644), [Basin summation and row write](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/soil_nutcarb_write_historical.f90#L382-L405)
{% endhint %}

## Data fields

| Header column | Data position | Value written | Unit |
| --- | --- | --- | --- |
| `jday` | 1 | Day of year (`time%day`) | — |
| `yr` | 2 | Calendar year (`time%yrc`) | — |
| *(no column heading)* | 3 | Literal label `' basin '` | — |
| `org_soilc` | 4 | Basin-weighted `soil1%tot_org%c` | kg/ha |
| `org_plc` | 5 | Basin-weighted `pl_mass%tot_com%c` | kg/ha |
| `org_resc` | 6 | Basin-weighted soil residue + aboveground residue C | kg/ha |

No modern equivalent file is created in SWAT+ dev (`aa4179fe`), because the modern writers leave basin aggregation to be reconstructed from HRU-level outputs ([`soil_nutcarb_write.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/soil_nutcarb_write.f90#L268), [`output_landscape_init.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_init.f90#L426)).

[Back to the hru\_cb reports](output-files-generated-by-hru_cb.md).
