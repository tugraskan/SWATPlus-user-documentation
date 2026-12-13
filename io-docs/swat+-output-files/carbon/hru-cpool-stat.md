# Legacy HRU soil carbon pools

Files `hru_cpool_stat.txt` and `hru_cpool_stat.csv` use the named `hru_cb` row in [print.prt](../../introduction-1/simulation-settings/print.prt/README.md). Set `carbon = 2` in [codes.bsn](../../introduction-1/basin-1/codes.bsn/README.md) and, on SWAT+ dev, [cbn\_diag\_int](../../introduction-1/carbon/carbon.bsn/cbn_diag_int.md) `= 1` in carbon.bsn to enable the diagnostics; the `hru_cb` letter no longer does. Enabled daily, monthly, or yearly periods use `y` for profile rows and `l` for layer and profile rows (enabling `a` alone opens an empty header-only file). Set `csvout` to `y` for the CSV copy. Daily, monthly, and yearly events share the file, and rows show values on the reporting date after skipped warm-up years (`nyskip`). [File opener](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/carbon_legacy_module.f90#L563-L574), [Reporting calls](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/command.f90#L545-L550), [Data writer](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/soil_nutcarb_write_historical.f90#L342-L375)

The 22 columns include carbon pools, live root mass, and `soil_water`. In a layer row, `soil_water` is the layer's total water fraction including water at wilting point. In a profile row, the writer weights each layer fraction by layer thickness and divides by total profile thickness, giving the profile's thickness-weighted mean water fraction (`mm/mm`). SWAT+ dev before `64fd2f7` (including `aa4179fe`) summed the fractions without thickness weighting, which gave `1/mm`. [Layer water calculation](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hru_control.f90#L499), [Profile water calculation](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/soil_nutcarb_write_historical.f90#L372-L379)

| Printed heading | Value | Unit |
| --- | --- | --- |
| `freq` | Reporting event (`day`, `mon`, or `year`) | — |
| `soil_lyr` | Soil layer number (`-1` for profile) | — |
| `soil_depth` | Integer depth to layer bottom (`-1` for profile) | mm |
| `jday` | Day of year | — |
| `mon` | Month | — |
| `day` | Day of month | — |
| `yr` | Calendar year | — |
| `unit` | HRU number | — |
| `gis_id` | HRU GIS identifier | — |
| `name` | HRU name | — |
| `residue_c` | Plant residue carbon | kg/ha |
| `structural_c` | Structural litter carbon | kg/ha |
| `metabolic_c` | Metabolic litter carbon | kg/ha |
| `hs_c` | Slow humus carbon | kg/ha |
| `hp_c` | Passive humus carbon | kg/ha |
| `microbrial_c` | Microbial biomass carbon | kg/ha |
| `lignin_c` | Lignin in structural litter carbon | kg/ha |
| `nonlignin_c` | Non-lignin structural litter carbon | kg/ha |
| `water_c` | Water-soluble pool carbon | kg/ha |
| `manure_c` | Manure pool carbon | kg/ha |
| `root_mass` | Live root biomass mass | kg/ha |
| `soil_water` | Layer water fraction, or thickness-weighted profile mean | mm/mm |

[Back to the hru_cb reports](output-files-generated-by-hru_cb.md).
