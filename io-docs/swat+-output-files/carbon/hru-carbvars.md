# HRU decomposition controls

Files `hru_carbvars.txt` and `hru_carbvars.csv` contain 24 columns. See [how to enable the reports](output-files-generated-by-hru_cb_vars.md). [Header](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/carbon_legacy_module.f90#L284-L310), [Writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/soil_carbvar_write_historical.f90#L47-L61)

The decomposition routine copies nitrate and ammonium from the layer's mineral nitrogen pool when it calculates the respiration diagnostic, and the writer also emits the layer's mixing fraction. On layer-days with soil temperature $\le 0$ °C or water storage $\le 0$ mm, `cbn_zhang2` resets `sut`, `till_eff`, `cdg`, `ox`, `cs`, `no3`, `nh4`, and `co2_resp` to `0`, while `tillagef`, `cons_bmix`, `tillagef_biomix`, `tillagef_tillmix`, `soil_temp`, and `emix` keep their soil-layer values. [Cold/dry reset](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cbn_zhang2.f90#L292-L334), [Nitrogen and respiration assignments](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cbn_zhang2.f90#L1002-L1007), [Mixing fraction](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/organic_mineral_mass_module.f90#L96)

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
| `sut` | Soil water factor | — |
| `tillagef` | Combined tillage and biomixing factor | — |
| `cons_bmix` | Biomixing coefficient stored in the layer | — |
| `tillagef_biomix` | Biomixing component of the tillage factor | — |
| `tillagef_tillmix` | Tillage component of the tillage factor | — |
| `till_eff` | Tillage effect factor | — |
| `cdg` | Soil temperature factor | — |
| `ox` | Soil oxygen factor | — |
| `cs` | Combined decomposition control factor | — |
| `no3` | Stored nitrate diagnostic | kg/ha |
| `nh4` | Stored ammonium diagnostic | kg/ha |
| `co2_resp` | Respired carbon | kg C/ha |
| `soil_temp` | Soil temperature | °C |
| `emix` | Fraction of the layer mixed by tillage or biomixing | — |

[Back to the hru_cb_vars reports](output-files-generated-by-hru_cb_vars.md).
