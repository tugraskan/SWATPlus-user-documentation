# Legacy HRU soil nitrogen and phosphorus pools

Files `hru_n_p_pool_stat.txt` and `hru_n_p_pool_stat.csv` use the named `hru_cb` row in [print.prt](../../introduction-1/simulation-settings/print.prt/README.md) (opened for both `carbon = 0` and `carbon = 2` in [codes.bsn](../../introduction-1/basin-1/codes.bsn/README.md), without requiring `cbn_diag_int = 1`). Set `y` for profile rows (`soil_lyr = -1`) or lowercase `l` for layer and profile rows (`d`, `m`, or `y` only; `a` alone does not open the file). Set `csvout` to `y` for the CSV copy. Daily, monthly, and yearly events share the file, and rows show values on the reporting date after skipped warm-up years (`nyskip`). [File opener](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/carbon_legacy_module.f90#L492-L503), [Reporting calls](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L543-L548), [Data writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/soil_nutcarb_write_historical.f90#L269-L305)

The 32 columns contain a nitrogen block followed by a phosphorus block. Each total adds residue, structural litter, metabolic litter, slow humus, passive humus, microbial biomass, water-soluble material, and manure. The lignin and non-lignin columns describe parts of structural litter. The totals use the structural litter pool once. [Layer and profile totals](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/soil_nutcarb_write_historical.f90#L270-L298)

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
| `tot_pool_n` | Total organic pool nitrogen | kg/ha |
| `residue_n` | Plant residue nitrogen | kg/ha |
| `structural_n` | Structural litter nitrogen | kg/ha |
| `metabolic_n` | Metabolic litter nitrogen | kg/ha |
| `hs_n` | Slow humus nitrogen | kg/ha |
| `hp_n` | Passive humus nitrogen | kg/ha |
| `microbial_n` | Microbial biomass nitrogen | kg/ha |
| `lignin_n` | Lignin in structural litter nitrogen | kg/ha |
| `nonlignin_n` | Non-lignin structural litter nitrogen | kg/ha |
| `water_n` | Water-soluble pool nitrogen | kg/ha |
| `manure_n` | Manure pool nitrogen | kg/ha |
| `tot_pool_p` | Total organic pool phosphorus | kg/ha |
| `residue_p` | Plant residue phosphorus | kg/ha |
| `structural_p` | Structural litter phosphorus | kg/ha |
| `metabolic_p` | Metabolic litter phosphorus | kg/ha |
| `hs_p` | Slow humus phosphorus | kg/ha |
| `hp_p` | Passive humus phosphorus | kg/ha |
| `microbial_p` | Microbial biomass phosphorus | kg/ha |
| `lignin_p` | Lignin in structural litter phosphorus | kg/ha |
| `nonlignin_p` | Non-lignin structural litter phosphorus | kg/ha |
| `water_p` | Water-soluble pool phosphorus | kg/ha |
| `manure_p` | Manure pool phosphorus | kg/ha |

[Back to the hru_cb reports](output-files-generated-by-hru_cb.md).
