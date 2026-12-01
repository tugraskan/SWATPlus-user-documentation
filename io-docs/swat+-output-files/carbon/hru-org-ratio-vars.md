# HRU organic pool nitrogen-to-carbon ratios

Files `hru_org_ratio_vars.txt` and `hru_org_ratio_vars.csv` contain 13 columns. See [how to enable the reports](output-files-generated-by-hru_cb_vars.md). [Header](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/carbon_legacy_module.f90#L332-L347), [Writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/soil_carbvar_write_historical.f90#L75-L83)

The three ratios follow the ten identifying columns. On layer-days with soil temperature $\le 0$ °C or water storage $\le 0$ mm, `cbn_zhang2` resets all three ratios to `0`. Note also that for `k = 1`, when `rsdn_pct > 2.`, the unchained `else` branch immediately overwrites `ncbm` from `0.1` to `0.05`. [Data type order](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/carbon_module.f90#L136-L141), [Ratio calculations and cold/dry reset](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cbn_zhang2.f90#L304-L334), [Surface-layer N:C branches](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cbn_zhang2.f90#L463-L477)

| Field | Description | Unit |
| --- | --- | --- |
| `freq` | Reporting event (`day`, `mon`, or `year`) | — |
| `soil_lyr` | Soil layer number | — |
| `soil_depth` | Integer depth to the bottom of the layer | mm |
| `jday` | Day of year | — |
| `mon` | Month | — |
| `day` | Day of month | — |
| `yr` | Calendar year | — |
| `unit` | HRU number | — |
| `gis_id` | HRU GIS identifier | — |
| `name` | HRU name | — |
| `ncbm` | Microbial biomass nitrogen-to-carbon ratio | kg N/kg C |
| `nchp` | Passive humus nitrogen-to-carbon ratio | kg N/kg C |
| `nchs` | Slow humus nitrogen-to-carbon ratio | kg N/kg C |

[Back to the hru_cb_vars reports](output-files-generated-by-hru_cb_vars.md).
