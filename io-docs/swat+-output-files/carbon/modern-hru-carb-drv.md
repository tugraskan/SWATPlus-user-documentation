# Modern HRU decomposition drivers by layer

Set `carbon = 2` in [codes.bsn](../../introduction-1/basin-1/codes.bsn/README.md). Set the desired columns of the named `hru_cb_drv` row in [print.prt](../../introduction-1/simulation-settings/print.prt/README.md) to `y`. The files use the `hru_carb_drv` stem with `_day`, `_mon`, `_yr`, or `_aa` and a `.txt` extension. Set `csvout` to `y` for CSV copies. The writer runs once per reporting event after skipped warm-up years (`nyskip`), emitting one row per full HRU; daily output does not check `day_print` or `int_day`. Monthly and yearly files use the last simulated day of the period, and `_aa` is an end-of-simulation snapshot. [Openers](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_init.f90#L409-L412), [Reporting calls](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L521-L526)

## Column order

Each row has `7 + 15 × N` columns. The first seven headings are `jday`, `mon`, `day`, `yr`, `unit`, `gis_id`, and `name`. Each block below contains `N` columns. By default, `N` is the largest soil layer count across full HRUs. Set another count in [carbon_layers.prt](../../introduction-1/simulation-settings/carbon_layers.prt/README.md). The writer fills missing layers with `-99` and leaves out layers beyond `N`. There is no separate units row. [Header and layer padding](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/carbon_module.f90#L577), [Default layer count](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_init.f90#L26-L32)

| Block | Value | Unit |
| --- | --- | --- |
| `depth_lyr1` … `depth_lyrN` | Depth to the bottom of each layer | mm |
| `sut_lyr1` … `sut_lyrN` | Soil water factor | — |
| `tillagef_lyr1` … `tillagef_lyrN` | Combined tillage and biomixing factor | — |
| `cons_bmix_lyr1` … `cons_bmix_lyrN` | Biomixing coefficient stored in the layer | — |
| `tillagef_biomix_lyr1` … `tillagef_biomix_lyrN` | Biomixing component of the tillage factor | — |
| `tillagef_tillmix_lyr1` … `tillagef_tillmix_lyrN` | Tillage component of the tillage factor | — |
| `till_eff_lyr1` … `till_eff_lyrN` | Tillage effect factor | — |
| `cdg_lyr1` … `cdg_lyrN` | Soil temperature factor | — |
| `ox_lyr1` … `ox_lyrN` | Soil oxygen factor | — |
| `cs_lyr1` … `cs_lyrN` | Combined decomposition control factor | — |
| `no3_lyr1` … `no3_lyrN` | Stored nitrate diagnostic | kg/ha |
| `nh4_lyr1` … `nh4_lyrN` | Stored ammonium diagnostic | kg/ha |
| `co2_resp_lyr1` … `co2_resp_lyrN` | Respired carbon | kg C/ha |
| `soil_temp_lyr1` … `soil_temp_lyrN` | Soil temperature | °C |
| `emix_lyr1` … `emix_lyrN` | Fraction of the layer mixed by tillage or biomixing | — |

The driver fields include the nitrate and ammonium diagnostics stored by the decomposition routine, respired carbon, and the layer's mixing fraction. When a soil layer has temperature $\le 0$ °C or water storage $\le 0$ mm, `cbn_zhang2` resets `sut`, `till_eff`, `cdg`, `ox`, `cs`, `no3`, `nh4`, and `co2_resp` to `0`, while `tillagef`, `cons_bmix`, `tillagef_biomix`, `tillagef_tillmix`, `soil_temp`, and `emix` keep the values stored on the soil layer. [Cold/dry reset](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cbn_zhang2.f90#L292-L334), [Diagnostic assignments](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cbn_zhang2.f90#L1002-L1007), [Driver blocks](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/soil_carbvar_write.f90#L89-L122)

[Back to Modern Carbon and Nitrogen Outputs](modern-carbon-nitrogen.md).
